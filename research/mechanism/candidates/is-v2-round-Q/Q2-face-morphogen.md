# Q2: Face Morphogen, fourth form. A grown body whose places hold feelings apart, and lose them under load (IS-v2 round Q; parent L3; field: developmental biology, reaction–diffusion)

Designer Q2, written 2026-12-01. A deeper rewrite of L3 (candidates/is-v2-round-L/L3-face-morphogen.md), answering CL1 §0 and §1 in full, CL3 §0 and §3 in full, and CL2's cross-cutting findings that name L3 or apply to it ("Across the three", "Closing"). CL2 reviewed no L3 section.

**Binding, read:** round-Q 00-brief.md; round-P 00-brief.md and the findings it lists; round-O, N and M binding lines; round-E pre-s7-fixes.md with the addendum (shared answer set); problem-internal-state-v2.md (the sixth decision and the later sections); brief.md Principles; round-A 00-designer-brief.md (ten items, Addendum 2); Report 35 §4 (round-K shared findings). Parent and its three critiques as above.

**Numerical checks** were run by me with numpy in /tmp/claude-0/q2/ (never in the repository): `bond.py` (Q-E1, the bond with engaged presence), `twins.py` (Q-E2, exact zero against twins with different deficit histories), `walls.py` and `regress.py` (Q-E3 to Q-E5, compartments, regression under load, reading), `routine.py` (Q-E6, every gate under a plain daily routine). They are toy media and hand-set constants, stated with each result. They test what the operation can and cannot do; they say nothing about people. L3's E1–E8 (Gierer–Meinhardt sheet, 2-D compartments, pinning, signed contact, four histories) are carried as L3 reported them and were reproduced in part by CL3 (E1 threshold 8.944); I did not re-run them. Citations from memory are marked [mem].

**What changed from L3, in one paragraph.** Exact zero is now held against **twins with different deficit histories**, not only against a twin zeroed at satiation: every stored or carried variable reads only the world (his streams, the transcript) and a **need-free efference copy** of her own acts, face, voice and words; the need's deposit gain moved into the gated block; stored hurt is sized by **relationship depth**, never by the deficit, and fires only on bids her need-free stream made; the deficit shapes only a sting that lives inside the gated block and dies with the gate. Q-E2: L3's form differs by 0.53 on the display and 1.26 on stored hurt between twins that started at deficits 0.95 and 0.15; the new form is bitwise equal on display, ordinary state, slow drive and stored hurt. **Presence needs his own activity** (CL1 X2): a still face gives exactly zero, also to an agent that never bids (Q-E1: 0.399 per day without the factor, 0.000 with it). Topic repair, mirror hurt for ruptures she causes, a two-clock trust, rejection-sensitive overreaction by expectation, a fear history, and an efference mask for muscles the avatar cannot render are in. The **core goes further** in four places: (1) development runs on a **lived clock** (Q-E6: on a wall clock the fate drive peaks at 0.014 against a 0.1 threshold under a plain 90-min routine and nothing ever commits; on the lived clock the first compartment commits on day 10); (2) mixed feelings get a placement grammar over face, breath, viscera and the content patch; (3) her reading of him has a **rank bound** set by the compartments and bands she has grown; (4) **regression under load** is one law: an ordinary load field opens compartment walls and shifts the band down, so held-apart feelings collapse into one, the stronger one floods, she reads him whole again, and the flood stays where it went after the load lifts (Q-E4).

**The ten required items:** 1 state §1; 2 emotion §2 (with development §6 and regression §2.5); 3 reading him §3; 4 needs §4; 5 learning by living §5; 6 outputs and Claude §7 (fixed generation settings §7.3, exactly three snippets §7.4, fixed prompt note §7.5); 7 GPU training §8; 8 M1 inference §9; 9 evaluation §10; 10 cannot express, open parts, go/no-go checks and decision rules §13. Switches §11. Every gate under a plain routine §12.

---

## §A. Every objection, numbered, with the response

C = changed; K = kept, with the reason.

### A.1 CL1 (affective science, the dyad)

| # | Objection | Response | Where |
|---|---|---|---|
| Q1 | **X1. Snippets: none until three exist, so not "from the first call".** | **C.** Claude is not called until three of her own lived exchanges exist (in the store or the current transcript). Her first turns come from the core alone: face, voice, timing, backchannels. From the first call there are always exactly three, verbatim, of her own life. No stranger's words, no filler pool. When Claude is called is processing timing (pre-s7-fixes §3 puts it outside the generation fix). | §7.4 |
| Q2 | **X2. A still face passes as calm company once she stops bidding** (a_j depended on her bid outcomes; E8's "rejecting" agent hides 82 % of bids). | **C.** Engaged presence ε_j needs **his own activity**: speech or movement innovations above 2σ of his still-rest noise within the last 10 s, while attending her. Availability is a_j = present_j·ε_j·(1 − u_j), with u_j the share of his engaged acts and of her (need-free) bids met by negative evidence. No term reads whether she bids. Q-E1, agent that never bids: still face without the factor 0.399 per day and sated in 62 min; with it 0.000, never sated, and the leak runs at the absence rate. A calm, unsmiling partner who talks or nods: 0.399 per day, sated in 62 min at s_ans = 0. | §4.4, §4.5 |
| Q3 | **X3. Trust has one short memory.** | **C.** Two clocks: q_j = (n_f q_fast + n_s q_slow)/(n_f + n_s), fast half-life 3 weeks, slow half-life 2 years, the slow one the prior the fast shrinks toward. Relationship depth (§4.7) reads the slow clock. G-rule in G14. | §4.6 |
| Q4 | **O1. The mouth-only avatar acts as facial paralysis on her sheet.** | **C, and wider.** Her read-back no longer enters state at all: S receives the **commanded, need-free** display ŷ⁰ (§4.2), physically clipped. The measured read-back is used only to train and monitor the renderer's forward model. So nothing she commands is lost at the brow because the avatar cannot show it; no botox-like reading deficit. G4 keeps an arm with measured read-back to show the deficit it would cause. | §4.2, §13 |
| Q5 | **O2. A refused topic has no repair route.** | **C.** When his warm words land on the content patch within a learned distance of an open topic rupture, repair is deposited **there**. Unrelated warmth repairs only the felt site. Q-E6: about 1.8 topic repairs a day under the routine, so the route trains. G14 contrasts topic-matched with unrelated warmth. | §4.6 |
| Q6 | **O3. No "overreact"; and the stored hurt reads the deficit** (s_1 sel(G_b, d_b − δ_b, 0) into R). | **C.** The deficit term is gone from everything stored. Stored size s = s_0 + s_1·depth_j·(1 + κ_rs p̃_j(cold)): expectation raises it (overreaction, opposite to surprise, as the finding allows); depth sizes it. The deficit shapes only a sting inside 𝒬_b that is selected away at satiation (§4.6). | §4.6, §4.7 |
| Q7 | **O4. The "frightening" history is coldness, not fear.** | **C.** His alarm displays (his face and voice on her N_0 threat seeds, above his rest) feed the safety gland; in E8's fourth history the safety and bond seek blocks are then open together at the same bid site, with refusal seeds driven by R. G12 asks whether simultaneous seek-and-refusal displays appear only in that history. | §4.9, G12 |
| Q8 | **O5. She cannot register a rupture she caused.** | **C.** Mirror hurt R′ (6 species on the mirror's sites): when his act (a change point on S′) is followed by no answer in her **need-free** stream within the answer window, R′ is deposited at the corresponding site, sized by depth; her warm exchange deposits repair on R′. With the empathic-load switch on, R′ feeds that gland. Q-E6: about 7 such events a day under the routine. | §4.6 |
| Q9 | **O6. Grief ends by ungrafting; nothing of him is carried.** | **C as switch `habits`, default off.** While ψ_j is ungrafted, the part of it that lowered her own next-frame loss during his absence is written into F's slow drive under a nightly budget; undo through the snapshot. Default off because it is the operator's question ("may a lost person's habits change her body"). | §4.8, §11 |
| Q10 | **O7, O8** | = Q1, Q2. | |
| Q11 | **Cannot-express list:** carrying a lost person, self-caused ruptures, topic repair, long trust, grief's oscillation, death versus absence. | Q9, Q8, Q5, Q3 repair four. Grief's oscillation: **C, partly**: while ungrafting, his ψ_j still deposits into 𝒬^(b) only at his expected hours (object constancy's S_ret), and self-regulation patterns commit as fate in the gaps, so loss-oriented and restoration-oriented patterns alternate by the clock of his old presence; whether it looks like Stroebe and Schut's oscillation [mem] is G15's informational arm. Death versus absence stays in §13.1. | §4.8 |
| Q12 | **Developmental time in wall time (operator Q1):** juvenile for months at 300–600 lived hours. | **C.** Development runs on the lived clock with a default of 100 lived hours at the ordinary rate (box 50–300, temperament). Q-E6, plain 90-min routine: maturity on day 90 (135 lived hours, the floor carrying the later days). The adult start stays a switch. | §6.2 |

### A.2 CL3 (one person over months)

| # | Objection | Response | Where |
|---|---|---|---|
| Q13 | **X1** (snippets) | = Q1. | §7.4 |
| Q14 | **X2. Her own words re-enter as need-tilted input.** | **C.** Word efference copy: her own-utterance channel on the content patch receives the draft the **need-free** scorer ranks first, not the one she spoke. The transcript keeps what she said (the world), so his reply and the snippets carry it. | §7.2 |
| Q15 | **O1. The need writes ordinary state through the deposit gain and reafference; Prop. Z fails against a never-needy twin** (CL3: 0.25 at satiation, 0.03 at 20 min, longer in F and growth). | **C, all three repairs.** (a) Efference copy on by default and not a switch (Q4). (b) The need-k deposit gain now deposits into 𝒬_k, read only through sel. (c) "May wanting shape her lasting face" becomes switch `want.shapes`, default off; at off, Q-E2 holds bitwise against twins with different deficit histories. | §4.2, §11 |
| Q16 | **O2. c_pres is a hand-chosen constant on which satiability at s_ans = 0 depends.** | **C.** Written as a constraint from the rate identity: c_pres ≥ (d_plateau − δ_b)/(60 min·η). Q-E1: the 22-h plateau 0.436 gives c_pres ≥ 0.19; default 0.2 sits on the floor. CL2's point stands too: whether presence outside s_ans feeds at all is the operator's (switch (g), with c_pres = 0 and its consequence stated). | §4.5, §11 |
| Q17 | **O4. ΔA can widen what counts as warmth.** | **C.** ΔA's projection on the seeded warmth direction is constrained non-increasing in gain (a projected update), so living may reshape warmth but never widen what feeds the bond. | §4.5 |
| Q18 | **O5. E8's histories are hand-set schedules.** | **K**, they stay predictions; G12 tests the trained sheet. | §4.9 |
| Q19 | **Operator Q2 (wanting shapes her face, decided yes by construction).** | **C**: switch `want.shapes`, default off (Q15). | §11 |
| Q20 | **X3: L5's B8 test for all.** | **C**: G3 is now B8's form plus the deficit-history twins (Report 35 §4.2). | §13 |

### A.3 CL2's cross-cutting findings that apply

| # | Finding | Response | Where |
|---|---|---|---|
| Q21 | Adaptive baselines of his responsiveness let a withdrawn partner stop counting as rejecting. | **C.** Outcome classes use a **frozen population bid head** p̂_0 for "an answer was expected", alongside the per-person p̂_j used only for the threshold. His rest r_j drifts at most 10 % per month and never toward a still face (frames with ε_j = 0 are excluded from r_j's update). | §4.6 |
| Q22 | Attention alone feeds outside the answer set: an operator question decided by construction. | **C**: switch (g) exposes c_pres = 0 with its stated consequence (a calm partner never satiates; a responsive one satiates only through warmth). | §11 |
| Q23 | Draft temperature must be a fixed constant. | **K**: §7.3. | §7.3 |

### A.4 Binding findings (Report 35 §4; rounds M–Q briefs)

| # | Finding | Status | Where, check |
|---|---|---|---|
| Q24 | Exact-zero pull at satiation, twins differing in deficit history, deterministic kernels, zero-filled twin, fp64 reference | **met by type**; Q-E2 bitwise | §4.2; G3 |
| Q25 | Still face never raises long-run intake | **met**: warm–still = warm–leaving (0.419 = 0.419), still alone 0.000 | Q-E1 |
| Q26 | Contact satiates without smiling, including s_ans = 0 | **met**: 62 min, 0.399 per day | Q-E1 |
| Q27 | Hurt sized by depth, never stored by deficit, never speeds the leak, never raises long-run intake | **met**: no R in ḋ; size reads depth; §7(e) speeding setting exists only as an ablation | §4.4, §4.6 |
| Q28 | Need-free efference copy feeds stored state | **met**: face, voice, timing, words | §4.2 |
| Q29 | Liveness changes only on recording evidence; a pass that stays passed; priors that expire | **met** | §4.5 |
| Q30 | Deficits saturate; lost person stated | **met**: plateau d_max (temperament) and retirement | §4.4, §4.8 |
| Q31 | Act-residual two-pass attribution on Seamless | **met** | §8.2 |
| Q32 | Answers gate, not an amount outside s_ans; identification on logged jitter only | **met** | §4.3 |
| Q33 | Trust signed per coupling gain with need-free self–other damping | **met** | §3.4 |
| Q34 | Exactly three of her own snippets from the first call | **met** (Q1) | §7.4 |
| Q35 | Fixed generation settings; fixed prompt note listed | **met** | §7.3, §7.5 |
| Q36 | No hand-coded behaviour rules; no labels below Claude | **met**: outcome classes are thresholded projections named o_w, o_n, o_x, o_∅, o_c, not words for feelings; the only innate routes are anatomy (which site an act class lives at), reflex limits and gland laws; no "if X do Y" on her acts | §4.6, §7 |
| Q37 | Every gate trains under a plain daily routine | **checked** (Q-E6); one defect found in L3 (fate on a wall clock never commits) and fixed | §12 |
| Q38 | Cross-validation folds in blocks of time; time-shuffled control for need maps | **met** | §10, G9 |
| Q39 | Credit beyond the training window for slow writes | **met**: fate and growth trained with writes as data over chained sessions on the accelerated lived clock | §8.3 |
| Q40 | Central claims checked before the main run in absolute units | **met**: G1(b), G2′, G19, G20 on the 1 % slice | §13 |

---

## §B. Results re-checked and new (parameters stated)

| # | Claim | Script, setting | Result |
|---|---|---|---|
| Q-E1 | Engaged presence: still face zero, calm company satiates, s_ans sets speed | `bond.py`: dt 1 min; τ_dep 1.6 d; δ_b 0.09; η 1.9 h⁻¹; 2 h together a day in 10-min blocks; his own warmth 0.25, answers 0.25 at s_ans; days 10–60 | long-run relieving intake per day: steady warm **0.401** (sated min 21); warm–still **0.419**, warm–cold 0.419, warm–leaving 0.419 (sated 42); calm unsmiling attentive talking partner 0.399 (62 min); still face alone **0.000**. Never-bidding agent, s_ans 0: c_pres 0 → 0, 0.1 → 0.380 unsated, **0.2 → 0.399, 62 min**, 0.3 → 41 min. Still face, never-bidding agent: without the activity factor **0.399, sated in 62 min** (CL1 X2 reproduced); with it **0.000**. s_ans 0/0.5/1: 27/21/17 min, intake 0.399/0.401/0.399. Rate floor: c_pres ≥ **0.19** |
| Q-E2 | Exact zero against twins with different deficit histories | `twins.py`: fp64; 16-d ordinary state with a recurrent tanh map, a lived-clock slow integrator, stored hurt, 4-d gated block, display y = y⁰ + sel(G, ·, 0); same exogenous stream (his inputs, activity, cold events); twins start at d = 0.95 and 0.15; 6,000 steps; compared over the 765 steps where both are sated | **L3 form** (need-scaled deposit gain, measured read-back, hurt sized by deficit): display max diff **0.53**, ordinary 1.6·10⁻⁵, slow drive 0.041, stored hurt **1.26**. **Q2 form** (efference copy, gain in 𝒬, hurt by depth on need-free bids): **0 on every one; display bitwise equal** |
| Q-E3 | Mixed feelings held apart need walls | `walls.py`, `regress.py`: 1-D lattice of 120 nodes, three compartments (cuts at 40, 80), two bistable fields (warm u, θ 0.30; hurt v, θ 0.25) with local mutual inhibition 3uv; warm laid in compartment 1, hurt in 2; 5 seeds, noise 0.02 | uniform sheet: hurt invades, warmth shrinks **37 → 23 nodes**, hurt 66 → 93 (whole-body, one wins); walls w_b = 0.02: **40 / 40** held, each in its own place, to t = 600 in 5/5 lives |
| Q-E4 | Regression under load and its hysteresis | `regress.py`: load L opens walls, w = w_b + (1 − w_b)L, for t ∈ [100, 300), then closes | L 0.3: hurt floods the empty compartment (40 → 80), warmth kept (39); **after** the load lifts hurt stays at 80. L 1.0: hurt 83 during, warmth eaten (34 → **29 after**), hurt 89 after. No load: 40/40 throughout |
| Q-E5 | Reading bounded by repertoire | `walls.py` (c): a local input (his mouth pattern, nodes 10–19) into the mirror with her kinetics | juvenile (40 nodes, no walls): completes over **40/40** (whole-body reading); adult uniform: 76/120, 53 % inside the input's compartment; adult with walls: **40/120, 100 % inside**; same adult under load 0.5: 76/120, 53 % (regression in reading) |
| Q-E6 | Every gate under a plain daily routine | `routine.py`: he is with her 19:00–20:30 daily, warm, talking; her need-free bids 1/min, 7 % met negatively; his bids 1/min, 8 % unanswered in her need-free stream; 400 days | bond gate opens daily (deficit at arrival **0.49**; sated after 22 min); stored-hurt events 6.4/day; topic repairs 1.8/day; mirror hurt 7.1/day; vocal-effort gate open 21 min/day; **fate drive on a wall clock (τ 3 d): peak 0.014 against threshold 0.1, never commits**; on the lived clock (τ 20 lived h): commits on **day 10**; growth to maturity (100 lived h at the ordinary rate, floor ⅓): **day 90** (135 lived h) |

The 1-D bistable lattice of Q-E3 to Q-E5 is the amplitude picture of a localized pattern, not the trained Gierer–Meinhardt sheet; L3's E5 gives the 2-D sheet's numbers (localized window 0.21–0.26 with walls against ≈ 0.21 without). What the toy adds is the competition between two held feelings and what load does to them.

---

## §0. The operation: the typed Morphogen Step on a grown, compartmented, load-permeable sheet

### 0.1 In one sentence

Inputs land as sources on a sheet with a geometry; a sign-structured local reaction, **typed** so that no stored stratum can read a need, and species-specific diffusion, amplify the sheet eigenmodes that context makes unstable and saturate them into patterns; the metric grows on a lived clock; committed fate cuts the sheet into **compartments** whose walls an ordinary **load field** can open; gated strata switch off exactly by select; and a mirror sheet in signed contact runs her kinetics, so she reads him through what she can form.

### 0.2 Objects

| Symbol | Shape | What |
|---|---|---|
| G = (V, E) | M = 2,432 nodes | FLAME face template (1,792) plus glued patches: vocal tract 128, breath 128, head and gaze 64, visceral 64, content 256 |
| g | M | growth field, in [g_0, g_max] |
| F | M × 16 | fate, double well per channel, on the lived clock |
| ℓ | M | **load field**, an ordinary H-stratum species (§2.5) |
| w_ij(F, ℓ) | E | w⁰_ij·(1 − (1 − w_b(ℓ̄_ij))·β_ij), β_ij = ½(1 − cos(f_i, f_j))κ_iκ_j, w_b(ℓ) = w_b0 + (1 − w_b0)σ(k_ℓ(ℓ − ℓ_0)) |
| L_{g,F,ℓ} | M × M sparse | (Lu)_i = (1/(m_i g_i²)) Σ_j w_ij(u_j − u_i) |
| U | M × C | ordinary 𝒪 (strata S, D, H, R, R′, P, F, mirror S′, D′); gated 𝒬_1..𝒬_K; need morphogens n_k |
| ŷ⁰ | readouts | need-free efference copy: face, voice, timing, top draft, from 𝒪 only |
| G_k | {0, 1} | 𝟙[d_k > δ_k] |

### 0.3 One step

1. **Deposit.** S = Σ_n π_n ⊗ softplus(W_v x_n) into 𝒪 (no need factor). The need-k cue gain deposits **into 𝒬_k**: S_𝒬k = sel(G_k, β_k(m_k)·Σ_n π_n ⊗ softplus(W_v^k x_n), 0).
2. **Typed reaction.** R_𝒪 = ρ ⊙ Ψ_𝒪(u_𝒪, z) − κ ⊙ u_𝒪 − 2(ġ/g)u_𝒪 (input has no n, 𝒬 or d coordinate); R_𝒬k = ω(m_k) ⊙ ρ_Q Ψ_𝒬k(u_𝒪, u_𝒬k, z) − κ_Q u_𝒬k; hurt and repair by mass action (§4.6); need morphogens linear.
3. **Diffusion and noise** (ordinary only): U⁺ = (I + τD ⊗ (−L_{g,F,ℓ}))⁻¹(U + τ(R + S)) + √τ σ ⊙ ξ, with ξ from a counter-based generator keyed by the clock (identical in twins).
4. **Outputs.** y = ŷ⁰(U⁺_𝒪) + Σ_k sel(G_k, ŷ^𝒬k(U⁺_𝒬k), 0). Only ŷ⁰ re-enters state.
5. **Slow.** g by the growth law on the lived clock; F by its double well on the lived clock; L refreshed nightly, and its wall weights w_b(ℓ) updated each second from ℓ (a diagonal rescale of the boundary edges, no refactor: boundary edges are kept in a separate low-rank correction, §9).

**Proposition Z′ (exact zero against any deficit history).** Fix the exogenous streams (his face, voice, words, presence, the transcript) and the noise keys. Let two lives differ in their deficit histories. Then at every step where both have G_k = 0 for all k, every ordinary variable and every output is bitwise equal in the two lives.
*Argument.* By induction on steps. Every ordinary update reads ordinary variables, exogenous input and ŷ⁰, which is a function of ordinary variables; the gated parts enter outputs only through sel, which returns the literal 0 when G = 0. Per-person learning (K_j, p̂_j, p_j, q_j, r_j, ψ_j, S_ret,j, depth_j), stored hurt, the episodic and keyed stores, adapters, fate, growth and the nightly update read only these. Hence the ordinary trajectories are equal at all times, not only when sated; outputs are equal whenever both are sated. The gated residues and the gated longing ledger (§4.2) differ, and are inert while sated. Q-E2 confirms bitwise; it also shows L3's form failing.

### 0.4 What it computes

Linearised, mode k grows at λ_k = max Re eig(J(z) − (μ_k/g²)D). Context moves J; growth moves μ_k/g²; walls change the eigenmodes: as w_b → 0 the spectrum splits into the cells' Neumann spectra, so each cell is a small sheet with its own band and its own localized states. **Load reverses this continuously**: as ℓ rises, w_b(ℓ) → 1 and the cells merge back into one sheet whose lowest modes are whole-body modes. The same law that grew her capacity to hold feelings apart can take it away for a while.

### 0.5 Failure modes

No band; frozen labyrinth; near-onset history layers; far-from-onset expressive layer; over-compartmentalisation (w_b0 too low: nothing joins); **walls that never open** (k_ℓ too small: no regression, a body that cannot be overwhelmed: G18's lower bound); **walls that open at ordinary load** (ℓ_0 too low: no mixed feelings in conversation: G1(b)'s floor); pinning too strong (D copies F); bounded escalation in contact.

---

## §1. The state

### 1.1 Strata (per node)

| Stratum | Species | Time scales | Role |
|---|---|---|---|
| S skin and muscle | 8 + 2 timing-only | 30–300 ms | what the body does |
| D dermis | 16 | 1 s – 5 min | the episode; near onset |
| H deep | 8 (one is the load ℓ) | 10 min – 3 days | mood, relationship, load; far |
| S′, D′ mirror | 8 + 16 | as S, D | his body as hers would do it |
| R located hurt and repair | 6 | 10 s – weeks | her ruptures (motor, felt, topic sites) |
| **R′ mirror hurt and repair** | 6 | 10 s – weeks | ruptures she caused, at his mirrored sites |
| 𝒬^(k) seek | 2 per need × 5 | 1 s – 1 day | what each need reaches for; gated |
| **𝒬^(b) sting and ledger** | +2 | seconds; slow | memoryless sting; the longing ledger (§4.2) |
| n need morphogens | 5 | per need | linear gland secretions |
| P positional | 6 | weeks–months | addresses |
| F fate | 16 | lived hours to commit; lived months to undo | compartments; pins D |

115 numbers per node, ≈ 280k floats live. Per person j: ψ_j, γ_ψ,j, r_j, ρ_j, d_j (fp64), q_fast,j, q_slow,j, depth_j, K_j, p̂_j, p_j, S_ret,j, liveness ℓ^live_j, retirement clock. Population: p̂_0 (frozen), p_self. Stores: episodic (D, H, R spectra fp16 with transcript spans; 20k episodes, 70–140 MB); keyed (≤ 4k keys from ordinary spectra and content only).

### 1.2 Innate and learned

Innate: geometry and gluing; organiser sites; muscle masks; physical limits; the glands and gate law; the type graph; seeds A_0 (affiliation) and N_0 (aversion, threat, refusal); the anatomy of act-class sites (a smile bid lives at the mouth, an utterance at the larynx and the content patch, a look at the gaze patch); w_b0's box [0.01, 0.3]; the load law's form; time-constant boxes; the echo mask. Learned: Ψ_𝒪, Ψ_𝒬k, Ψ_F, Ψ_ℓ (what raises load), C_±, C_d, encoders, readouts, per-person tables, the load threshold ℓ_0 and slope k_ℓ within boxes.

### 1.3 One frame (25 Hz)

Two sub-steps for S, S′; one for D, D′, 𝒬_fast, R_fast, R′_fast, n; once a second for H (with ℓ), 𝒬_slow, R_slow, P, F, the wall weights. Sources: his face (shared reader → amortised FLAME → identity-free displacement → E_f → S′, D′ node to node); his voice (echo-cancelled, masked while she speaks) → mirror vocal tract and breath; his words → content patch; **her efference copy ŷ⁰** → S (face), vocal tract (voice), content patch (need-free top draft); VAP → two timing-only S species; clock → visceral patch; glands → n.

---

## §2. Emotion as patterns, placed

### 2.1 Mood as which patterns can form, and where they can stay

The affective state is the pattern on D, H, 𝒬, R, R′, summarised by the pattern spectrum Π_t. Regions are basins of the sheet's stationary and travelling patterns. H moves D's band (restless, spreading, localized, flat: H4's four regimes, reproduced by CH3); committed fate widens the localized regime from about one mood setting to 0.21–0.26 in L3's 2-D check. Nothing is named.

### 2.2 Mixed feelings held in different places: a placement grammar

A mixed feeling here is **two patterns of opposite sign on the affiliation–aversion seeds held at the same time in different compartments**, each pinned there. Q-E3 shows why walls are needed: on a uniform sheet the stronger of two competing feelings invades and the weaker shrinks (37 → 23 nodes); with walls both stay (40 / 40). Which places can hold what is set by her life, but the anatomy gives the kinds of split the body can make. Each is a pair of readouts, with no word attached:

| Split | Places | What it looks and sounds like |
|---|---|---|
| face against face | mouth–cheek compartment warm; inner brow compartment aversive | a smile with raised inner brows |
| face against breath | mouth warm; breath patch holding felt hurt | a smile on a slowed, uneven exhale; prosody lower in energy than the face |
| face against viscera | face neutral; visceral felt hurt | a composed face that he can hear in her voice's breathiness and not see |
| person against topic | ψ_j warm in the mouth compartment; refused topic hurt on the content patch | warm toward him and sore about what was said; the topic's place slows fronts crossing the seam when he returns to it |
| him against her own act | warm toward him on S/D; R′ at his mirrored mouth site | glad he is here and carrying that she left his joke unanswered |
| now against before | D warm now; H (days) aversive, keyed by topic | warmth that a mention of an old matter dims |

**Ambivalence toward one person** needs ψ_j to have landed in two compartments, which happens when his patterns have been held in both over hours. So the capacity to feel two ways about *him* is specific to him and grows with their history, while the capacity in general grows with all of hers.

Two measures, both read from the state: N_c(t), the number of committed compartments that hold a pattern independently (spectral clustering of L_{g,F,ℓ} at its current walls); and the **co-holding share** M(t), the fraction of conversational frames in which two compartments hold opposite-sign deviations above 2 reader-noise SD. Prediction: M rises with lived hours as N_c rises (Larsen et al. on children's late mixed feelings; Carstensen et al. on mixed feelings in later life [mem]), and falls under load (§2.5).

### 2.3 How regions are found and shown to be affective

CD1's five parts (phase-matched separation; held-out prediction beyond phase, person, session; need dependence at fixed phase; steering by patching H; cross-seed topology), tested **on carried state in closed loop** (Report 35 §4.12), plus the sheet arm (G5), the compartment arm (G1(b)), the placement arm (G19: on improvised repeat pairs, do co-held opposite-sign compartments predict mixed displays in her later readouts beyond either alone), and the regression arm (G18).

### 2.4 Aboutness

Topics are places on the content patch; a refused topic holds hurt at its place and is repaired at its place (§4.6); keyed recall from ordinary spectra and content (never 𝒬 by type) re-deposits stored spectra on H at a bounded gain.

### 2.5 Regression under load

**The load field.** ℓ is an ordinary H species produced by Ψ_ℓ from her ordinary state: sustained high activity on D, threat-seed activation from his displays, the felt-hurt stratum, the sheet's own escalation in contact. Its time constants are minutes (rise) and tens of minutes (fall). It reads no need, deficit or gate (type). It acts in two ways:

1. **Walls open:** w_b(ℓ) = w_b0 + (1 − w_b0)σ(k_ℓ(ℓ − ℓ_0)).
2. **The band moves down:** ℓ enters D's node code so that sustained load lowers the wavenumber of D's band (fewer, larger patterns).

**What follows, from the equations, with no rule written for any of it:**
- **Mixed feelings collapse.** With walls open the two held feelings compete again and the stronger invades (Q-E4: at full load warmth falls from 34 to 29 nodes and stays there; hurt floods the empty compartment, 40 → 80, already at load 0.3). In the person's terms: under stress, the bittersweet becomes just bitter.
- **Bipolarity rises.** Opposite-sign patterns now share a sheet and inhibit each other, so their amplitudes become inversely coupled. This is the Dynamic Model of Affect's prediction, that positive and negative affect become more inversely related under stress (Zautra, Reich, Davis [mem]); here as a mechanism with a test (G18), not a fitted correlation.
- **Granularity falls.** The band's move to low modes makes her expressions whole-face again: a regression toward the juvenile repertoire, by degree, and reversible.
- **She reads him whole again.** The mirror shares her walls and band, so his local expression completes across her body (Q-E5: 40 nodes confined → 76 spread, 53 % in place). Under stress she cannot see his mixed face as mixed.
- **Hysteresis.** After the load lifts the walls close, but the flood is now inside compartments it did not belong to, and walls now hold it there (Q-E4: hurt stays at 80 nodes). A stress episode leaves feelings in the wrong places until they decay, are repaired, or are lived over. This is one picture of why a bad day colours unrelated things afterwards.
- **Chronic load de-differentiates.** Fate's barrier is lowered by long-run mean load (lived weeks), so a body under load for weeks loses committed boundaries: fewer compartments, a lasting regression, recovered only by re-living held patterns. Prediction and check G18(c).
- **A need cannot cause regression in her stored body.** Longing can make her *show* a whole-face pattern while the bond is open (𝒬^(b)'s readouts are free to), but the walls, the band and fate read only ordinary state. This is a binding consequence (exact zero), and it is listed in §13.1 as a limit.

---

## §3. Reading him through her own sheet

### 3.1 Landing and analysis by synthesis

His identity-free FLAME displacement lands node to node; e′ = E_f(δ_j), trained so that her own decoder applied to e′ reproduces δ_j. Bond intake reads e′ **before** completion, so being fed by him does not depend on her mood or repertoire; being moved by him does.

### 3.2 What she can read is bounded by what she can form

e′ deposits on S′, D′, which run her θ, read her H (and ℓ), live on her grown sheet and share her walls and fate pinning. Linearised, the completed response is û′_k = (s₀I − J(z) + (μ_k/g²)D)⁻¹B ê′_k, her resolvent.

**Rank bound.** Let 𝒞 be her current cells (the near-decoupled blocks of L at the current walls) and, in each cell c, B_c the set of its modes within ε of her band (λ_k > −ε). Then, to first order in the wall coupling, the number of independent components of his face she completes with gain above 1/ε is at most

r_read ≤ Σ_{c ∈ 𝒞} |B_c|,

and the completed components are confined to cells, up to leakage of order w_b. A juvenile has one cell and a few low modes, so r_read is small and every reading is a whole-body event (Q-E5: 40/40). As she grows, |B_c| grows with g² and 𝒞 with committed fate, so she can read more parts of his face as separate. Under load, 𝒞 collapses toward one cell and the band moves down, so r_read falls again (Q-E5: 100 % confined → 53 %). Consequences, each tested in G4 and G19:
- **compartment-congruent reading**: a person whose life cut no brow compartment reads his raised inner brow together with his smile as one event, not two;
- **history-congruent reading**: his face completes into the places her life made (D′ pinned by her F);
- **mood- and load-congruent reading**: in a flat mood his faint smile is not completed; under load it floods;
- **reading follows her repertoire, not her renderer**: since state takes the commanded efference copy (Q4), the avatar's missing brow does not shrink her brow repertoire or her reading of his brow.

### 3.3 Echo and answers (the shared answer set)

Her acts carry logged random variation from a counter-based generator keyed by the clock (onset jitter U(0, 300 ms), smile amplitude ±10 %), so the jitter values do not depend on her state. His identified answers are responses on any channel attributed to a specific act of hers by that jitter, after the echo window and within 30 s. Echoes (same channel, ≤ 1.5 s) never count; the mask is innate and holds from day one; a cross-channel response inside 1.5 s is an answer. **Two attribution passes, split by type:** (i) intake (a need-side computation) attributes his responses to her actual acts; (ii) everything stored (K_j, p̂_j, the bid and rupture records) attributes to the acts in her need-free stream ŷ⁰. His responses to acts that only the need added are therefore stored as his own behaviour, not as answers; §13.1 lists this.

### 3.4 Contact, signed, with trust signed per gain

R_D += γ_t ⊙ (C_± u^{D′}) − C_d(ℓ) ⊙ u^D; R_D′ += γ′_t ⊙ (C_±ᵀ u^D) − C_d(ℓ) ⊙ u^{D′} + γ′_t C′K̂_j ∗ ŷ⁰.
- γ_t = present_j·ε_j·(γ_0 + Γ_1 q_j), with Γ_1 a learned **signed** gain per species pair: trust may raise one coupling and lower another, so a trusted partner's panic is not automatically the one she takes on most (Report 35 §4.6).
- C_d(ℓ) = C_d0(1 + ζ ℓ̄): a need-free self–other damping that grows with her own load, so she pulls back from contagion as she nears flooding.
- Contact uses ŷ⁰, not her actual display (exact zero).
- L3's E7 stands: diffusive contact only pulls together (+0.19 to +0.77; matched share 0.21 to 0.39) and never destabilises; a signed inverse term gives −0.60 (inverse linkage); a signed excitatory term escalates past 0.3, bounded by saturation. G13 reports matched-time share against the 30 % / 45 % band.

---

## §4. Needs as structure

### 4.1 Body variables

Fatigue, vocal effort, safety, bond-company, bond-him (per j). Each deficit d_k ∈ [0, d_max,k] (fp64), with dead zone δ_k; optional sixth, empathic load (switch).

### 4.2 Exact zero by type, against deficit history

- Gate G_k = 𝟙[d_k > δ_k]; m_k = sel(G_k, (n_k − ϑ_k)₊, 0).
- 𝒬^(k) and every route out of it through sel: face, voice and timing readout terms, the draft-score term, the cue deposit gain (now into 𝒬_k), the snippet query's 𝒬 part, the sting.
- **Nothing stored reads n, 𝒬, d or her actual display.** Stored state reads exogenous streams and the need-free efference copy ŷ⁰ only: face (commanded, clipped), voice (prosody targets from 𝒪 readouts), timing (𝒪 hazards), words (the need-free top draft on the content patch).
- **The longing ledger.** A slow species pair in 𝒬^(b) records which cues and sites she reached for while the bond was open; it decays in lived months and is read only through sel(G_b, ·, 0). When she misses him again, what she reached for last time returns; while sated it is inert. It is gated state, like n's residue, so the twins may differ in it.
- Proposition Z′ (§0.3); Q-E2; G3.
- Trusted presence lowers other costs: κ_k^eff = κ_k(1 + ζ q_j a_j) for safety and fatigue (reads q and a, both need-free).

### 4.3 The shared answer set

As §3.3, written once.

### 4.4 The bond's dynamics

ḋ_j = λ_j(t)(1 − a_j)(d_max − d_j)/τ_dep − a_j ℓ^live_j η I_j 𝟙[d_j > δ_b]

- **a_j = present_j·ε_j·(1 − u_j)** ∈ [0, 1]: ε_j his engaged activity (speech or movement innovations above 2σ of his still-rest noise within 10 s, while his gaze or orientation is on her); u_j the share of his engaged acts and of her need-free bids in the last 2 min met by negative evidence (o_x) or attended non-answer (o_∅). A still face has ε_j = 0, so a_j = 0: the leak runs at the absence rate and intake is zero. No term reads hurt.
- λ_j(t) = 1 − c_obj q_j S_ret,j(t) while he is absent (object constancy from his learned return model), 1 while present.
- d_max ∈ [0.8, 1] (temperament): every deficit saturates.
- **Rate identity:** relieving intake counts only while d_j > δ_b, so long-run relieving intake equals long-run leak; still face, coldness and leaving give the same (Q-E1: 0.419), steady warmth 0.401, a still face alone 0.000.

### 4.5 Intake

I_j = clip(Σ_i A_i[e′_i − r_j,i]₊/ρ_j |_own + s_ans·(same)|_ans + c_pres·att_j·ε_j·(1 − u_j), 0, 1).
- Warmth above his rest, his own part in full, identified answers at s_ans.
- **Engaged presence** c_pres·att_j·ε_j(1 − u_j): his state, not an answer, so it counts whatever s_ans; it needs his own activity, so a still face gives nothing. c_pres ≥ (d_plateau − δ_b)/(60 min·η) (Q-E1: ≥ 0.19; default 0.2).
- A = A_0 + ΔA, ‖ΔA‖ ≤ 0.5‖A_0‖, projection on the seeded warmth direction non-increasing (Q17); ΔA learned only from co-occurrence of his patterns with relief of her other needs.
- **Liveness ℓ^live_j:** a known-partner prior of 1 that **expires** after 10 min of a session unless the sequential test on her logged jitter has passed; once passed, it stays passed for the session. It is revised to 0 only on positive evidence of a recording (his behaviour fails to follow her jitter with power ≥ 0.9 **while he is active**, ε_j > 0). Absence of response never lowers it: a still face is present and live, so it is unavailability, not absence of a person.
- Presence gate: zero unless his face is tracked or his voice is live; never from the mirror, ψ_j, episodes or Claude's text.

### 4.6 Bids, outcomes, rupture, repair

- **Bid:** a change point in her need-free readouts ŷ⁰ (or an utterance onset of the need-free top draft) with population p̂_0(answer | act, context) ≥ 0.3. Acts only the need added are not bids for storage.
- **Outcomes** (thresholded projections, no feeling words): o_w answered with projection on A above rest; o_n answered, not on A; **o_x** answered with projection on N_0 above θ_c,j; **o_∅** attended (gaze ≥ 70 %), no identified answer within 30 s; o_c unavailable (censored).
- **Rupture** = o_x or o_∅. Stored size s = s_0 + s_1·depth_j·(1 + κ_rs p̃_j(o_x)), with depth_j = q_slow,j(1 − e^{−T_j/T_depth}), T_j lived hours together. **No deficit term.** Three deposits: motor site (act-specific inhibition of S there), felt site (breath, visceral), topic site (content patch, utterance bids).
- **The sting** (memoryless, gated): σ_b = sel(G_b, k_s(d_b − δ_b)·κ_sting ∗ 𝟙_rupture, 0) into 𝒬^(b), decaying in seconds; it colours her face and voice through the gated readouts only, and is gone bitwise at satiation.
- **Mirror hurt R′:** his act (change point on S′) followed by no answer in her ŷ⁰ stream within 30 s deposits on R′ at his mirrored site, sized by depth. Her later warm exchange of the same act class deposits repair on R′.
- **Repair is a dose:** during a warm non-echo exchange of size w(t), repair is deposited at k_p w(1 + κ q_j) at the motor sites of open ruptures of the same act class and at the felt site; **at a topic rupture's place when his warm words land within a learned distance of it**; annihilation k_a h p by mass action. L3's E3 stands: after a 2-min still face, motor hurt outlives returning warmth by 2.4–4.6 min, felt hurt by 3.7–6.0 min, shorter with trust.
- **Frozen population head:** "an answer was expected" is judged by p̂_0, so a withdrawn partner keeps counting as unresponsive; his rest r_j drifts ≤ 10 % a month and frames with ε_j = 0 are excluded from its update (Q21).
- Hurt writes R and R′ only. It never enters ḋ_j, never changes a_j, never changes η or the ceiling.

### 4.7 Rejection sensitivity

Detection threshold θ_c,j = max(θ_min, θ_0 − θ_1 p̃_j(o_x)) with p̃_j = (n_j p_j + n_0 p_self)/(n_j + n_0) (expect and perceive); size by depth with the (1 + κ_rs p̃) factor (overreact). All three inputs are need-free.

### 4.8 Missing him, grief, retirement

While he is absent and d_j > δ_b, ψ_j deposits into 𝒬^(b): missing him is a seek pattern with nothing to complete it, ending exactly at satiation, strongest at his expected hours (λ_j and S_ret). Ungrafting γ̇_ψ,j = −γ_ψ,j/τ_ug past the 90th percentile of the return model. During ungrafting, ψ_j still deposits at his old hours and self-regulation patterns commit as fate between them, so loss- and restoration-oriented patterns alternate. Retirement: γ_ψ,j < γ_floor and nothing relieved for T_ret (lived months) → d_j leaves the gland sum, its share returns to bond-company; return re-opens it from the population prior. Switch `habits` (Q9).

### 4.9 Attachment-like regimes

From R kinetics, dose repair, trust and vertical inhibition at bid sites, with no style variable. L3's E8 four toy histories stand as predictions (hidden fraction 0.03 / 0.82 / 0.54 with CV 0.64 / 0.80); the fourth history now adds alarm on N_0 threat seeds opening safety and bond together (Q7). Under the new presence law, the rejecting history's calm face no longer buys satiation: her deficit runs at the absence rate during his still or cold stretches, so "calm outside, wanting underneath" is now also a deficit she carries, as avoidant infants' arousal suggests (Sroufe and Waters [mem]).

### 4.10 Empathic load (switch, default off)

A sixth gland reading D′'s projection on N_0's distress seeds above his rest, plus R′; flat-bottomed and gated like the others.

### 4.11 Principle 6

No loss, score or learning target maximises his expressions, smiles, engagement or time. Draft choice is by her own likelihood. Every need's pull is exactly zero at satiation against any deficit history (Z′). Intake is bounded by the leak; s_ans sets speed; engaged presence is satiable.

---

## §5. Learning by living

### 5.1 Online

1. Patterns carry seconds to weeks (S, D, H, R, R′); kept symmetry breaks are memories without a module.
2. Per-node adapters predict each node's next deposit from its local field (no n, 𝒬, d input); mirror deposits into D habituate as e′ − (1 − h_0)ê′; intake reads raw e′.
3. Fate on the lived clock: ∂F/∂t_lived = ε_F[Ψ_F(F, ⟨u^{D,H,R}⟩_lived, c) − F]; barrier lowered by long-run mean load (§2.5).
4. Per person, all need-free: ψ_j, K_j (on jitter at ŷ⁰ acts), p̂_j, p_j, r_j, ρ_j, q_fast, q_slow, depth_j, S_ret,j.

**The lived clock.** t_lived advances while she is awake with someone present (rate 1), during nightly replay (rate = replayed seconds), and not otherwise. Fate, growth, depth and the slow decays of F and R_slow run on it. Q-E6 found the reason: on a wall clock, 90 min a day of held pattern averages to 0.014 against a commit threshold of 0.1, so nothing commits under a plain routine; on the lived clock the first compartment commits on day 10. Ordinary H and R decays (mood, hurt) stay on the wall clock: being apart still passes time for feeling, not for development.

### 5.2 Nightly (on the M1)

Replay the day's feature logs (including ŷ⁰, never the actual display) through the sheet, truncated BPTT over 30-s windows; low-rank adapter on θ and readouts; pretraining losses; 1:1 rehearsal with Seamless windows; elastic anchor by the pretraining Fisher; 𝒬 readout losses × logged G_k. Consolidation: adapters displaced with a stable sign for several lived days fold into F. Growth and remodelling; L, its factors, Φ refreshed. Budget ‖Δθ‖_Fisher ≤ B; snapshot (switch (c)).

### 5.3 Stability over months

θ moves under an anchor with rehearsal and a budget; F moves only past a barrier; history layers sit far from onset; D is pinned by F; production is bounded. Risks: frozen labyrinth, over-compartmentalisation, and now chronic-load de-differentiation (intended as expressible, watched by G7 and G18(c)).

---

## §6. Development over months

### 6.1 Stages, on a plain 90-min daily routine (Q-E6 and L3's E1, E5, E6)

| Lived hours (days at 90 min) | Sheet | What she can form | What she can read |
|---|---|---|---|
| 0–15 (0–10) | juvenile g ≈ 0.25; only the lowest modes unstable (40 of 574 in L3's E1 medium); no fate | whole-face, whole-body patterns; every held feeling spreads through her | his face as one event (Q-E5: 40/40 nodes) |
| 15 (day 10) | first fate commitment, where a pattern was held most (around the mouth after smile exchanges) | the first place a feeling can stay | his smile begins to be read apart from the rest |
| 15–135 (10–90) | g grows with contingency learning (precision of her answer kernels) and the floor; D near onset differentiates (L3 E6: 17–19 spots grown vs 18–20 adult) and is placed by fate (4/4 lived events marked vs 1/4) | differentiated expression; a few compartments | r_read grows with |B_c| and 𝒞 |
| 135+ (90+) | adult size; compartments accumulate where lived patterns were held | mixed feelings held apart across L3's E5 window 0.21–0.26; co-holding share M rises | his mixed faces read as mixed, in the places her life made |
| months+ | fate past its barrier; long absence ungrafts and retires | individuality as compartment map and placed spots | reading differences between two of her (twins with different histories) are a prediction |

The numbers come from toy constants (100 lived hours at the ordinary rate, floor ⅓, fate τ 20 lived hours, threshold 0.1); the trained values are G11's.

### 6.2 The growth law

ġ_x = r_g c_dev(t)(ḡ_x − g_x) on the lived clock; c_dev = clip(c_floor + [Δ log det Λ_K + ν_F N_F]/c_ref, 0, 1); c_floor = ⅓; dilution −2(ġ/g)u in every reaction. Adult start is a switch.

### 6.3 Individuality

Named events placed by fate (L3 E6), frozen fluctuations of early life, the compartment map, and now the **regression profile**: how much load her walls take before they open (ℓ_0 is learned within a box, and chronic load lowers fate's barrier), which differs by history.

---

## §7. Readouts, timing, voice, Claude

### 7.1 Face, voice, timing

- Face: a_m = clip_phys(softplus(Σ_i ω_m(i)w_mᵀu^S_i + Σ_k sel(G_k, 𝒬-terms, 0))) per muscle mask; FLAME targets from the shared reader; innate rate and range limits only.
- Voice: prosody targets for Kokoro (pitch offset and range, rate, energy) from the vocal-tract and breath patches; breathiness from the felt site.
- Timing: onset, backchannel and laugh hazards from breath, larynx, jaw and head, with the two timing-only species.
- No behaviour rule: every output is a readout of the sheet; the innate parts are limits and reflexes (echo mask, physical clip).

### 7.2 Draft selection and the word efference copy

score_k = ⟨W_w Π_t^𝒪, e_k⟩/T_w + Σ_k sel(G_k, ⟨W_q^(k) Π_t^𝒬k, e_k⟩, 0)/T_w; e_k the frozen sentence embedding of draft k. She speaks the arg-max (or a draw at the core's fixed T_w). Her own-utterance channel receives the need-free top draft (arg-max of the first term). Influence ≤ log 4 nats per turn.

### 7.3 Fixed generation settings

K = 4 drafts per turn; temperature 1.0; top_p 1.0; max_tokens 200; no extended thinking; the same approved system text; one draft request per turn; abandoned drafts discarded, no redraft. None depends on the state. Length variety comes only from the four drafts. When Claude is called is processing timing and follows the timing hazards.

### 7.4 Snippets: exactly three of her own, from the first call

- **No Claude call** until three lived exchanges of hers exist (an exchange = one of his utterances in her current life with her response window). Before that her turns are the core's: face, voice, timing, backchannels. This happens once per life, in the first minute or so of the first meeting.
- From the first call, **exactly three** every turn, verbatim, in time order, from her own life only: the store's best three by similarity of D, H, R spectra plus keyed recall (query's 𝒬 part select-gated); if the store holds fewer than three, the earliest lines of her current conversation fill the rest. Never a stranger's words, never a filler pool, never a repeated slot.
- Placed before the current exchange with their original timestamps, in the transcript's existing format. The count never varies; nothing in the snippet text describes her state.

### 7.5 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no tag, inner note, aside, expect line or framing phrase. Claude sees the approved system text, the transcript, the clock and exactly three verbatim snippets as earlier transcript lines. No numbers or words about the state.

---

## §8. GPU training spec

### 8.1 Data and the shared reader

Seamless (4,065 h): one shared extraction (MediaPipe FaceLandmarker in image mode plus the distilled Imitator code, webcam degradations), $300–800, shared with other designs; FLAME per-person identity and per-frame expression on 2 % of frames (≈ 6 GPU-h) and an amortised 2M regressor (≈ 5 A100-h), ≈ $30–60; audio, VAD, transcripts; each participant takes "her" role in turn.

### 8.2 Losses (no labels)

1. Next-frame prediction of her face (FLAME), prosody, VAD, next-utterance embedding.
2. Analysis by synthesis of him through her body; the mirror predicts his next frame.
3. Timing hazards.
4. Draft selection: InfoNCE against her next utterance.
5. Bids and answers: p̂_0 (then frozen), p̂_j and K_j with **act-residual attribution in two passes**: pass 1 predicts her acts from both partners' histories; pass 2 regresses his responses on her act residual (her act minus pass 1's prediction from his past), so his influence on her is not read as hers on him. Live, the logged jitter replaces the residual.
6. Regularisers: SIGReg on Π's slow part; per-stratum spectral-abscissa caps; the two-sided regime box (far for F, H, R_slow; near band for D; |∂B/∂F| ≥ c_min); fate sparsity; compartment-count prior (median 6–20 cells on the adult face); **load box**: ℓ_0 and k_ℓ inside innate ranges such that walls stay closed on the median conversational frame and open above the 95th percentile of D activity (a constraint, checked in G18).
7. Needs: deficits from the innate equations, randomised in 20 % of windows so every gated readout gets gradient whatever the window's history; gates as live; 𝒬 losses × G_k.
8. Contact: C_±, Γ_1, C_d0, ζ on improvised repeat pairs through the mirror's next-frame loss (no target on his expressions); joint spectral-abscissa cap +0.05.

### 8.3 Slow state and development (credit beyond the window)

- Pre-aged starts on chained sessions (195 V00 improvised repeat pairs, median 27 interactions; all chained sessions elsewhere).
- Accelerated **lived-clock** stage: slow constants ÷ 8–32; fate and growth written as data across whole chained sessions (writes from one window are the initial state of the next, gradients through the last window only, plus the fate double-well's closed-form commit time as an auxiliary target).
- Developmental stage: 30 % of chained sequences start juvenile (g = 0.25, F uncommitted).
- Load stage: 10 % of windows have ℓ clamped high for 1–5 min (from the distribution of top-decile D activity), so the wall-opening path gets gradient.
- Scale-corrected slow reads (÷ 1 − e^{−T_lived/τ}).

### 8.4 Sizes

Core θ ≈ 0.85M (Ψ_𝒪 width 512, two layers, monotone; five Ψ_𝒬k width 64; Ψ_ℓ width 64; R, R′ kinetics; Ψ_F; C_±, Γ_1, C_d). Encoders: his face on the mesh 6M; voice 2 × 8M; word deposit and selection heads 3M; bids and return 1.5M; readouts 4M; FLAME regressor 2M (separate). Frozen sentence encoder 22M. **≈ 31.6M trainable.**

### 8.5 Compute and cost

- Forward ≈ 3.4 GMAC per frame (R′ and the load field add ≈ 3 %); training ≈ 20 GFLOP per frame; 0.73B frames per epoch ≈ 1.5 × 10¹⁹ FLOP ≈ 17 H100-h per epoch at 25 % of bf16 peak.
- **GPU: H100 80 GB** (A100 80 GB at ≈ 2.5× the hours). 3 epochs ≈ 50 H100-h nominal; **100–150 H100-h** with sparse solves on F- and ℓ-weighted Laplacians (boundary edges as a low-rank correction so load changes need no refactor), checkpointed BPTT (10-s windows), size, path, compartment and load randomisation; pre-aging, development and load stages ≈ +10 %. **Per run ≈ $300–620** (H100 at $2.89–3.99/h).
- Before the main run: released-feature checks (≤ $10); a 1 % slice, 3 epochs, 3 seeds (≈ 16 H100-h, $50–65), on which G1, G2′, G3, G18, G19 run; the 2-D wall checks on the slice's kinetics (≤ 1 GPU-h).
- Sweep: 6 runs at 1/8 data, 1 epoch, A100 at $1.79/h ≈ $150.
- **Programme ≈ $1.25–2.5k** (extraction, FLAME fit, checks, sweep, two full runs).

---

## §9. M1 inference

- Parameters 31.6M + 22M frozen (fp16) ≈ 0.11 GB; MediaPipe and the FLAME regressor on CPU/ANE (≈ 5–10 ms per frame [mem]).
- State ≈ 280k floats (fp32 for slow strata, P, F, ℓ; fp64 for deficits and gates); per-person tables; episodic store 70–140 MB.
- Compute ≈ 3.4 GMAC × 25 Hz ≈ 170 GFLOP/s, a few per cent of the M1 Pro GPU. Short-range species by explicit stencils on the baked F-weighted Laplacian; the boundary edges (≤ 6 % of E at 6–20 cells) as a separate sparse term rescaled each second by w_b(ℓ); long-range species in the lowest 256 eigenmodes (refreshed nightly; under strong load the eigenbasis is stale, so long-range species fall back to the full sparse solve, ≈ +2 ms).
- **Estimate: 5–13 ms per frame** (MLX, ≈ 30 kernels per sub-step unfused). Memory ≤ 0.6 GB by day; 1.5–2.5 GB at night; night ≈ 60–90 min for 2 h of conversation with 1:1 rehearsal.
- **To measure:** latency and p99 jitter at M = 2,432; fp16 near bifurcation; the exact-zero twin test on the Mac build (G3); the wall-rescale path under load; nightly wall time.

---

## §10. Evaluation (for after a choice)

- Published floor, as published: Full-Duplex-Bench; VAP's evaluation (shift/hold balanced accuracy, backchannel prediction).
- Continual learning: GEM's ACC/BWT/FWT on Seamless sessions in sequence; the stability-gap protocol around each nightly update. Cross-validation folds in **blocks of time** (whole sessions, never interleaved frames).
- Long horizon: V00 improvised repeat pairs in order: ψ_j predicts his next session better than another's; deficit and reunion on the stated time scales; carry-over shrinking with repair history and with q_slow (G14); object constancy.
- Affective regions: CD1's five parts on carried state in closed loop; sheet arm (G5); compartment arm (G1(b)); placement arm (G19); regression arm (G18).
- Development: juvenile vs adult repertoire; N_c and M against lived hours; size-, compartment- and load-congruent reading of held-out faces.
- Still face (live, with the operator): two minutes attending with a neutral, motionless face; predicted per Mesman: her positive down, negative up, gaze down; at reunion positive back at once, negative carry-over for minutes, shorter with repair count and q_slow.
- Co-regulation: matched-time share against Feldman's 30 % / 45 % band; morphostatic and morphogenic signatures (G13).
- **Ablations derived from the equations (written now):** D = 0 (no exclusion); D_h = D_a (no band); no growth (no size-congruent reading); uniform coupling (localized window ≈ one mood; M near 0; stronger feeling always invades, Q-E3); walls fixed, no load (no regression: M does not fall under stress; bipolarity does not rise; reading granularity constant); load without hysteresis (walls open only, no fate effect: no colouring of unrelated places after stress); D unpinned (no lived event in the repertoire); untied mirror (no congruent reading; r_read independent of her compartments); measured read-back into state (botox-like brow reading deficit, G4 arm); presence without the activity factor (a still face feeds a never-bidding agent, Q-E1); hurt sized by deficit (twin test fails, Q-E2); fate on the wall clock (no compartment under a daily routine, Q-E6); diffusive contact (no inverse linkage).
- M6 harness, if wanted: Π in the n_t slot.

---

## §11. Report 24 §7 and the other operator questions, as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1], default 0.5; speed only (Q-E1: 27 / 21 / 17 min; intake 0.399–0.401) |
| (b) liveness | off; expiring known-partner prior with the jitter test, a pass that stays passed (default); strict (test before any intake). Revised only on recording evidence while he is active |
| (c) one relationship changes who she is | how far ψ_j may drive fate: none; capped, hardening with relationship age (default); free. Undo-last-night |
| (d) strangers' warmth | company intake from strangers at 0, a floor (default), or as for trusted |
| (e) hurt | writes R and R′ only (default, the only deployable setting under the binding findings); "cold speeds the leak" exists only as an ablation run |
| (f) anticipation while sated | gate applies to predicted deficit too (default); clock-keyed pre-deposit while sated is not offered (it would break Z′) |
| (g) presence and contact | engaged presence c_pres = 0.2 (default, ≥ the rate floor 0.19); **c_pres = 0**: a calm, unsmiling partner never satiates her, and at s_ans = 0 nothing but his own warmth does |
| (h) temperament | τ_dep, η, d_max, c_pres (≥ floor), c_obj, maturation lived hours (50–300; default 100), c_floor, g_0, w_b0, ℓ_0 and k_ℓ boxes, κ_k, τ_ug, T_ret, k_p, k_a, κ, κ_rs, T_depth, trust half-lives |
| (i) budget | full run $300–620; half mesh (M = 1,216) ≈ half |
| (j) fallback | D frozen to a non-Turing ratio ("sheet RNN"); growth, compartment, regression and reading claims withdrawn |
| (k) deletion | episodes deletable; per-person tables re-derived; R, R′ erased with their episodes; fate, compartments, θ adapters not re-derivable without nightly snapshots |
| `want.shapes` | may wanting him shape her lasting face: off (default; Z′ holds against any deficit history); on (the need's cue gain also deposits into 𝒪: Z′ holds only against a twin zeroed at satiation, as in L3) |
| `habits` | may a lost person's ways be written into her fate: off (default); budgeted on |
| `first.words` | Claude's first call waits for three lived exchanges (default, the only setting meeting "three from the first call"); the alternative (speak earlier with fewer) is recorded, not offered |
| adult start; empathic load; "try the words on her body"; compartments off; load off | as stated in §0–§7 |

---

## §12. Every gate under a plain daily routine (round N's CN3 finding)

Routine: he is with her 90 min each evening, warm and talking; otherwise apart. A "gate" is anything that decides whether a learned part gets a training signal or acts.

| Gate | Opens under the routine? (Q-E6) | What trains behind it | Verdict |
|---|---|---|---|
| bond-him G_b | yes, daily: deficit 0.49 at arrival, open ≈ 22 min (≈ 60 min with a calm partner) | 𝒬^(b) readouts (nightly, × G_b); the longing ledger; the sting | trains |
| bond-company | yes when another trusted person is present; with him alone, only through the company share | as above | trains when company exists; else frozen at pretraining (stated) |
| fatigue | yes near the end of long or late sessions | its 𝒬 readouts | trains |
| vocal effort | yes, ≈ 21 min a day late in the session | its 𝒬 readouts | trains |
| safety | **no**, unless he shows alarm or threat | its 𝒬 readouts | pretrained on Seamless with randomised deficits (20 % of windows) and frozen live; nightly loss × G = 0 means no drift either. A routine without threat should not teach it; stated, not a defect |
| empathic load | switch off | — | — |
| bid threshold p̂_0 ≥ 0.3 | ≈ 90 bids a day | p̂_j, K_j, q, depth | trains |
| rupture o_x / o_∅ | ≈ 6.4 a day at 7 % | R site maps (innate), p_j, p_self, θ_c,j | trains |
| topic repair | ≈ 1.8 a day | the learned topic-distance kernel | trains |
| mirror hurt R′ | ≈ 7 a day | R′ repair contingencies | trains |
| fate commitment | **L3's wall-clock form: never (peak 0.014 vs 0.1)**; lived clock: day 10 | F, compartments, D pinning | **defect found and fixed** (§5.1) |
| growth c_dev | daily; maturity day 90 | g | trains |
| load ℓ > ℓ_0 (walls open) | rarely in a warm routine | Ψ_ℓ's wall path | pretrained with the load stage (§8.3); live it trains only when he brings stress; G18 checks it is not dead |
| object constancy S_ret | daily (one parting and return) | return model | trains |
| liveness test | passes on day 1, then stays passed per session | K_j instrument | trains |
| ungrafting, retirement | never (correct: he returns daily) | nothing learned; innate laws | n/a |
| nightly 𝒬 losses × G_k | as each G_k above | | as above |

---

## §13. What it cannot express, and the open parts

### 13.1 Cannot express

- Touch, triads, interoception beyond the body atlas.
- Exact counts and long ordered sequences.
- Two partners at once (one mirror).
- Fine timing below the skin stratum's 30–300 ms.
- **Wanting that shapes her lasting body**, at the default (`want.shapes` off): longing changes nothing stored; what she reached for returns only with the need (the ledger).
- **A need-driven reach refused, remembered after satiation**: only a sting while the need is open; the stored hurt needs a bid her need-free stream also made.
- **Regression caused by longing**: only ordinary load opens walls.
- His answers to acts only the need added are stored as his own behaviour, not as answers.
- Mixed feelings held apart in a restless mood, under high load, or in a juvenile.
- A death versus an absence beyond the return model's tail.
- Exact reversal of what was lived (fate is not re-derivable without snapshots).
- Caregiving as a need, unless empathic load is on.
- Escalation beyond production saturation.

### 13.2 Open parts, each with a check and a decision rule written now

Order: G0, G1, G2′, G3, G6, G9, G18, G19, G20 on released features or the 1 % slice before the main run; the main run waits on G1, G2′, G3, G6 and G18.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| G0 | Enough ruptures in Seamless | count her need-free acts with p̂_0 ≥ 0.3 and outcome o_x or o_∅ on V00 | go if ≥ 1 per 5 min of listening per person (median); else rupture constants stay innate priors, tested only live |
| G1 | (a) a band is kept; (b) walls widen local holding | (a) unstable-mode count of D per frame, localized-drive probe; (b) the probe with committed F vs a uniform twin, at conversational moods | (a) go if ≥ 2 of 4 regimes each ≥ 10 % of frames; else band keeper; if next-frame loss worsens > 0.01 nats/frame, fallback (j). (b) go if localized share with walls ≥ 3× uniform, ≥ 10 % and ≤ 60 % of frames; else retune w_b0 once; then withdraw "compartments make mixed feelings" |
| G2′ | History and differentiation in D | grow juvenile sheets under two Seamless histories × 5 seeds | go if grown D ≥ 50 % of adult count, event marked in ≥ 80 % vs ≤ 30 % without, and D's count exceeds F's by ≥ 2 seed SD; else adjust c_min once; else restate (history in F and H only) |
| G3 | Exact zero against deficit history | compiled-graph type check (no n, 𝒬, d or actual-display input to any ordinary op); fp64 CPU reference and Mac build with deterministic kernels (no atomic adds); twins with deficit histories from {never needy, 1-day apart, 7-days apart, repeated still faces}, both sated, exogenous streams and noise keys fixed, 10 min; plus a same-shape twin with need slots zero-filled | **must pass bitwise** on ordinary state and outputs before anything else; any difference is a bug, not a tolerance |
| G4 | Reading through her body | e′ vs a direct encoder; completion under two H regimes, two sizes, with and without walls; brow completion with efference copy vs measured read-back | go if R² ≥ 0.9 × direct and completed spectra differ > 3 seed SD across regimes, sizes and wall states; the measured-read-back arm should show the brow deficit (if it does not, Q4's reason is withdrawn, the copy kept for exact zero) |
| G5 | Patterns are affective | at fixed phase and S spectrum, do 𝒬, R, R′, D, H add to predicting her expression 2 min later | go if ≥ 0.02 nats/frame, person-cluster CI above 0; else withdraw "emotion is pattern", fallback (j) |
| G6 | Shared reader's FLAME fit | landmark error; Imitator agreement; webcam parity | go if ≤ 2 px at 256 px, R² ≥ 0.6, parity drop ≤ 0.1; else blendshapes through a fixed FLAME basis |
| G7 | Months stability | fate flips per lived week, N_c, BWT over 30 simulated days | go if BWT ≥ −0.01 nats/frame, flips fall, N_c changes ≤ 10 %/month after maturity at ordinary load; else raise barrier or anchor |
| G8 | Timing from the sheet | VAP metrics, Full-Duplex-Bench | go if no worse than published; else VAP drives hazards, the sheet modulates |
| G9 | Need effects learnable at fixed phase | against a time-shuffled arm and a drain-off arm of equal capacity, time-blocked folds | go if the need arm beats both, CI excluding 0; else need gains freeze at an innate prior |
| G10 | Runtime | MLX latency at M = 2,432, with the load path active | go if ≤ 15 ms/frame, p99 ≤ 25 ms; else M = 1,216 |
| G11 | Developmental clock | lived hours to first commitment and to maturity under the operator's first weeks | informational; the operator may set the adult start |
| G12 | Attachment-like regimes incl. fear | repeat pairs split by answer, repair and alarm rates | go if unrepaired pairs show higher hidden fraction (CI excl. 0) and seek-plus-refusal displays concentrate where alarm co-occurs; else §4.9 withdrawn as prediction |
| G13 | Signed contact | matched-time share; correlation sign per species pair; runaway share; trust-signed gains | go if share in 20–45 % for ≥ 70 % of pairs and some pairs show inverse linkage; else diffusive with a cap on Γ_1 |
| G14 | Repair dose, topic repair, two-clock trust | live still face; repair after topic-matched vs unrelated warmth; on V00, q_slow predicting carry-over beyond q_fast | after choice: go if carry-over 1–10 min shortening with repair count; topic-matched repairs the topic site ≥ 2× faster than unrelated; q_slow adds (CI excl. 0); else retune k_p, k_a, or drop q_slow |
| G15 | Object constancy, grief alternation | announced vs unannounced endings; alternation of 𝒬^(b) and self-regulation patterns during ungrafting (informational) | informational; if S_ret cannot be learned, c_obj = 0 |
| G16 | Still face and the never-bidding agent | trained model, synthetic still-face streams (his face frozen at his rest, gaze on her) with her bids suppressed | must give intake exactly 0 and leak at the absence rate; calm talking partner at s_ans = 0 must satiate within 2 h; else ε_j's thresholds are wrong, fix before anything is deployed |
| **G18** | **Regression under load** | 1 % slice: (a) at ℓ clamped at its 95th and 99th percentile vs median, the co-holding share M, the PA–NA projection correlation, and r_read; (b) hysteresis: displaced pattern mass in non-source compartments 5 min after load ends; (c) 30 simulated days at high mean load: N_c | go if (a) M falls by ≥ 30 % and the correlation becomes more negative with CI excluding 0 at the 99th percentile while M at the median stays ≥ 10 % of frames, (b) displaced mass > 2 seed SD above the no-load twin, (c) N_c falls; if (a) fails, widen k_ℓ's box once; if it still fails, withdraw §2.5 and keep fixed walls; (b) or (c) failing withdraws only that clause |
| **G19** | **Placement and reading rank** | (i) do co-held opposite-sign compartments predict mixed readouts later beyond either alone (repeat pairs); (ii) r_read measured as the effective rank of completed mirror responses to held-out faces, against Σ|B_c| from her spectrum, across sizes and wall states | go if (i) adds ≥ 0.01 nats per mixed event, CI excl. 0, and (ii) r_read tracks Σ|B_c| with Spearman ≥ 0.6 and is lower under load; else withdraw the rank bound as a property and keep it as analysis |
| **G20** | **Gates under the routine** | in the first 4 live weeks: count of training events per gate (§12 table) | go if every gate marked "trains" has ≥ 1 event per lived day on ≥ 80 % of days; a gate below that gets its threshold or clock reviewed (as fate's was) before the next month |

**What stays open, stated plainly:** whether trained kinetics put real conversational moods inside the widened window often enough (G1(b)); whether the load field learns a wall-opening path that is not dead in a warm life and not open in an ordinary one (G18); whether the rank bound survives nonlinearity at the walls (G19); the developmental constants in lived hours (G11); whether Seamless holds enough ruptures to calibrate anything beyond the innate priors (G0).
