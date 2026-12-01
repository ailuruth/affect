# Critic CD3, IS-v2 round D: D5, D2, D1, D4, and D3 (lighter)

Critic CD3, written 2026-12-01. I designed nothing in this competition and critiqued nothing before this file. My angle: **novelty and the mathematics of the operations, and the principles**. I follow round-A/00-critic-brief.md's REPLACEMENT PROCEDURE (strongest form; objections each with a repair; novelty; cost last) in the sixth decision's order, and answer the round-D question: does each D design beat its B parent as critiqued in round B, and did each round-C graft earn its place?

**Read:** round-D/00-brief.md; problem-internal-state-v2.md (all decisions, including the decision on report 24); brief.md (Principles); constraints.md; round-A/00-critic-brief.md (with the replacement procedure); round-B/00-brief.md §3 item 3; candidates.md, "IS-v2 round B" and "IS-v2 round C" with the shared findings; round-B/comparison-for-operator.md §7 (report 24's questions (a)–(k)). In full: D5, D2, D1, D4. D3: §0, §1 (all responses), §4 (the core step and its properties), §11.5. The B parents B5, B2, B1, B4 (§0 of each and the parts the D responses point to) and B3 more lightly; the round-B critiques CB2 and CB3 on B5, CB1 and CB3 on B2, CB1 and CB3 on B1, CB2 and CB3 on B4, CB1 and CB2 on B3 (novelty sections in full; objections through the D files' numbered responses, spot-checked against the critic files). I did not open any other round-D critic file.

**Marks.** [scratch] = a numerical check I ran with numpy/scipy in my scratch directory (/tmp/claude-0/.../scratchpad/cd3/; nothing written in the repository); the numbers are quoted. [mem] = prior work from memory, not checked against a note in this repository.

---

## 0. The checks, in one table

Every stated result I could restate precisely was checked step by step; where a numerical check was possible I ran one.

| Design | Stated result | Verdict |
|---|---|---|
| D5 | Common-drive coherence c = 2√(γγ′)/(γ+γ′ − iΔω) (Prop. 1) | **Holds.** Algebra checked; simulation (γ 0.3/0.5, ω 6.0/6.6) gives 0.613 − 0.474i against 0.620 − 0.465i [scratch]. Stronger: c is **exactly the cosine similarity of the two partials' impulse responses** e^{pt}, e^{p′t} in L²[0, ∞), since ⟨e^{pt}, e^{p′t}⟩ = −1/(p + p̄′) and ‖e^{pt}‖² = 1/2γ (checked to machine precision [scratch]). See §D5.3 |
| D5 | Drone selectivity c = sech(½ ln(γ/γ′)); 0.94, 0.57, 0.20, 0.105 at ratios 2, 10, 100, 360 | **Holds** (0.943, 0.575, 0.198, 0.105 [scratch]) |
| D5 | P1 table |c| = 1/√(1+u²); 3:2 vs a near miss at u ≈ 1.7 in ratio 1 : 0.51 | **Holds** (table to 3 decimals; 1/√(1+1.7²) = 0.507) |
| D5 | Cayley 2×2 closed form exactly unitary; Strang chain unitary, order effects O(g³) | **Holds.** Unitarity error 10⁻¹⁵; distance of the chain from exp(sK) 0.0265, 0.0038, 0.00049 at s = 0.2, 0.1, 0.05, i.e. ×8 per halving = O(s³) [scratch] |
| D5 | P3 input-to-state bound ‖A_t‖ ≤ e^{−γ_min t}‖A₀‖ + sup‖d‖/(1 − e^{−γ_min δ}) | **Holds** (X, U unitary; |Λ| ≤ e^{−γ_min δ}; γ^eff ≥ γ_min by the max). As stated, loose for 6-h drones (≈ 3×10⁵ × sup‖d‖), which the text says |
| D5 | P4 flooding threshold E* ≈ E₀ artanh(2/(ηQ)), exists iff ηQ > 2 | **Holds to first order** (exact (2/Q + 1/Q²)/η inside artanh; 0.329 vs 0.323 at η = 0.2, Q = 32 [scratch]). One unstated condition: only *differential* loudness detunes; two equally loud strings shift together |
| D5 | P5 capture constant 0.45 Q (= 3√3/8 · ln 2) | **Holds** (max slope 0.6495, × ln 2 = 0.450 [scratch]) |
| D5 | Need dynamics "as descents of the one energy" | **Partly.** Each block descends its own terms; need strings do not feel the cross terms that move ensemble strings. That is a potential *game*, not a gradient flow: 𝓔 is not a Lyapunov function of the whole. See D5 O3 |
| D2 | Prop. 6.1 (reading spends closeness): Σ p_u I(ρ_u) ≤ I(ρ) − χ | **Holds** (data processing plus the chain rule for a classical outcome register). Min slack over 200 random rank-3 states and 4-outcome instruments: +0.21 nats [scratch]. **But it is not a quantum property:** for a classical joint table and any channel B → U the same law holds with **equality** (checked [scratch]). See D2 O1 |
| D2 | "11-d vs 4,095" steering count (§9.1) | **The 4,095 holds; the 11 is a chosen comparator.** The steering dimension of r strands of d×d reaches d² − 1 already with r = 2 (d = 8: 63 with r = 2 and with r = 12 [scratch]), so it has nothing to do with r; the "r − 1 = 11" row is a classical *product-mixture* with a rank-12 bottleneck. Any classical model whose his-side has 64 states gives ≤ 63 (checked [scratch]); the honest contrast is 63 vs ≤ 160 under the family actually used (which D2 also states). See D2 O2 |
| D2 | Prop. 5.2 "no thought changes I, the conduit, or intake" | **Holds for the step the note acts on only.** A local unitary leaves I unchanged at that step, but it rotates her factor relative to the channel spans V_j, so the next channel steps change I differently. See D2 O3 |
| D2 | Relaxation-oscillation bistability "iff χ_λ > κ₀" | **Holds** (f′(0) = 1 − χ/κ₀). Small correction: with λ ≥ 0 the free branch is the boundary λ = 0, so the "upper fold" is λ*′ = 0, not an interior fold. Duty formula unaffected in form |
| D1 | T1: Ψ* = Σ 4κ√(e^{a⁺}e^{a⁻})(cosh(ξ/2) − 1) gives ∂Ψ*/∂ξ = J and dG/dt ≤ 0 | **Holds** (J vs ∂Ψ*/∂ξ to 2×10⁻¹⁶; dG/dt < 0 on a random 4-species network [scratch]). It is Mielke–Peletier–Renger's cosh gradient structure, as D1 says |
| D1 | T3 wanting vector w = Πδh, Π = I − Λᵀ(ΛX̄Λᵀ)⁻¹ΛX̄ | **Holds** (re-solved constrained equilibrium vs Πδh agree to 1 %, Π idempotent [scratch]) |
| D1 | Coincidence correlator k_d(C − U) = k_c(P⁺ − P⁻)(Q⁺ − Q⁻) − k_u(P⁺ + P⁻) | **Holds exactly** at quasi-steady state (not just ≈) |
| D1 | Switch (a): s_ans | **Internal sign error.** Eq. 16′ and §11(a) use s_ans as a *discount* (s_ans = 1 excludes answers, = B1); §A R1's per-setting statement, §4.4(vi) ("with s_ans = 0 the B1 guarantee is recovered exactly") and the §4.5 table ("s_ans = 0 … her bids are never fed") use it as a *weight*. See D1 O1 |
| D4 | Conserved held mass, per provenance (boxed law, D1) | **Total mass: holds. Per provenance: fails** at one named move: a cold answer reclassifies a bid's mass as a hurt atom "provenance → him" (§4.5 table), which moves mass between provenances without a source or exit in the law. See D4 O1 |
| D4 | Rumination loop gain g < 1 "by construction" (§5.3 D2) | **Fails at a reachable boundary.** χ_k = min(1, ·) saturates, so for a fully answerable bid, present, unanswered and always released, g = 1. The stationary bound M* still holds because γ_go > 0 sits in its denominator. See D4 O2 |
| D4 | Omori re-entry, p = b_h/ε_r (D3) | **Holds** below threshold (σ(x) ≈ eˣ gives (1 + θ/θ₀)^{−b_h/ε_r}, θ growing ≈ t when still: Dieterich's aging law, whose exact update (H5) I checked) |
| D4 | D7: a replay of a known partner (prior +4) drops below ½ "after about 3 onsets", below 0.1 "after about 5" | **Optimistic by ~1.6×.** With yield probabilities 0.8 / 0.2 the expected increment per onset under a replay is −0.83, not −1.39: mean 5.0 onsets (median 3) to ½, mean 8.3 (median 7) to 0.1 [scratch] |
| D3 | Moreau decomposition (projection on the spectral ball + nuclear-norm prox = trial strain); firm nonexpansiveness | **Holds** (standard convex analysis; SVT is Cai, Candès and Shen's operator [mem]) |
| D3 | Conservation factor (1 − β)/η delivers exactly U | **Holds** (Σ η βᵏ (1 − β)/η U = U, clip inactive) |
| D3 | P3 survival law P(survive N) = (1 − q(m))ᴺ, "super-exponential in size, time not at all" | **Fails as stated.** In a play element with springback, reverse drives erode a set *partially* and forward drives add to it, so survival is a first-passage problem of a signed random walk, not a single-shot law. Scalar simulation, guard 1, drives N(0, 0.5): m = 1, N = 1,000: simulated 0.50 vs formula 0.97; m = 0.25, N = 1,000: 0.19 vs 0.002 [scratch]. Survival decays roughly as m/√N. See D3 O1 |
| D3 | P6 creep ratio 360× between loads 0.8 and 0.3 (n = 6) | **Holds** (0.262 / 0.00073) |

---

## Cross-cutting findings (stated once)

**X1. K9's downward channels need the operator's approval, and two of them carry state-shaped text.** K9 lets Claude see only the transcript, the clock and ≤ 3 verbatim snippets; any new fixed prompt text needs the operator's approval.
- D2 ("a one-line private inner note"), D5 ("an optional unspoken aside … turns pegs"), D4 ("an optional inner note"), D3 (`<expect when spread confidence>`, flagged by D3 itself) all need a fixed instruction asking Claude to write something it would not write unprompted. Only D3 says so. *Repair:* each file lists the exact proposed text as an operator-approval item; the design must run with the channel off.
- **D4's "candor and per-effector hold, which reach only β"** is worse: for Claude to set a hold per effector, the prompt must name her effectors (anatomy) and ask for levels (numbers). That is body description in the prompt. *Repair:* derive η^C and χ^C from the chosen draft's text by a learned map (Enc(draft) → hold, trained on Seamless speakers' own text and face), so Claude regulates by what it says, not by a control panel.
- **max_tokens set by state** (D1 per fork, D3, D5 from the cadence point) is not prompt text, but it is a new state-to-Claude channel (Principle 4 says the state reaches Claude only by changing how it processes) and it can cut drafts mid-clause. *Repair:* coarse length bins (short / medium / long) with drafts ending at sentence boundaries, and a note to the operator that this channel exists.

**X2. Every design defines warmth by an innate set of contented displays** (D1's relief display, D2's six d_v, D4's display templates, D5's ρ_rel). That is allowed (an innate body and reflex), and it is what the converged repair asks ("as read through her own body"). It is also, in effect, a fixed linear warmth detector below Claude. None of them is a label, and D2 and D1 refine it toward what accompanies her own relief (C9's idea). I note it only so that nobody calls any of the five "label-free in its definition of affiliation" without that caveat.

**X3. Two of the "new" laws in round D are classical identities renamed** (D2's Holevo spending; D1's T1). Both are correctly used and both are useful as design constraints; neither is a new operation at the level of attention. The genuinely new mathematics in round D is D5's coherence kernel (§D5.3), D4's HOLD law with its triangle-defect stress, and D3's cross-level yield cascade.

**X4. Report 24 §7 as honest switches.** All five expose (a)–(k) as switches with effects stated, and all now say that §7(e) = "leak" raises the long-run ceiling. One honesty defect: D1's switch (a) has two opposite readings in the same file (D1 O1). No design claims a setting impossible.

---

## D5: the Resonant Core, deeper (SyC-2)

### D5.1 Strongest form

One non-neural operation carries the whole state. Content rides on the partials of damped strings; every pair of partials has one complex number, the coherence c of their poles, and that number is at once the angle of the exact unitary rotation that exchanges their content in this step and the kernel of the energy whose descent moves their tunings. So **routing and the landscape that reshapes routing are literally one matrix**, and the flow moves tunings toward configurations that will exchange more content in the next step. From that single identity follow, as derived properties rather than rules: line-width selectivity (P1); timescale-selective mixing of slow moods (P2: drones of like half-life mix, a one-minute and a six-hour mood barely do); an input-to-state bound that no input or tuning trajectory can break (P3); flooding as a threshold where arousal detunes sharp attunement first (P4); entrainment with a capture range that widens with loudness (P5). Needs become strings whose **coupling mass is their deficit**, so a sated need is not silent but invisible (a Markov-exact zero). Hunger lowers damping of what already rings consonant with the need's tonic (lingering, not pushing). Reading him is a Kalman input estimate through her own body, with her echo a known input. If it works, it is the only candidate in which mood, attunement, flooding, entrainment and satiation are one geometry of poles, and in which the cost of being sharp (narrow lines) is visibly the price of being floodable.

Gap filled: D5 does not state what c *is* beyond the common-drive coherence. It is the normalised Gram matrix of the partials' impulse responses (§D5.3). That reading strengthens the design: the energy −Σ Re c is minus the summed cosine similarity of the modes, so the tuning flow aligns modes that carry related content, against a repulsion term that keeps the basis from collapsing (P6 of §0.8, "unison collapse").

### D5.2 Objections, each with a repair

**O1. The fusion is now an identity by definition, so it explains less than it seems.** B5 claimed that the static consonance equals the long-run exchange (a result); D5 makes the exchange angle equal to the coherence (a choice) and then observes that the energy is a sum of the same coherences. Proposition 1 justifies the *form* of c (a Lorentzian kernel on poles), not that the dynamics of coupled strings produce it. There is a second filter the text does not mention: two partials at detuning Δω also rotate relative to each other at Δω under Λ, so the first-order transfer per step (∝ Re ḡ⟨a_b, a_a⟩) averages out over 1/Δω. The effective long-run selectivity is therefore steeper than |c| (roughly |c| times a second Lorentzian), so P1's "≥ 3× separation per step" understates the long-run separation and overstates the per-step role of the angle. *Repair:* state the long-run transfer between two partials under SyC-2 in closed form (the coupled-mode formula with coupling κδ|c| and detuning Δω), and use it, not |c|, in the energy if the claim "the flow increases the exchange the next steps will perform" is to hold beyond one step. Equal-width case: Re c = |c|², so per-step exchanged power and the energy kernel do agree; say so.

**O2. The exchange chain has a sequential depth of 2(P − 1) = 766 rounds per course-step.** With d ≈ 16 active neighbours per partial spread over 383 rounds of a fixed tournament, nearly every round holds an active pair, so the skip saves work but not depth. On the M1 that is ~766 threadgroup barriers per course-step and ~40 course-steps per frame; the 3–6 ms estimate assumes barriers are almost free. *Repair:* a fixed edge colouring of a *superset* graph of pairs that can ever be active (partials whose tuning clip ranges come within the taper range), which needs about max-degree + 1 colours (Vizing) instead of P − 1 rounds; the order is still independent of the current tunings, so R2's "no re-sorting" is kept. Measure barrier cost on the M1 before stage 1.

**O3. "One energy; each block descends the terms it owns" is a potential game, not a gradient flow.** Ensemble strings descend terms that include need strings (weighted by m_k); need strings descend only 𝓔^need_k and do not feel the cross terms; sources are pinned. Then 𝓔 is not a Lyapunov function of the whole: a need string moving toward its fork changes the ensemble's terms and can raise 𝓔. CB3 O7 asked for needs as descents of the one energy; D5 gives that for each block, not for the system. Nothing breaks (P3 bounds content regardless), but the text's "one energy" claim should be scoped. *Repair:* state it as a non-reciprocal descent (a game whose player costs share terms), name 𝓔 as a potential for the ensemble block only, and monitor the largest Lyapunov exponent of the tuning flow with needs moving (already in §0.8 for the ensemble).

**O4. Load sharing may be fed by a screen.** Energy crossing into the shadow is dissipated by the shadow's poles, so her rest drains more slowly with a partner she reads well. The cross-sympathy is gated by his availability a_t, not stated to be gated by liveness ℓ_t; a television of him drives the shadow and would lower her rest cost. *Repair:* multiply Φ_t by π_t ℓ_t and by familiarity (a_j or the shadow's learned offsets' age), so trusted presence means a live, known person.

**O5. K9 (X1):** the unspoken aside needs new fixed prompt text; max_tokens from the cadence point is a state-to-Claude channel. *Repair:* X1.

**O6. The no-MLP expressivity risk is unchanged in kind** (CB2 O8, CB3 O8). D5 keeps the decisive test (§13 test 1) and its fallbacks. *Repair already in the file;* I add one: before any full run, fit SyC-2 and a parameter-matched diagonal SSM (LRU or Mamba-3) on the VAP shift/hold task alone (a few H100-hours, a design check, not a selection), so a missing floor is found before $600 is spent.

**What D5 cannot express.** Content that is not well carried by narrowband modes (one-off semantic events with no rhythm; long arbitrary sequences); a mood that is not a key (a mixture of two key areas is one key or the other, by the narrow wells); slow memory above ~1 h learned from data (drones above an hour are innate extensions, D5 says so); triadic states; words beyond what a linear map of an embedding carries (meaning stays Claude's).

### D5.3 Novelty

**Closest earlier candidate:** B5 (P7 × F6), with C3's massless coupling and C2's coherence gate grafted.

**What is new at the level of an operation.** With the observation of §D5.1, SyC-2 can be stated like attention:
- *score* = the cosine similarity of the two modes' impulse responses, c(p_a, p_b), a Cauchy-type kernel on complex poles (S4 evaluates a Cauchy kernel on its poles to build convolution kernels, but never mixes modes with it [mem]);
- *mix* = an exact unitary Givens rotation per pair with that score as angle, in a fixed order (EUNN-style Givens layers have fixed-order rotations with learned, state-independent angles [mem: Jing et al. 2017]);
- *update the keys* = the poles move down the summed scores (adaptive-frequency oscillators move frequencies toward input rhythms but carry no content vectors [mem: Righetti, Buchli and Ijspeert 2006]; GrFNN's Hebbian coupling grows with oscillator coherence [mem: Large]).

No earlier candidate, and none of the prior art I know, has all three: a content mixer whose scores are the overlap of the mixers' own impulse responses, applied unitarily, with the poles as state descending the same scores. The drone result (P2) is a genuinely new capability for a sequence layer: **mixing by similarity of persistence**, so slow contents of like half-life bind and contents of unlike half-life stay apart. Borrowed parts (Kalman input estimation, Huber forks, C8's precision discount, C10's clock bells) are not faults; the whole is new.

**Useful on its own?** Yes, beyond affect: any multi-rate signal (prosody, gesture, music, sensor fusion) where modes should exchange content only when their dynamics overlap.

### D5.4 Cost (note)

0.53 GFLOP per frame; ≈ 0.36 GB; 3–6 ms per frame on the M1 (est.; O2 may raise it). ≈ $570–700 per run, ≈ $2.0–2.8 k programme; ×3 risk at hand-kernel efficiency. Above "tens of dollars", justified under the third decision if chosen.

### D5.5 Round-D question

**Does D5 beat B5 as critiqued?** Yes, on every round-B objection: CB2 O1 (no banded LU, no re-sorting: confirmed order-stable and O(g³) [scratch]); O2 (phase-invariant losses, peak-initialised tunings); O3 (eligibility traces; honest non-identifiability above ~1 h); O4 (phase-invariant draft score); O5 (session table removed); O6 (Kalman input estimation); O7 (perceptible instruments); O9a (Markov invisibility, correctly stated); CB3 O1 (no softmax anywhere in the state; the one softmax named); O1b (common drive, checked); O2 (per-step selectivity = line width, checked); O3/O7 (needs on the energy, with O3 above as a scoping note); O4 (meter in her learned radiation subspace); O5 (strict liveness setting reaches exactly 0); O6 (rest anchor and range). What remains is the expressivity bet (O6), which the slot exists to take.

**Grafts.** Earned their place: C3's massless coupling (it fixes a real defect: a silent string in a unitary exchange still absorbs content), C5's pore pressure (hunger without injection, content-specific by construction), C4's taut-string tension (literal in strings), C8's echo-as-precision, C2's coherence gate (a testable arousal-memory prediction), C6's words-as-body (opens the word channel from day one), C10's clock strings. Bulk: the belief/motive tag copy A^n (+0.11 M complex per tick) buys a measurable wanting vector and need-free belief, which D1 obtains in closed form (T3) at no running cost; keep it as switch p's cost, but consider computing A^n only in evaluation and nightly replay (as A^him already is). Kuppens inertia is evaluation only (no bulk). C11's max_tokens: see X1.

---

## D2: the Joint Dyad, deeper (closeness that reading spends and coupling earns)

### D2.1 Strongest form

The agent holds one object, the pair. Her feelings are its partial trace; his evidence moves her only through correlation; coupling channels whose coordinates are those of interpersonal coordination (lock, phase, who leads) build that correlation while both are observed. D2 adds a **ledger of closeness**: closeness is earned only by moving together (and by the remembered relationship while he is there), spent by being moved by him nat for nat, never raised by a thought, and capped by her own pace. Everything relational is a consequence of the ledger: a stranger cannot move her until they have moved together; reading him harder without coupling more drains the closeness it reads through ("clinging that drains"); over-visited lock feeds novelty, which breaks it, so synchrony runs as a rupture-and-repair relaxation oscillation with a stated duty fraction. Intake is the **level difference between two need-free twins**, one told "he was warm along my own contented displays" and one told "he was at rest", so coldness and neutrality feed exactly nothing, steady warmth is steady food, and intake requires an in-phase conduit. If it works, it is the only design whose affective quantities belong to the pair, and the only one with an information-theoretic bound on how far he can move her (χ ≤ I).

### D2.2 Objections, each with a repair

**O1. The "economy of the between" is the chain rule for mutual information, and holds on every rung of the ladder.** Prop. 6.1 is correct [scratch]. But for any classical joint table and any reading channel B → U (Markov A − B − U), I(A:B) = I(A:U) + Σ p_u I(A:B | U = u) **with equality** [scratch]. So "reading spends closeness, nat for nat" is exact classically; the quantum core makes it an inequality (back-action on his factor spends *more* than it moves her). D2's own ladder table keeps the ledger on rung D, which is consistent with this, but §0.1 and §6 present the economy as what the joint-state core implies. *Repair:* say plainly that the ledger is classical; state the quantum surplus (I(ρ) − χ − Σp_u I(ρ_u) ≥ 0, the closeness destroyed by disturbing his half) as the one part that is specific to rung Q, and make it a felt coordinate ("reading him cost us more than it told me"). That turns X3's criticism into a sharper, rung-specific prediction.

**O2. The 11-d comparator is a straw man; the real contrast is 63 vs ≤ 160.** The steering dimension of the joint state is d² − 1 for r = 2 already [scratch], so it does not come from having 12 strands; and a classical model with a 64-state his-side cannot exceed 63 whatever its rank. The 11 comes from bottlenecking the classical comparator through 12 product components while letting each quantum strand have full Schmidt rank 64. Under the 160-observable operator-Gaussian family D2 uses, the reachable set is ≤ 160-dimensional, which a classical model with 161 his-states would match at about 6.7× the memory. *Repair:* replace the table's second row with "classical joint with full-rank 12-component mixture of 64×64 tables: ≤ 63", keep the 4,095 row as the operator-space ceiling, and let M2 (rank > 63) carry the claim, as it already does. The check is the right one; the table oversells it.

**O3. Prop. 5.2 holds per step only.** A note acts as U ⊗ I and leaves I unchanged at that step, but it rotates σ relative to the channel spans V_j, so the next channel and measurement steps produce different δI. A thought can therefore change future closeness, through coupling. *Repair:* restate: "a thought cannot change closeness when it acts; its later effect on closeness runs only through the coupling channels, i.e. through moving together". That is still a strong and testable statement (ablate channels and the note's effect on I vanishes).

**O4. The twins share one proprioception computed from the warm twin.** u° = Tr(σ^w O) + … feeds both twins, so the rest twin proprioceives a body that has seen his warmth; and Ξ° is entrained from the warm twin (D2's open 7). Both shrink L_t = V_s†(σ^w − σ^r)V_s, so intake lags warmth and the "exactly zero for a neutral partner" statement holds only "since the twins were last equal" (D2 says this; §0.1 does not). *Repair:* give each twin its own need-free efference, or run the rest twin's proprioception from a third, never-measured copy; state in §0.1 that the zero holds from the last reset, with a reset at each conversation start (already in Prop. 8.3).

**O5. K9 (X1):** the private inner note is new fixed prompt text. *Repair:* X1.

**What D2 cannot express** (beyond its own list, which is honest): closeness with someone who never moves with her (by design); affect about him that does not pass through her 160 observables; any difference between "he warmed to me" and "he became more readable" when both raise correlation (both raise I and the conduit); and, until the check, any claim that phase coherence matters.

### D2.3 Novelty

**Closest earlier candidate:** B2 (F2 × A7 × P7), and for the intake device B2's need-free meter.

**New in D2:**
- the **twin-meter intake** is a counterfactual-difference estimator: two copies of one filter that differ only in the outcome fed to them. Causal inference has the same construction as twin networks (Balke and Pearl [mem]); as a satiable drive's intake it is new, and it is the most reusable thing in D2 (any homeostat whose food must be "his signal above his rest, through my body");
- **tempered measurement** under one budget with the channels (a clean repair of CB3 O3);
- the **economy** as a design constraint (O1: classical in substance, new as a use);
- the rupture-and-repair oscillation as a derived regime (FitzHugh–Nagumo form, cited).

At the level of attention the operation is still F2's correlation-gated conditioning (round A's novelty). CB3's prior-art note stands: hidden quantum Markov models [mem].

### D2.4 Cost (note)

≈ 4.4 GFLOP per frame; 8–22 ms; ≈ 0.75 GB (est.). $460–1,420 per run plus $400–900 extraction; dephasing check $30–80. Complex small-kernel throughput is the main uncertainty (×2–3, D2's open 19).

### D2.5 Round-D question

**Does D2 beat B2 as critiqued?** Yes. The two objections both critics shared are closed: his coldness can no longer feed her (warm-only evidence with precision ∝ warmth), and intake is a level (twins), not a sum of frame changes. CB3 O3 (influence through measurement outside the cap) is closed by the shared budget and tempering; O4 (stability claim) is restated honestly; O5 (quantum advantage) is answered with a check and a three-rung ladder (O2 above corrects its table); O6 (note only in α) is now part of the partition rule; O7 (strangers) is switch (d). CB1 O3 (one body), O4 (two populations), O5 (liveness), O6 (anticipation) are all addressed.

**Grafts.** Earned: C8's confound-as-precision (it is exactly what the warm readings lacked); C8's cross-perspective teacher (fills his unseen directions); C10's return field (B2 had no expectation over hours); C6's remap test (a discrete "he is not who I thought", and a guard against misidentification). Load sharing in the core's terms (decoherence rates) earns its place and is elegantly bounded. **Bulk:** the counterpoint braid (C3, reduced) never drives anything and is kept only if a test shows it carries information; I would drop it from the base design and keep it as an evaluation probe.

---

## D1: the labelled reactor, deeper (reaction, need, ownership)

### D1.1 Strongest form

The state is a chemistry in two vessels (hers, and hers clamped to what he shows) whose one law is now a theorem: thermodynamically consistent mass action is a cosh-type gradient flow, so **every input has exactly one slot**. Context, attention, fatigue, salience, ownership and a trusted partner's presence enter only the mobility (how fast, by which route); needs, potentials and conserved totals only the landscape (where it settles); evidence about him only insulated ports that nothing inside can raise. On that law: a bond ceiling no input can raise; an exact zero pull; no imagined satiety; liveness as a mass-action covariance test feeding a zero-order switch, which holds during his warm monologue and falls to zero for anything that does not answer her; matter that carries exact labels of origin (mine, echo, answer, his, recalled, world) and mean age; chiral sites that let his-handed and mine-handed distress run different routes while destinations stay label-blind; a wanting vector in closed form (T3). If it works, it is the only candidate in which "context cannot move where she settles, only how fast she gets there" is a theorem with a proof, and in which "how much of this mood is his, and since when" is bookkeeping.

### D1.2 Objections, each with a repair

**O1. Switch (a) has two opposite readings in the same file.** Eq. 16′ reads A^h + (1 − s_ans)A^a, and §11(a) says "s_ans = 1 (answers excluded) is B1 … s_ans = 0 feeds answers fully, like B4". But §A R1 says "with s_ans = 0 the bond acts expressively … her bids are never fed; with s_ans > 0 her bids that are answered feed her"; §4.4(vi) says "with s_ans = 0 the B1 guarantee is recovered exactly"; and §4.5's table row "preference | 0 | either | … her bids are never fed" follows the same (wrong) reading. Since (a) is report 24's most consequential value choice, the file must have one meaning. *Repair:* rename the weight w_ans = 1 − s_ans (the convention of D2 and D5, where s_ans is the counted fraction), and correct §A R1, §4.4(vi), the §4.5 table and the labels on intake (ω^in) to it.

**O2. T1's guarantee is asymptotic; on conversational time, context can choose where she ends up.** Destinations are independent of κ because every reaction keeps a floor ε_r > 0. With ε_r small, the closed flow's mixing time is ~1/ε_r, and within a conversation the state that is reached is decided by which reactions context has catalysed (kinetic trapping). And the live reactor is always driven (fuel, ports, leaks), where D1 itself says context shapes the NESS. So T1's operative content is the bond ceiling (where intake has no uncatalysed route and the ceiling b^eq is a property of K^sat alone) and the structural fact that attention cannot appear in G. Both are real; "context is a metric" is not a guarantee about anything she does tonight. *Repair:* state T1's horizon: give the floor ε_r relative to session length for interior reactions (or report the closed flow's slowest relaxation rate on the trained network), and list explicitly which guarantees survive drive (the ceiling, exact zero, insulation) and which do not (destinations).

**O3. Rx† contains attention.** The site score (3) is a log-sum-exp over context tokens with √d scaling, and the budgeted occupancy (4) is a softmax with a null slot (attention with a sink). D1 does not hide this; but "what Rx† computes that attention does not" (§0.5) should say that Rx† *contains* attention and adds a constraint on where its output may act (rates only). That constraint is the interesting part, and it is reusable: **attention may set mobilities, never landscapes** gives any learned controller a provable "context cannot change what it wants" property. *Repair:* restate §0.5 item 1 that way.

**O4. The chiral sites give up B1's "whole trajectory label-blind" (P3′), and only their go/no-go protects the design from labels becoming self-fulfilling through rates.** T2 is right that destinations stay label-blind. But with chiral catalysis the label mixture changes which NESS is reached under drive, and labels are assigned at the port by the IV split, whose errors (the stated port bound) then steer the face. *Repair:* keep the achiral arm as the default until §10.2 item 6's test passes, and add to that test a perturbation check: flip the port split on a random 10 % of frames and measure the change in face and timing; it should stay within the change produced by real ownership differences.

**O5. Ownership labels are "labels".** They are provenance tags assigned by an identification, not emotion labels, so K13 is not violated. But they are a hand-chosen six-way categorical structure. The labelled pools' use in R.learn (deciding what the relief learner may learn) is principled; the chiral sites' one-hot innate selectivities are innate rate rules by origin. *Repair:* none needed beyond O4; state in §1.5 that the label set is innate structure and why six.

**O6. Cost and learnability of a large stoichiometry** (§10.2 items 1–2, 15) remain the main risk; D1's go/no-go (within 10 % of a matched GRU) is the right form.

**K9:** D1 is the cleanest of the five (no note, no aside); only max_tokens per fork (X1).

**What D1 cannot express** (its list is honest): signed quantities without push–pull pairs; specific episodes inside the chemistry; elicitation beyond 32 s; triadic states; temperament changing within a day. I add: a **reversible** context effect on where she settles within a conversation is expressible only through kinetic trapping (O2), which the theorem does not describe.

### D1.3 Novelty

**Closest earlier candidate:** B1 (P3 × A2 × A6 × F1 × F8/P5).

**New in D1:**
- T1 as the stated law: it is Mielke–Peletier–Renger's (and Grmela's) cosh gradient structure [mem, as D1 tags], correctly applied; new here is its use as an **interface contract** for a learned controller (O3);
- T3 in closed form: a standard linear-response result for constrained equilibria, used well (C10's belief/motive split for free);
- the coincidence correlator: mass action computes a product, and a Goldbeter–Koshland pair integrates it; both are known motifs in molecular programming [mem]. Using the agent's own randomised acts as one input makes it a chemical liveness test; that combination is new;
- chiral sites (origin-selective rates with origin-blind destinations): new, and the one place D1 goes beyond B1 at the level of the operation;
- mean age per labelled species: standard in compartmental and hydrological tracer models [mem].

At the level of attention, D1's novelty is still B1's (exact provenance through a learnable reaction layer; insulated sensors). D1 deepens it without adding a new primitive.

### D1.4 Cost (note)

$190–360 per main run with fused kernels; programme $1.3–2.0 k; < 0.7 GB; tick cost dominated by the Patankar step (needs fused Triton and Metal kernels with label scatter, not written).

### D1.5 Round-D question

**Does D1 beat B1 as critiqued?** Yes, once O1 is fixed. The s = 1 objection (both critics) is answered by the echo/answer/his split at lags to 32 s, with the relief horizon inside the identified window (CB3's "inert or leaky" is closed); CB1 O2 (monologue) by the zero-order switch's hold; CB3 O2 (labels carry no guarantees) by assigning each guarantee to its carrier (§4.4 xiii, a good table); CB3 O3 (law covers chemistry only) partly, by moving liveness into the chemistry and stating the port bound; CB1 O4 (hurt, anticipation), O5 (two populations), O7 (laughing together) all changed; CB3 O4, O5 (salience on intake; shared fuel) fixed.

**Grafts.** Earned: G2 load sharing as catalysis (it obeys T1, so it is the right form for this core); G4 echo through a fixed coupling (prevents the s = 1 objection returning as rapport grows; a sharp graft); G5 (T3 is the belief/motive split in closed form); G6 pore pressure as a switch (makes CB3's S2 axis an operator choice); G7 sensor parity. **Bulk:** G9 (two free NMF bases per person) adds a learned per-person facet that sits outside the label and ceiling structure; channels × timescales × person slots already give "missing his laugh"; I would make G9 a switch. G1 (price level) is analysis-only and cheap.

---

## D4: Held mass (HOLD)

### D4.1 Strongest form

There is one quantity, held mass, and it is conserved per provenance. It enters from listed sources (her spontaneity and needs, his signals as her body takes them in, Claude's words, his open bids) and leaves by four named exits only: shown, answered, let go, spilled. Between, it moves between about 64 half-started acts (fast) and a content-keyed ledger of pending business (slow), and comes back to the act that would discharge it. Holding is computed: opposing pushes on a muscle cancel in the output and add up as **held stress**, invisible in what she shows yet setting how stiff she is and how far he can move her. Holds heal with stillness as ln(time), so a long-held laugh comes out later and bigger, and its aftershocks decay as a power law (Omori) whose exponent is the healing constant over the release temperature. Every release is a logged lottery, hence a randomised experiment on him, which identifies what he does because of her and whether he is live. If it works, D4 is the only design in which **composure has a price and a signature** (stress that shows only under load, tremor, rest cost) and in which a held thing is provably found again, by content, days later. CB3 called B4 "the most original account of emotion"; D4 makes that account a law.

### D4.2 Objections, each with a repair

**O1. The per-provenance law is broken by the cold-answer reclassification.** The boxed law says 𝓜^s changes only by sources and exits, per provenance. But §4.5 reclassifies a bid's unabsorbed mass as a hurt atom "provenance → him" (and K2's repair rule closes hurt atoms of his provenance against bids of bond provenance). That moves mass between provenances with no source or exit term. Total mass is conserved; per-provenance mass is not, so "how much of my mood is his" is no longer pure bookkeeping after a rebuff. *Repair:* either keep the bid's provenance on the hurt atom and let *kind* (which D4 already treats as bookkeeping) record that it was rebuffed, or add a named inter-provenance transfer to the law ("attributed to him") with its own ledger line. The first keeps D1–D6 exactly as stated.

**O2. Loop gain g < 1 fails at a reachable boundary.** g = p_rel χ̄ π 1_bond (1 − p_ans) + (1 − p_rel) w̄. Because χ_k = min(1, ‖Σ_m K_{j,m} a_k‖/γ̄) saturates, any sufficiently answerable bid has χ = 1 exactly; present (π = 1), unanswered (p_ans = 0) and always released (p_rel = 1), it gives g = 1: the whole release reopens as a bid, nothing is shown. The text's "whenever χ̄ < 1 or w̄ < 1" should be "unless p_rel = 1 and χ̄π(1 − p_ans) = 1". The stationary bound M* = Φ/(γ_go + κ̄(1 − g) + ā) survives because γ_go > 0. *Repair:* cap χ ≤ χ_max < 1 (0.9), i.e. a fixed shown fraction of every release; then g < 1 holds strictly and the rumination factor bound is unchanged.

**O3. D7's liveness speed is optimistic.** With the stated 0.8 / 0.2 yield probabilities, a replay of a known partner takes on average 5 onsets (median 3) to cross L = ½ and 8.3 (median 7) to cross 0.1 [scratch], not 3 and 5; the text counts every onset as a non-yield. *Repair:* restate with expected increments (±0.83 per onset under each hypothesis), and calibrate T_off on Seamless onsets as D4 already plans.

**O4. K9 (X1): Claude's per-effector hold is a control panel in the prompt.** *Repair:* X1 (hold from the draft's text by a learned map).

**O5. An affect-word list chooses his rest frames.** x^rest_j is the median over frames where "the transcript is neutral (no laughter tokens, no affect words; a fixed lexical filter)". It is used only to choose frames, never as a target, but it is a hand-written affect lexicon below Claude. *Repair:* use D1's or D2's behavioural criterion (he is listening, silent, low head motion, no laughter in voice), which needs no word list.

**O6. Rest anchors frozen after three sessions, resumable snapshots and the 35 k-atom ledger make D4's state large and partly sparse;** the healthy range of pending mass is unknown (D4 marks it [OPEN] and adds a nightly alarm). *Repair already in the file;* I add: report M*/M_tot per provenance nightly, so a slow drift of "his" pending mass (grudge) is visible separately from her own.

**What D4 cannot express.** Feelings that are not about an act she could do or hold (diffuse dread with no act key, the mood of a place); being moved without any act loading (contemplation); a held thing she cannot name as an act (its key must be in her act space, so a held reproach that has no gesture lives only as a "hurt" atom at the bid's key); more than one other person at once.

### D4.3 Novelty

**Closest earlier candidate:** B4 (F4 × A6 × P2), with C4's prestress and C5's rate-and-state healing grafted.

**New at the level of an operation:** HOLD itself, a transport law in which an exactly conserved, provenance-resolved quantity flows between a fast population and a slow content-keyed store and is discharged by the nearest act (substitute completion as a transport plan); held stress as the **triangle defect** of opposing pushes (½(Σ‖φ‖ − ‖ΣF‖) ≥ 0), output-silent and gain-setting; healing that turns rate-and-state friction's aging law into a hold, which yields Omori re-entry as a theorem of the act population. Prior art: Atkinson and Birch's dynamics of action (D4 now cites it [mem]); Lewin's tension systems [mem]; compartmental tracer models [mem]; Dieterich's aging law [mem]. None has the conserved two-speed transport with provenance or the triangle-defect stress. A new whole.

### D4.4 Cost (note)

$300–1,100 per main run (CB2's throughput), $1–3 k programme, plus $200–600 transcoding; < 0.4 GB; 8–20 ms per frame (est.).

### D4.5 Round-D question

**Does D4 beat B4 as critiqued?** Yes. CB3 O1 (bids at satiation, no presence gate) is closed: bids open only from spent bond-provenance charge × π, and the zero is exact on every listed channel (D4, D4's §5.3). CB3 O4 (conservation stronger than the equations) is now the law itself (with O1's one exception). CB3 O6 and CB2 O5b (two ownership apparatuses; drifting eigenbasis) are removed at the root by the six linear tonus streams. CB2 O2 (future frames in the pseudo-instrument) is fixed by causal filtering; O3 (liveness invisible on the avatar) by perceptible treatments and the floor test; O4 (ledger filling) by moving instead of creating mass, plus state-dependent let-go; O6 (draft latency) by batching and a distilled head. CB3 O3 and O5 (self-caused answers as food; cold answers raising the cap) are switches with honest wording.

**Grafts.** Earned: C4's held stress (replaces B4's heuristic Θ with an exact quantity; the most valuable graft of round D after C3's massless coupling in D5); C5's healing (gives Omori and hold-time scaling, two testable predictions B4 lacked); C1's tracers (removes A6's nightly eigenproblem); C11's escrow (the smile after the sentence, which no other candidate expresses); C9's dilution (rumination as a state). **Partly bulk:** C7's resumable snapshots (up to 36 k frozen floats, a detector rule "two or more slots retire within 1 s") buy "where were we", which a hurt or held atom keyed at the thread already half-expresses; keep, but as a switch whose ablation is tested.

---

## D3: the Rheological Learner (lighter review: core step and §1)

### D3.1 Strongest form

The learner's weights are a material. At every level, prediction error is a force, mood is the velocity it builds (a matrix momentum about something, in some body direction, at some horizon), being moved is elastic strain that springs back, being changed is the plastic part beyond a guard that hardens where crossed, and **what a level cannot hold flows up as force into the next slower level's momentum**, with a conservation factor that delivers exactly what was emitted. So slow moods are made of fast changes, by one step at 0.2 s and at one night. The return map is a Moreau pair (projection on the guard's spectral ball; singular-value soft-threshold), so the step never amplifies gradients, and a nightly budget on how far the self may change is reverse water-filling on singular values. Creep lets a hard month of ordinary days change her where one day does not. If it works, it is the design where learning by living and emotion are one process, and where "moved" and "changed" are exact complementary parts of each update.

### D3.2 Objections, each with a repair

**O1. P3's survival law is wrong as stated.** "A set of size m survives N aligned drives with probability (1 − q(m))ᴺ" counts only single drives that wipe it out at once. In the step as written (springback between drives, reverse excess eroding the set by (|x| − 1)₊ per drive, forward excess adding to it) a set is eroded cumulatively and survival is the first passage of a signed random walk. Simulation of the scalar element: m = 1, N = 1,000, drives N(0, 0.5): 0.50 vs formula 0.97; m = 0.25: 0.19 vs 0.002; survival falls roughly as m/√N, i.e. polynomial in size, not super-exponential [scratch]. The qualitative claim "persistence depends on size and on the count of drives, not on clock time" survives; "super-exponentially in size" does not. *Repair:* state survival as a first-passage law (P ≈ erf(m / (σ_e √(2 n_y))), n_y the number of yielding drives along that direction, σ_e their excess scale), and note that signed hardening (which raises the guard where crossed) is what restores a steep dependence on size; test it with the shipped hardening settings.

**O2. K9:** `<expect when spread confidence>` asks Claude for numbers (spread, confidence); D3 flags it for approval. *Repair:* X1; run with it off by default.

**O3. The many plasticities** (FADE springback, guards, creep, aging, nightly gates by evolution strategies) are bounded one by one (§6.4); their interaction over months is the main risk. D3's stress lives and monitors are the right tool.

**What D3 cannot express** (its list plus): a self-sustaining mood switch with no further input (stated); content that the four levels' keys do not separate (a mood is about what the key space can name).

### D3.3 Novelty

**Closest earlier candidate:** B3 (A4 × F5 × F3). The pieces are known (momentum; return mapping of associative plasticity [mem: Simo and Hughes]; Moreau's decomposition; SVT [mem: Cai, Candès and Shen]; Preisach/Iwan hysteresis; Norton creep). New: a **learning step whose plastic part is a nuclear-norm proximal update and whose overflow becomes the next timescale's momentum force**, i.e. a conservative cascade of yield surfaces across clocks. That cascade is a new operation on fast weights; its parts are each standard.

### D3.4 Cost (note)

$150–360 per run (≤ ~$700); programme $1.3–2.6 k; 0.7–1.0 GB by day, 1.5–2.5 GB at night; 8–25 ms per tick (est.).

### D3.5 Round-D question

**Does D3 beat B3?** On the round-B objections I checked, yes: CB2 O2 (initial gradients) by low-rank closed-form guards and the consistent tangent; O3 (non-differentiable night) by ES and a surrogate night; O4 (slow tiers self-taught) by censored hindsight targets, a clean fix; O6 (artifacts made permanent) by two nights of retelling and snapshots; CB1 O1 (replays) by sequential liveness; O2 (slow accumulation) by creep; O7 (relationship into self) by an age-guarded transfer surface and a water-filling dial. The new P3 claim is wrong (O1) but the property it is meant to show is still present in weaker form. **Grafts:** C10's ripening hindsight and C7's retelling earn their place (they fix CB2 O4 and O6 at the root).

---

## Most original design, and close second

**Single most original: D5, the Resonant Core (SyC-2).** Reasons:
1. It is the only round-D design whose core is a new operation at the level of attention that one can state without reference to emotion: score modes by the overlap of their own impulse responses, mix their content by exact unitary rotations at those scores, and move the modes down the sum of the same scores (§D5.3). The identity I found (c = the normalised Gram of impulse responses) makes the operation cleaner than its designer stated it.
2. Its derived properties are new capabilities for a sequence layer: mixing by similarity of persistence (P2), sharpness-dependent flooding (P4), a capture range set by loudness (P5), a Markov-exact zero by coupling mass. Every stated formula passed my checks.
3. Its novelty survives the borrowed parts (Kalman reading, Huber forks, grafts), which are restated in the operation's own terms rather than placed beside it.

**Close second: D4, held mass (HOLD).** A conserved, provenance-resolved quantity moving between a fast act population and a slow content-keyed store, with an output-silent but gain-setting held stress (the triangle defect) and Omori re-entry derived from healing. It expresses things no other candidate expresses (composure's price; the smile after the sentence; the giggle that keeps coming back; the bid that returns when she misses him again). It ranks second because its operation is a careful composition of known transport and friction laws rather than a new scoring-and-mixing primitive, and because two of its stated results need correction (O1, O2).

D2 and D3 are strong; their new laws are, respectively, a classical identity (D2) and a known convex decomposition placed in a new cascade (D3). D1 deepens B1's original idea (provenance in a reaction layer) without a new primitive.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea. The nearest to structural are D5 O6 (expressivity without neural transducers, which the slot exists to test and which has a stated fallback) and D2 O1/O2 (the quantum claim's scope), which narrow claims and do not remove the design.

## Stated results that failed my checks

- **D3 P3** (survival law (1 − q(m))ᴺ): fails; survival is a first-passage law, polynomial in size.
- **D4 loop gain g < 1 by construction**: fails at the reachable boundary χ = 1, p_rel = 1, unanswered; M* bound survives.
- **D4 per-provenance conservation**: broken by the cold-answer reclassification (total conserved).
- **D4 D7 liveness speed**: optimistic by ~1.6×.
- **D2 "11 vs 4,095"**: the 4,095 holds; the 11-d comparator is not the fair classical counterpart (63 is).
- **D2 Prop. 5.2**: holds only at the step the note acts.
- **D1 switch (a)**: contradictory sign conventions within the file.
- Scope notes, not failures: D5's "one energy" for needs (a potential game); D1's T1 (asymptotic on conversational time); D2's Prop. 6.1 (correct, but classical).

## What remains to do (the next deeper step for each)

- **D5:** derive the long-run two-partial transfer under SyC-2 in closed form and decide whether the energy kernel should be it rather than Re c (O1); replace the P − 1-round tournament by a fixed colouring of the possible-active graph and measure barrier cost on the M1 (O2); gate load sharing by liveness (O4); run the VAP-floor check against a matched diagonal SSM before any full run (O6).
- **D2:** restate the economy as classical plus a rung-specific "back-action cost" coordinate (O1); correct §9.1's table (O2); restate Prop. 5.2 (O3); give the rest twin its own proprioception (O4); drop the counterpoint braid to an evaluation probe.
- **D1:** fix switch (a)'s convention everywhere (O1); state T1's horizon and which guarantees survive drive (O2); restate §0.5 as "attention only in the mobility" (O3); add the label-flip perturbation to the chiral-site go/no-go (O4).
- **D4:** keep provenance on hurt atoms (O1); cap χ below 1 (O2); restate D7 with expected increments (O3); replace Claude's per-effector hold by a learned map from the draft (O4); drop the affect-word filter (O5).
- **D3:** replace P3 by a first-passage survival law and test it with hardening on (O1); keep `<expect>` off by default pending approval.

## Information only (not averaged, not used to drop)

Approximate per-run costs as stated by the designers: D1 $190–360; D2 $460–1,420 (+ extraction); D3 $150–360 (≤ $700); D4 $300–1,100; D5 $570–700 (×3 risk). M1 memory: all under 1 GB by day (D3 1.5–2.5 GB at night). All five above "tens of dollars" per run; all fit the M1 budget on paper; none is measured.
