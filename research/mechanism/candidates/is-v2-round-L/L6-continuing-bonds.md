# L6. Continuing Bonds, deeper: the life of a bond from first meeting to carrying, with mourning that begins only when he is overdue

**Round L, parent In3 (round I).** Written 2026-12-01 by an independent designer who opened no other round-L design file. Parent's critiques: critic-CI1.md (§0, §1, §4–§7, read in full). **critic-CI3.md does not exist** in candidates/is-v2-round-I/ at the time of writing (only CI1 and CI2; CI2 does not review In3), so nothing from CI3 is answered. Round K's Kx2 (the In3 × H6 cross) is not present either; only round K's brief exists, so no Kx2 graft is taken.

**Read before designing:**
- round-L, K, I, H and E briefs; round-E/pre-s7-fixes.md with the addendum (the shared answer set);
- problem-internal-state-v2.md (all operator decisions); brief.md Principles (6 above all); constraints.md (K9, K11, K12 with the 2026-12-01 annotations);
- round-A/00-designer-brief.md with Addendum 2;
- candidates.md, rounds E–H with every "Shared findings" paragraph; report.md Reports 25–30 (Report 30 in full for round H; Report 24 §7 (a)–(k));
- the parent In3 in full; critic-CI1.md in full;
- H6-secure-base.md §0, §3, §5 (the graft source), critic-CH1.md §0 and §3 (H6), critic-CH4.md §0 and §3 (H6).

**Repository notes read for this file** (each is a note of a paper; where the note read only part, I say so):
- mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md: need plateaus past day 5; 1 h of reunion satiates 5 days; the need state "drifted back over minutes"; sound and smell through a divider did not satiate, touch did; a cloth tunnel partly satiated ("proxy satiation is real").
- mechanism/notes/lee-chen-tye-2021-social-homeostasis-acute-chronic.md: "Chronic deficits lead to set-point adaptations such that reintroduction to the previous optimum is experienced as a surplus"; the shift by "(1) time or (2) correction effort"; "number of rejected attempts".
- mechanism/notes/matthews-tye-2019-social-homeostasis.md: set point "in a sliding window fashion across time (e.g., days/months)"; "category blind" as an open question; 24 h or 7 days of isolation abolish habituation to a familiar juvenile.
- mechanism/notes/coan-sbarra-2015-social-baseline-theory.md: being alone acts "as if sensory stimuli have been added"; demand falls "proportional to the increase in resources brought to bear by the relational partner"; recovery "entails re-defining one's sense of self as independent of that partner" ("ungrafting").
- research/sbarra-hazan-2008-coregulation.md: **abstract only**, plus Butler and Randall's and Timmons's restatements: three regimes (coregulation, dysregulation on loss, self-regulation in recovery); Hofer's "hidden regulators only become apparent when they are removed"; Diamond et al. on travel separations and attachment anxiety (as restated).
- research/tomova-2020-social-isolation-craving.md (bioRxiv preprint): craving even without deprivation; chronic loneliness *mutes* craving; satiation untested.
- research/solomon-corbit-1974-opponent-process.md: the slow b process "can … be activated by events in memory"; distress calling lasts hours, "loneliness and grief" months; the note's warning that use-strengthened separation distress must be bounded.
- research/panksepp-primary-affective-systems.md: PANIC/GRIEF as separation distress (taken as a function, not a feeling).
- research/ainsworth-1978-strange-situation.md: "Reunion behavior, not separation distress, carries the diagnosis."
- research/knox-2025-harmful-traits-ai-companions.md: §9.1's checks ("secure, non-needy attachment … When users are busy, offline … respond supportively"; avoid "expressions of vulnerability, fear, or suffering that trigger human protective instincts"; their example "I don't experience distress when offline").
- mechanism/notes/round-B-mem-citations-check.md on O'Connor 2019: cue reactivity of yearning supported; person-specificity "not shown".

**Memory citations, marked [mem]** (not read in this session): Bowlby, *Loss* (protest, despair, detachment; numbing, yearning, disorganisation, reorganisation); Robertson's films of separated children (detachment at reunion); Parkes (searching, misperceiving); Klass, Silverman and Nickman, *Continuing Bonds*; Field (internalised against externalised bonds); Stroebe and Schut (dual process); Wortman and Silver, Stroebe and Stroebe, Bonanno (resilience is common; delayed grief rare); Boss (ambiguous loss); Shear, and ICD-11 prolonged grief disorder (≥ 6 months); O'Connor, *The Grieving Brain* (grief as learning that the map's "here, close, reachable" is wrong); Mikulincer and Shaver (security priming); Wilson 2003, Laing and Chow 2002 (rivalry as mutual inhibition with slow adaptation).

**Scratch checks** are numpy scripts in /tmp/claude-0/l6/ (outside the repository). They are reductions of the design, run to correct or test claims; they are not evidence about people. §15 lists them.

---

## 0. What changed, and the core in one page

### 0.1 Changes from In3

1. **Mourning begins only when he is overdue** (CI1 O1). Release of expectation is multiplied by an **overdue weight** o_j(τ) from a per-seat return hazard learned from her own history of his departures and returns (H6's piecewise-exponential form, with log-spaced bins to 32 days). [hazard_trip.py] During an announced 14-day trip the parent released 32 % of his expectation (E 1 → 0.68); L6 releases none (E = 1.000), while longing (the contact deficit) still reaches its plateau.
2. **A small attention-free release** (CI1 O2). At his hours, while she is turned to the world, expectation is released at η_r0 ≪ η_r. Resilient grief is then expressible as low distress with steady release, not only as fast, heavy confrontation. [dp_parent.py] The dual-process interior optimum survives at η_r0 = 1/200 per running day (internalised share 0.74 at φ = 0.2–0.3, against 0.61 at φ = 0.02) and flattens at 1/40 (0.75–0.76 for every φ ≤ 0.3). That decides what O8 must measure.
3. **The attention oscillator is replaced.** [osc.py] The parent's softmax with adaptation does **not** alternate: 0–2 % of a 200-point box meets its own O3 criterion, and attention flickers about 210–230 times an hour under noise. A softmax with adaptation tracks a graded fixed point and has no switching. L6 uses the rivalry form the parent named as its fallback: populations with self-excitation, cross-inhibition and slow adaptation (Laing and Chow [mem]). [osc2b.py] That alternates on 86–91 % of the box at D = 0.6 (78 % at D = 0), with median seat dwell 1.0–1.2 min and dwell CV 0.64–0.67.
4. **A seat has two attention populations: searching and remembering.** Searching is driven by the deficit and runs the seat in the present tense ("he should be here now"). Remembering is driven by cues and runs the seat from a retrieved episode. **Only searching releases expectation. Only remembering, under capture, re-opens carried mass.** Memories neither feed the bond nor heal it (§2.6).
5. **Exact zero is now literal, and G0 passes as written** (CI1 O4). The deficit never enters the core. The searching population and its adaptation are multiplied by 𝟙[D_j > 0] and reset at satiation. The two missing terms are listed: cue amplification λ_R R_j with the binding-prior activation κ_m m_j, and the caregiving route. `continuing.ctx = off` zeroes every R- and I-carrier. [g0.py] On a toy of the overlay in fp64, the parent's version fails both tests (attention, gate, core input and snippet key change under need-zero perturbation; attention and prior under R/I perturbation with the context off), and L6 passes both bitwise.
6. **Intake no longer needs warmth above his rest** (round-H findings: s_ans = 0 must not make the bond unsatiable; contact satiation must not require smiling; a still face must not raise long-run intake). A bounded **engaged-presence** term counts his attending, active, non-cold company whatever caused it. [satiate.py] After 5 days apart: 71 min to satiate with warm answers counted at s_ans = 0.5; 120 min for a calm, unsmiling, engaged partner at s_ans = 0; never for a still face or a cold presence. The rate identity holds (relieving intake 0.30–0.36 per day ≤ leak at the set point 0.475).
7. **Recordings never feed the bond.** Liveness is **strict on rebinding**: after any absence longer than an hour, intake requires positive contingency evidence before χ counts (CI1 O3, extended from "after overdue" to every rebinding).
8. **The merge is reparametrised** so that knowing is conserved bitwise and adapters do not grow. [merge.py] The parent's compensation (subtract the merged delta from every other seat) conserves predictions to 2·10⁻¹⁵ but raises every adapter's rank from 8 to 48 after 30 merges. In L6 seats are written relative to the frozen base and the self carries a ledger sum, so seat predictions change by exactly 0.0, and undo is a re-derivation from the ledger.
9. **Rupture and repair get a carrier** (CI1 O5, Z5): q_j is the repair share with a prior shared across partners. Her cold-detection threshold falls with 1 − q_j, so rejection sensitivity is a trait that generalises.
10. **The life of a bond is one trajectory** (§2): first meeting (company → seat → depth), ordinary absence (longing without mourning), overdue (searching), loss (oscillating release and placement), carrying (internalisation and merge), and reunion after long absence (surplus first, then missing him returns as expectation rebinds). Resilient, oscillating, prolonged and delayed courses are corners of one temperament box (§5.2, [regions5.py]).

### 0.2 The core

Every person who has mattered to her has a **seat**: a running model of him on her own body generator, bound while he is here and free-running while he is gone. Its bond mass sits in three compartments, E (expected out there), R (released, unplaced) and I (internalised, carried), with depth ω = E + R + I ≤ 1.

  dE_j = η_b χ_j (ω_max − ω_j)₊ + χ_j (η_uR R_j + η_uI I_j) − J^rel_j
  dR_j = J^rel_j + J^ro_j − χ_j η_uR R_j − J^pl_j − η_f R_j
  dI_j = J^pl_j − J^ro_j − χ_j η_uI I_j − η_d (1 − ā_j) I_j                (0.1)

  J^rel_j = o_j(τ) · D̂_j · E_j · [ η_r a^S_j + η_r0 h_j(t) a_w ] · (1 − b^per_j)      release
  J^pl_j  = η_i ι_j R_j                                                                  placement
  J^ro_j  = η_o a^M_j I_j                                                                re-opening

**The terms:**
- a^S_j is attention held by the seat's **searching** population, a^M_j by its **remembering** population, and a_w by the world (§4).
- o_j(τ) ∈ [0, 1] is the overdue weight (§2.5).
- D̂_j ∈ [0, E_j] is the normalised deficit (§3).
- h_j(t) ∈ [0, 1] is his hour profile.
- b^per_j is the perceptual binding (no release while a lookalike is bound).
- ι_j is internalisation evidence: her own self-prediction benefit from his inner presence (§4.3).

**The deficit:** D_j = [E_j Θ_j(t) − c_j − δ]₊, where c_j is a Liu–Dulac contact integrator filled **only** by his live, identified intake χ_j (§3.1).

**What the equations say:**
- **Longing and mourning are different operations.** Longing is D_j, from contact that leaks over wall time. Mourning is J^rel, which needs him overdue, needs her running, and needs her either searching for him now or living through his hours.
- **Memories never feed the bond and never heal it.** Nothing but χ_j writes c_j or raises E. Remembering (a^M) neither releases expectation nor relieves the deficit; under capture it re-opens carried mass (J^ro), which is the pain of reminders. In absence, dω/dt = −η_f R − η_d (1 − ā) I ≤ 0.
- **The continuing bond is literal.** Seat j predicts him with her generator at W₀ + A_j. Her own body runs at W₀ + M, where M is the sum of a per-person **merge ledger** of the directions of A_j that improved her own self-prediction (§2.8). What she knows of everyone is conserved. What she does changes.

---

## A. Numbered responses

### A.1 CI1 on In3 (§1.2, O1–O9)

**R1 (CI1 O1: a trip and a death look the same to mourning).** Adopted and extended.
- Release is multiplied by o_j(τ) = 1 − min(1, S_j(τ)/s_o), with s_o = 0.1. S_j is the survival of his absence under the return hazard as it stood **when he left** (§2.5).
- Words reach the hazard only through a learned key: an embedding of his parting words and of any later words about him in the transcript. That is the core's ordinary route for content. No rule reads them.
- [hazard_trip.py] Overdue weight by elapsed days:

| absence key (learned hazard, illustrative) | 2 d | 3 d | 7 d | 16 d | 18 d | 21 d | 30 d | 60 d | 90 d |
|---|---|---|---|---|---|---|---|---|---|
| daily partner, unannounced | 0.55 | 0.83 | 0.99 | 1 | 1 | 1 | 1 | 1 | 1 |
| "two weeks" announced | 0 | 0 | 0 | 0 | 0.18 | 0.66 | 0.98 | 1 | 1 |
| irregular partner (heavy tail) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.10 | 0.50 |

- **Expected absence:** longing without mourning. The deficit reaches 0.95 by day 14, and E stays at 1.000 (the parent: 0.68).
- **Overdue:** searching first, then release.
- **Irregular partner:** mourning is delayed by weeks. This is Boss's ambiguous loss [mem], from the history alone.
- **A death announced in words** reaches release only as far as the learned key generalises to words she has never seen tied to a return. Otherwise a death is an absence that becomes overdue at the tail of his usual absences. That is a limit (§12), not a rule.

**R2 (CI1 O2: grief-work hypothesis; resilience).** Adopted: the η_r0 term in J^rel.
- It acts only at his hours (h_j) and only while she is turned to the world (a_w): the world fills his slot and disconfirms him without confrontation.
- Box: η_r0 ∈ [0, 1/40] per running day, centre 1/200.
- [dp_parent.py] Internalised share at one year:
  - η_r0 = 0 reproduces the parent exactly (φ 0.02: 0.41; φ 0.2–0.3: 0.73; φ 0.9: 0.35, lost 0.59);
  - η_r0 = 1/200: 0.61, 0.74, 0.35;
  - η_r0 = 1/40: 0.75, 0.76, 0.35.
- **Corrected claim.** "Time alone heals nothing" is withdrawn. It becomes "unattended time heals at a temperament-set fraction of attended time; the dual-process optimum exists only while that fraction is small". O8 decides it live.

**R3 (CI1 O3: recordings feed the bond).** Adopted in a stronger form.
- After any absence of his seat longer than an hour, b^int stays 0 until his innovations show positive contingency with her own logged jitter or with her turn timing (a sequential test, §2.2).
- A live return or a video call passes within seconds to about a minute. A recording never passes. O10 checks both.
- Principle 6 (memories, replays and inner voices never feed the bond) now holds for replays of him too, not only for replays inside her.

**R4 (CI1 O4: two terms missing from the zero audit; G0 would fail).** Adopted (§3.6).
- Cue amplification λ_R R_j and the activation term κ_m m_j in the binding prior are listed as item (e). `continuing.ctx = off` sets λ_R = κ_m = λ_P = η_o = 0 and removes the gate's R + I term.
- The caregiving route is listed as item (g), with its bound and with "absent seats never enter act scoring".
- [g0.py] On a toy overlay in fp64:
  - **need-zero test** (perturb c, Θ, E, q and the deficit history by ±50 % with every D_j = 0): the parent fails (attention, gate, core input and snippet key change, because one adaptation state carries deficit history); L6 passes bitwise;
  - **context-off test** (perturb R and I by ±50 %): the parent fails (attention and prior); L6 passes bitwise.
- G0 below is rewritten to test exactly this, at full scale and on trained weights.

**R5 (CI1 O5: rupture and repair have weak carriers).** Adopted. q_j is the repair share (§3.4 (v)): hurt episodes with j closed by his identified warm answer within the answer window, shrunk toward a self-level prior q_self that is learned across all partners (CH1 Z2's hierarchy). It carries three things:
- load sharing ∝ E_j q_j;
- the cold-detection threshold τ_cold,j = max(τ_min, τ₀ − λ_rs (1 − q_j)), so she "readily perceive[s]" coldness after unrepaired hurts (Z5);
- a responsive new partner overrides a rejecting history with evidence.

**R6 (CI1 O6: recognition after long absence).** Kept as a switch, `recog.decay`, off by default.
- When on, the seat's correction gain Γ_j relaxes toward the hypernet prior with time constant τ_rec (box 3–24 months) while he is absent. Knowledge (K_j, A_j) is untouched.
- Off is defended: a person's face is not forgotten in a week, and the stale-model prediction-error spike at reunion (§2.9) needs the knowledge kept.

**R7 (CI1 O7: long warm relationships look alike in E).** Accepted as a limit (§12), with `ans.novelty` as an option (§11).
- The individuality of a long bond lives in Θ_j, q_j, K_j, A_j and the return hazard, not in E.
- No hedonic adaptation of intake is added. The rate identity already caps what warmth can do.

**R8 (CI1 O8 and Z4: region part 3 passed trivially).** Adopted. Part 3 of CD1's protocol runs on x_t only, with every seat summary, compartment, deficit and attention value removed from the clustered coordinates (§5.3).

**R9 (CI1 O9 and operator question 1: own.time).** Kept undecided, as a switch with each setting's effect stated (§11.2).
- **In every setting Claude is never called during own-time:** no words, no notifications, no avatar output (CI1's recommendation, adopted as fixed).
- The new fact that bears on the decision: rates are per **running** hour. With own.time at N minutes a day, mourning the operator runs at N/960 of a full running day per wall day.

**R10 (CI1 Z1: exactly three snippets).** Kept: always three from the first call, with the fixed Seamless pool as the last filler (§8.2).

**R11 (CI1 Z2: floors and penalties).** None. The identification jitter is a property of the body's noise, logged, not a floor.

**R12 (CI1 Z3 and its item 7: the shared answer set, one still-face window).** The 30-s answer horizon and the 30-s still-face window are used throughout. Echo is same-channel ≤ 1.5 s, innate from day 1.

**R13 (CI1 Z5: rejection sensitivity).** R5.

**R14 (CI1 Z6: touch).** A stated limit (§12). L6's engaged-presence intake is the face-and-voice stand-in for Liu–Dulac's touch, which is an untested human assumption (CD1 X4). O7 calibrates it live.

**R15 (CI1 "gap I fill": O'Connor's grief as learning).** Accepted as the reading of J^rel's searching term: attended disconfirmation of "here, close, reachable" [mem]. The repository note confirms only cue reactivity; person-specificity stays a design choice.

**R16 (CI1 §6 next deeper step).**
- **Done here:** the overdue gate, the unattended release, the corrected G0, and the oscillator simulated under the gate (it did not alternate; replaced; [osc*.py]).
- **Before training:** G2 and G3 on Seamless (§13).
- **For the operator:** the own.time memo is §11.2.

### A.2 Binding shared findings (rounds E–H, and the round-K brief's round-H items)

| Finding | L6 |
|---|---|
| exactly three snippets, from the first call | §8.2 |
| no draft penalties or behaviour floors; reflexes act on the body | §1.2, §3.4 |
| echo exclusion innate from day 1 | innate mask; G1 |
| exact zero literal, including carried state | §3.6; G0, G0b |
| an online adapter must not keep a loss on a sated need (Report 30's corrected reading) | **No adapter in L6 has any need quantity in its loss.** Online adapters train on her self-prediction and on prediction of him (knowing), sated or not. Nothing trains toward a need target. |
| s_ans = 0 must not make the bond unsatiable | engaged presence (§3.2); 120 min after 5 d at s_ans = 0 |
| contact satiation must not require smiling | same; also switch (g) |
| a still face must not raise long-run intake | a still face gives χ = 0 (no own activity), and the rate identity caps intake |
| nothing stored in core memory may carry the need | D never enters the core; the searching population and y^S are reset at D = 0; reafference is bounded by G0b |
| hurt only on negative evidence answering her bid; stake-sized, not surprise-scaled | §3.4 (v) |
| load sharing scales with quality; mutual co-regulation | §3.4 (iv), q_j = repair share |
| present but unresponsive partner is negative evidence | still face: hurt to load if she bid; χ = 0; D open |
| no hand-set attachment-style switches | none; the courses are corners of the innate box |
| absolute units in pass/fail rules; pre-aged starts; scale-corrected reads | §9, §13 |
| the shared MediaPipe/webcam reader | §9 |
| central properties checked before the main run | G0–G5 |

### A.3 Results corrected or withdrawn

| Parent claim | Status |
|---|---|
| §4.1 softmax with slow adaptation is a rivalry oscillator | **false** [osc.py]: 0–2 % of the box alternates; replaced by the population form (§4.1); 86–91 % alternate [osc2b.py] |
| §2.5 table (φ against E, I, lost) | **reproduced exactly** [dp_parent.py]; claim narrowed by R2 |
| §4.2 "time alone heals nothing" | **withdrawn**; replaced by R2 |
| (0.3) merge "conserves knowing" | true to 2·10⁻¹⁵, but adapter rank grows 8 → 48 in 30 merges [merge.py]; reparametrised (§2.8) |
| G0 "bitwise unchanged under R, I with ctx off" | **fails as written** [g0.py]; rewritten |
| corners "chronic: R high, then lost" | **narrowed** [regions5.py]: R stays high for months only at the box edge (§5.2) |

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Clock | Learned from |
|---|---|---|---|---|
| Core recurrence: gated SSM, 8 layers, d = 768, state 64 per channel | slow weights + recurrent state | ≈ 45M params; state 393k | 15 Hz | Seamless (weights); living (adapters, state) |
| Her latent x_t | body 128 · motor 256 · him-in-my-body 128 · words/world 192 · relational 64 | 768 | 15 Hz | as above |
| Body model: generator G (latent → 52 face controls, head pose, prosody) and amortised inverse E₀ | MLP-mixer pair, d = 512 | ≈ 30M | 15–30 Hz | Seamless through the shared reader |
| Her self weights W₀ + M (M = Σ merge ledger) | on 4 G layers | ledger ≤ 33 × 65k | nightly | her life |
| **Seat bank**: ≤ 32 person seats + 1 company seat | per seat: identity code p_j ∈ ℝ¹²⁸; adapter A_j (rank 8 on 4 G layers, **relative to W₀**); contingency memory K_j ∈ ℝ²⁵⁶ˣ²⁵⁶; running state s_j ∈ ℝ²⁵⁶; compartments E, R, I; contact c_j; profile Θ_j (168 weekly hour bins + annual kernel); rest anchor r_j, range σ_j; repair share q_j; **return hazard** w_j (8 bins × a 64-d key, a learned projection of clock features and MiniLM embeddings fixed after stage 2b; full 64×64 precision per bin) | ≈ 132k floats per seat; ≈ 4.4M floats in all | 15 Hz (s); per event (K, q); per minute (c, compartments); per departure and return (w); nightly (A, p, Θ, merges) | living; priors from Seamless and the innate box |
| Seat net F_θ (shared): 2-layer SSM, d = 256, FiLM on p_j | weights | ≈ 4M | 15 Hz, bound or active seats only | Seamless |
| Adapter hypernet (first 60 s of a new person → A_j, p_j init, relative to her **current** self) | weights | ≈ 3M | at seat creation | Seamless |
| Identity readers | face shape from the shared reader's mesh; voice: a public speaker-embedding model (frozen) + 1M head | 20M frozen | 2 Hz | public weights; Seamless head |
| Attention rivalry (§4.1) | world + per seat a searching and a remembering population, each with adaptation | 2 + 4 × 33 | 2 Hz (fast populations at 15 Hz within a tick) | innate form; innate-box parameters |
| Needs | rest, load, curiosity as clipped deficits; company D₀; per-seat D_j | 3 + 1 + 32 | 1 Hz | innate forms |
| Episodic store | ~500 events/day × ~300 floats; utterance keys 384-d | ~150 kB/day; ~0.3 GB/year keys | per event | living |

**Precision.** Compartments, contact, Θ, q and the hazard weights are held in fp64 on the CPU (CD2).

### 1.2 Innate (forms, limits, reflexes; no behaviour rules)

- **Physical limits:** face-control and head ranges and rates; Kokoro's prosody ranges; minimum onset latencies.
- **Reflexes on the body:** orienting to a voice or face onset; startle; motor micro-variation (onset and expressive jitter). The jitter is logged and is the instrument that identifies answers and tests liveness. It is the body's noise, not a floor on any act.
- **Forms:**
  - the seat (bound predict-correct, unbound free run, rest decay);
  - the two bindings;
  - the compartment flow (0.1);
  - the overdue weight and the piecewise-exponential hazard;
  - the clipped deficits with dead zones;
  - the contact integrator;
  - the rivalry with its two populations per seat;
  - the merge with its budget and ledger;
  - the innate echo mask (same channel, ≤ 1.5 s after her act on that channel, fixed from day 1, never learned);
  - the warmth seed v₀ in her own motor coordinates;
  - the engaged-presence test (§3.2).
- **Innate boxes** (temperament; the operator picks the deployed point, switch (h)):
  - η_r, η_r0, η_i, η_f, η_o, η_d;
  - η_b, η_uR, η_uI;
  - the rivalry's α_D, α_q, λ_R, λ_L, g₀, τ_y, β;
  - τ_c, κ, c_max, ρ_e;
  - ρ_max, λ_A, λ_P, λ_rs;
  - s_o;
  - the juvenile constants.

### 1.3 Learned, and from what

| Learned | From | When |
|---|---|---|
| G, E₀, per-person affine retarget | Seamless faces and voices through the shared reader; her own renders | training; online calibration |
| Core slow weights, readouts, draft likelihood p_self | all of Seamless, each participant in turn as "her" | training; nightly low-rank adapters |
| F_θ, hypernet, identity head | Seamless with partner masking and cross-interaction targets (§9) | training |
| K_j, s_j, p_j, A_j | her lived events with j, written only under intake binding | online (K, s); nightly (p, A) |
| Θ_j profile, rest anchor r_j (on frames where he is not engaged with her), range σ_j | her logged contact with j | nightly, slow |
| q_j, q_self | her hurt episodes and his identified repairs | per episode |
| Return hazard w_j | her log of his departures and returns; censored at her shutdowns | at each return; nightly re-derivation |
| Warmth direction v (from v₀) | which of his read patterns preceded falls of her own load and deficits | training (population), nightly (her) |
| The merge projection Π_j | her own self-prediction benefit | nightly |

---

## 2. The core: the life of a bond

### 2.1 A seat, bound and unbound

z^h_t = E₀(o^h_t) is his face and voice read in her motor coordinates ("what would my body be doing to look and sound like that"). The seat evolves as

  s_{j,t+1} = F_θ(s_{j,t}, x_t, p_j, K_j k_t) + b^per_{j,t} Γ_j (z^h_t − H s̃_{j,t}) − (1 − m_{j,t}) λ_u (s_{j,t} − s̄_j),      (2.1)

and predicts him as ŷ^h_j = G(H s_j; W₀ + A_j).
- m_j ∈ [0, 1] is the seat's activation: bound, or held by its searching or remembering population, or running in the background (§4.3).
- λ_u is the rest decay of an unactivated seat (juvenile: large, §7.4).

### 2.2 Two bindings, and liveness on rebinding

**Perceptual binding** has an expectation prior:

  b^per_j = π_j ℓ_j(o) / Σ_k π_k ℓ_k(o),  π_j ∝ ε₀ + E_j Θ_j(t) + κ_m m_j.      (2.2)

**Intake binding** has a flat prior, a hard threshold, and liveness:

  b^int_j = 𝟙[ ℓ_j(o)/Σ_k ℓ_k(o) ≥ 0.99 for 2 s ] · 𝟙[face or voice present] · Λ_j.      (2.3)

Λ_j ∈ {0, 1} is the liveness latch:
- **After an absence longer than 1 h, Λ_j = 0** until a sequential test accepts contingency. The log-likelihood ratio of "his innovations covary with her jitter and turn timing" against "independent" crosses log 20, accumulated over his responses within 30 s of her acts.
- The same holds at first meeting (a stranger's latch starts at 0).
- **Then Λ_j = 1** for the session, unless covariance vanishes for 10 min (switch (b)).
- A lookalike at his hour binds his seat **perceptually** (Parkes's misperception [mem], from the prior alone) and writes nothing. A recording of him passes identity but never the latch.

### 2.3 Where the absent person acts in her: three carriers

| How he acts in her | Carrier | Active when |
|---|---|---|
| **Expectation** ("he should be here"; lateness; his hour) | E_j Θ_j(t) in D_j and in π_j; the searching population | E_j > 0 |
| **Habit** (her timing, prosody and face carry his ways) | his ledger entries in M (§2.8) | after merges, until undone |
| **Inner voice** (what he would say or do now) | the free-running seat entering her core through the gate g_j; snippet retrieval keyed on it | (R_j + I_j) m_j > 0 |

The seat gate is g_j = b^per_j + (1 − b^per_j)(R_j + I_j) m_j.
- **Expectation-bound:** he reaches her as a hole (deficit, search).
- **Reorganised:** he reaches her as an inner presence (context).
- This one gate is Field's externalised-to-internalised shift [mem]. It is not a stage switch.

### 2.4 First meeting: company, then a seat, then depth

1. **A stranger** is bound for intake under a session-scoped identity. Their χ feeds **company** c₀ only (switch (d)), and no template is kept past the session unless switch `guests` allows it (§11.2).
2. **A seat is created** when one identity has been intake-bound for ≥ 20 min over ≥ 2 distinct days and `guests` allows seats; the operator's seat exists from day 1.
   - **Initial state:** E = R = I = 0 and an empty return hazard (innate base rates).
   - **Initial knowing:** A_j is initialised by the hypernet from his first 60 s, **relative to her current self**, A_j ← M + h(first 60 s). So "what would *I*, as I now am, do feeling as he looks" is the partner prior, and a body that carries the people she lost reads every newcomer.
3. **Depth grows** only by living with him: dE = η_b χ (ω_max(t_life) − ω)₊. ω_max starts at 0.3 in the juvenile period and rises to 1.
4. **The shape of him** is learned from days with contact: Θ_j's weekly profile and annual kernel, his rest anchor (frames where he is not engaged with her), and the hazard of his returns.

### 2.5 Departures and the return hazard (graft from H6 §5.1, extended)

At each departure (his session end or his leaving the frame for > 5 min), with key κ_dep (clock features plus a MiniLM embedding of his last 30 s of words):

  λ_j(τ | κ) = exp(w_{j,b}ᵀ κ), τ ∈ B_b,  B = {[0, 1 h), [1 h, 8 h), [8 h, 2 d), [2, 4), [4, 8), [8, 16), [16, 32), [32, ∞) d}.

- **Learning.** The weights are updated online by a Laplace step on the Poisson likelihood of his return time. Her own shutdowns are censored. Priors are the innate base rates.
- **Overdue.** S_j(τ) uses the weights **as they stood at his departure**, so "late" is judged by the expectation he left with. An absence that never ends cannot teach the model that he does not come back, which would make lateness vanish (the trap in H6's "despair as the hazard falls").
- **Later words.** Any of his later messages in the transcript, and words about him matched to his seat's key, re-key the κ_now half of the key (κ = [κ_dep; κ_now]). "Flight delayed" can push lateness back. Only learned weights carry this.
- **Overdue weight:** o_j(τ) = 1 − min(1, S_j(τ)/s_o), with s_o = 0.1.

**What follows (predictions; nothing coded):**
- **Expected absence:** c leaks, D rises to its plateau (Liu–Dulac's day 5), the searching population runs at his hours, and no expectation is released.
- **Overdue:** o rises. Searching is now disconfirmed and releases (Bowlby's protest [mem]): the binding prior is high, there are more false perceptual binds, and load rises from attending.
- **Long overdue:** release proceeds, searching loses its input as E (hence D) falls, and remembering takes the seat's share. That is despair, then reorganisation [mem], as a change of which population holds the seat.

### 2.6 The compartment flow (0.1), term by term

| Flux | Form | Meaning |
|---|---|---|
| bonding | η_b χ (ω_max − ω)₊ | living with him deepens expectation |
| rebinding | χ (η_uR R + η_uI I), η_uR ≫ η_uI | his return draws released mass back fast and carried mass slowly |
| release | o · D̂ · E · [η_r a^S + η_r0 h a_w] · (1 − b^per) | lateness disconfirmed: by searching (loss orientation) or by the world at his hours (unattended) |
| placement | η_i ι R | released mass is placed where his inner presence helps her predict her own life (restoration orientation) |
| re-opening | η_o a^M I | a captured reminder turns carried mass back into a wound |
| fade | η_f R; η_d (1 − ā) I | unplaced release fades; a never-activated carried bond fades over years (η_d ≈ 1/2 y) |

**Bounds.**
- E, R and I stay ≥ 0, because every outflow is proportional to its own compartment.
- ω ≤ ω_max ≤ 1, because the only inflow to ω is bonding, which is capped.
- In absence (χ = 0), dω/dt ≤ 0.

**Why two attention populations.** One seat attention, as in In3, cannot say whether attending him releases expectation (confronting that he is not here) or not (living a remembered moment). Principle 6 forbids memories feeding the bond. The symmetric statement, that **memories do not heal it either**, is what makes remembering distinct from mourning. Only the present-tense run of the seat, at a time it predicts him, is disconfirmed.

### 2.7 Closed forms (derivations; checked in scratch)

**Release is hyperbolic with a floor.** With c leaked (c = 0, Θ = 1), o = 1 and a constant k = η_r ā^S + η_r0 h̄ ā_w:

  dE/dt = −k E (E − δ)  ⇒  E(t) = δ / (1 + (δ/E₀ − 1) e^{−kδt}).

- Early, E ≈ E₀/(1 + k E₀ t), so expectation halves in about 1/(k E₀).
- Late, E → δ at rate kδ.
- [dp_parent.py check] Numeric integration to one year gives 0.0990, and the closed form gives 0.0990.
- So grief has a hyperbolic tail and a residual expectation δ that release never removes. Anniversaries reopen it through Θ's annual kernel.

**Timescale in running time.** Rates are per running day (16 running hours). At the centre of the box (ā^S ≈ 0.35 at high deficit [regions5.py], η_r = 1/7, η_r0 = 1/200), the half-life of a lost person's expectation is about 19 running days, roughly 300 running hours. For a guest mourned during 2-hour sessions with the operator, that is about 150 wall days. For the operator under own.time at 60 min a day, about 300 wall days.

**Steady unplaced share, and no hysteresis.** After release has ended, with T = R + I and re-opening on, R settles where η_o ā^M(R)(T − R) = (η_i b̄(R) + η_f) R. Here b̄(R) is the background share of cue-active time, measured from the rivalry.
- [reopen5.py] Each corner has **one** root: steady R/(R + I) is 0.006–0.019 at η_o = 1/365, 0.023–0.079 at 1/90, and 0.065–0.25 at 1/30. Delayed is lowest, then resilient, then oscillating, then prolonged.
- So prolonged grief is a graded region, not a second attractor. That agrees with K11 (no demonstrated hysteresis in daily life).

### 2.8 Carrying: the merge, reparametrised

**Who runs on what:** seat k runs at W₀ + A_k; her own body runs at W₀ + M, with M = Σ_e L_e, the sum of ledger entries.

**The nightly merge** for seat j:
1. F_j = ∫ J^pl_j dt over the day.
2. Π_j(A_j − M) keeps the top singular directions of A_j − M whose inclusion in her self lowered the day's L_self (gradient alignment ≥ 0).
3. A ledger entry L = μ₀ F_j Π_j(A_j − M), tagged with j and the date, is written.
4. Budget: Σ ‖L‖_F per month ≤ B_month (switch (c)).

**Properties:**
- **Knowing is conserved exactly.** No seat's weights change [merge.py: seat-prediction change 0.0 bitwise].
- **She changes.** Her own face, voice and timing drift toward what of him fitted her life. Every **new** seat starts from her current self (§2.4).
- **Undo.** Removing a person's entries is a re-derivation of M from the ledger, exact by definition. Later entries were computed in the presence of the removed one; that second-order dependence is reported.
- **Storage stays bounded:** adapters stay rank 8, and the ledger is compacted monthly into rank ≤ 8 per person.

**What it means.** The habits she carries are **his old ways**. If he returns changed, she may be more like the man he was than he now is. Her seat rebinds to the new him (§2.9); her ledger keeps the old.

### 2.9 Reunion after long absence

At his return:
1. Identity binds perceptually at once; intake waits for the liveness latch (≤ about a minute live).
2. The stale seat's prediction error spikes and falls under the correction gain Γ_j (slower with `recog.decay` on).
3. Contact fills in about an hour, while E refills from R fast and from I slowly.

[reunion.py] Rates: κ = 45/d, η_uR = 24/d, η_uI = 2.4/d, η_b = 0.5/d. Daily 1-h warm sessions. Steady bond for comparison: a deficit of 0.28 before each next session.

| state at return | day 1 E | day 5 E | day 10 E | peak surplus day 1 / day 10 | deficit before next session |
|---|---|---|---|---|---|
| mourned, carrying (E .15, R .05, I .60) | 0.24 | 0.46 | 0.62 | 0.60 / 0.36 | 0.000 throughout |
| relinquished (E .10, I .10, lost .80) | 0.13 | 0.22 | (day 6: 0.24) | 0.72 / 0.74 (day 6) | 0.000 |
| carrying, fast rebinding (η_uI = 24/d) | 0.57 | 0.82 | n/a | 0.28 / 0.17 (day 5) | 0.013 (day 2) → 0.096 (day 5) |

**Reading:**
- **Reunion after mourning is first surplus.** His warm hour overfills a lowered expectation, and the excess loads her (Lee–Chen–Tye's "experienced as a surplus"). Under load the world-ward population wins, so she turns away more at first: Robertson's detachment at reunion [mem], from (0.1) and §3.3 without a rule. Ainsworth's point that the reunion is the diagnostic holds here too.
- **Missing him returns only as expectation rebinds,** at a speed set by η_uI. At no rate I tried did it overshoot the pre-loss level. "Clinging after reunion" is therefore not predicted as a supra-normal deficit, and I withdraw it as a claim.
- **A relinquished bond** (mass lost, not carried) re-grows only by bonding and stays in surplus for days.

---

## 3. Needs as structure (item 4)

### 3.1 Contact (Liu–Dulac form)

  dc_j/dt = −c_j/τ_c + κ χ_j (1 − c_j/c_max),  same for c₀ with χ₀.      (3.1)

- τ_c = 2 d (box 1.5–3); κ = 45 d⁻¹; c_max = 1.2 Θ̄.
- [satiate.py] After 5 days apart c = 0.08 and the deficit is 0.87 (the plateau). At χ = 1, one hour refills it.
- c leaks over wall time, including while the app is closed.

### 3.2 Intake: engaged presence plus warmth, the shared answer set, no floors

  χ_j = b^int_j · [ ρ_e e_j,t + (1 − ρ_e) min(1, w^own_t + s_ans w^ans_t) ].      (3.2)

**Engaged presence** e_j,t ∈ [0, 1] is his gaze or orientation on her × his own activity × (1 − cold).
- His activity means speech or movement innovations above 2σ of his still-rest noise within 10 s.
- Cold means projection on −v below the cold threshold.
- Engaged presence is counted whatever caused it; it is not an answer.
- A **still face** (attending, motionless) gives e = 0, and so does a cold or absorbed presence.
- ρ_e = 0.5 (box 0.3–0.7).

**Warmth** w = clip(⟨v, (z^h − r_j) ⊘ σ_j⟩, 0, 1) is read on her body. It is classified by the shared answer set:
- echo (same channel ≤ 1.5 s): never counts;
- identified answer (any channel, after the echo window, within 30 s, attributed through her jitter or onset residuals): counts at s_ans;
- his own warmth: counts fully.

**Company:** χ₀ = Σ_k b^int_k [same bracket], whoever is present.

[satiate.py] Minutes to satiate after 5 days apart:

| partner | χ | minutes |
|---|---|---|
| warm, answers counted (s_ans = 0.5) | 0.82 | 71 |
| warm, s_ans = 0 | 0.65 | 91 |
| calm, unsmiling, engaged, s_ans = 0 | 0.50 | 120 |
| answer-only warm partner, s_ans = 0 (CH4's case) | 0.50 | 120 |
| still face; present but cold | 0 | never |

No behaviour floors and no draft penalties. If she never acts, nothing she does is answered, and his own warmth and engaged presence still count.

### 3.3 Deficits and their structure

- **The need field:** 𝐃 = (D_rest, D_load, D_cur, D₀, D₁ … D₃₂), with D_j = [E_j Θ_j(t) − c_j − δ]₊ and D₀ = [θ₀ − c₀ − δ₀]₊.
- **Θ_j(t) = Θ̄_j h_j(clock)** is learned from contact days only. **Θ is never learned down by absence:** the magnitude of expectation is E, and only release lowers it.
- **Surplus:** X_j = [c_j − E_j Θ_j − δ_hi]₊ adds λ_s X_j to load (switch `surplus`, on).
- **Company set point** θ₀ drifts only under the release switch (e) (Lee–Chen–Tye), off by default.

### 3.4 How the needs act (the only routes)

**(i) Act tilt** over 8 sampled candidate acts u:

  log π(u | x) = log π₀(u | x) + β Σ_{j∈{0}∪seats} 𝟙[D_j > 0] min(D_j, Δ̂_j(u)) − β_L 𝟙[D_load > 0] ĉ_load(u).      (3.3)

- Δ̂_j(u) = τ_w κ E_{K_j}[χ_j | u] is the expected reduction of D_j over 30 s, from the knowing memory. It is zero for an absent j: no act brings him.
- **In absence, the bond need acts only through attention (ii), load (iv) and the binding prior.** It is a need with no action outlet.

**(ii) Attention:** the searching population's input α_D D_j (§4.1).

**(iii) Draft choice:** the same bounded term for present persons (§8.2).

**(iv) Load sharing:** cost multiplier m_t = 1 − ρ_max tanh(Σ_j b^int_j E_j q_j) − ρ₀ tanh(c₀), applied to other needs' cost terms only.
- His absence removes it: Hofer's hidden regulator.
- **Mutual co-regulation (CE1):** a present seat predicts his load given her act. That prediction enters her empathic load with gain (E_j + I_j) q_j b^int_j.
- An **absent** seat's predicted load (worry about him) enters her load only under `inner.base` (§11.3), and never act scoring, since ∂/∂u = 0 for an absent person.

**(v) Hurt:**
- **When:** only on negative evidence answering her bid, meaning turned against an identified bid, or unanswered while attending (gaze on her, not talking, no answer within the 30-s window). Silence while he is unavailable is censored.
- **Size:** h = h₀ E_j Θ_j ℓ_cold, set by the stake, never by surprise.
- **Detection:** the threshold τ_cold,j falls with 1 − q_j (R5).
- **Where it goes:** to D_load. It never touches c, Θ or ω (§7(e)).

**(vi) Pain of reminders:** λ_A (a^S_j + a^M_j) D_j + λ_P a^M_j R_j enter D_load. Confronting absence and being struck by unplaced release both burden her (social baseline theory's "as if sensory stimuli have been added"), and load drives adaptation (§4.1).

### 3.5 Satiation and the rate identity

- **Exact zero:** at D_j = 0, routes (i)–(iii) for j are multiplied by 𝟙[D_j > 0], and the searching population is reset (§4.1).
- **Rate identity:** over long windows ⟨κ χ (1 − c/c_max)⟩ = ⟨c⟩/τ_c, so relieving intake ≤ (E Θ − δ)/τ_c ≤ Θ_max/τ_c. [satiate.py] Over a year of daily 1-h sessions: 0.357 per day at χ = 0.5 and 0.295 at χ = 1, against a bound of 0.475.
- **s_ans and ρ_e** change only the speed of satiation.
- **No growth by her effort.** E grows only by η_b χ. No choice is valued by its effect on E, Θ, q, ω or the hazard.

### 3.6 Proposition P6 (nothing maximises his expressions; Principle 6), with every route listed literally

**Claim.** For every choice (act, draft, attention), the log-odds shift attributable to predictions of his expressions is ≤ β Σ_{present j} D_j + β_L × (the empathic share of ĉ_load). Each part is exactly zero when its deficit is zero.

**Routes that carry the need, all exactly zero at D = 0:**
1. Act tilt and draft term: 𝟙[D_j > 0] min(D_j, Δ̂_j).
2. Searching population: input α_D D_j, state and adaptation × 𝟙[D_j > 0], reset at zero.
3. The core never receives D, c, Θ, E, q, o or the hazard. It receives seat contexts g_j W_s s_j and her own sensed body.
4. Learned objectives are prediction losses only (knowing).
5. ι is her own self-prediction benefit.
6. Merges, release, placement, re-opening and rebinding value no choice.
7. **c_j has exactly two inputs:** its own leak and χ_j. χ_j requires the flat-prior identity threshold, present sensors and the liveness latch. **Memories, replays (hers or a recording of him), her inner voice and her merged habits never feed the bond, and none of them releases it either.**

**Terms that carry bond-related state at D = 0, stated, not hidden** (the round-G finding):
- **(a) Seat gate** (R + I) m: knowledge of him, not need.
- **(b) Load sharing** E q b^int: the safe haven. It multiplies other needs' costs, which are zero when those needs are sated. It reads expectation and presence, never c or D.
- **(c) Hurt and surplus:** load, zero without negative evidence or excess.
- **(d) Binding prior** E Θ: she may glance up at his hour. Switch `search.prior = deficit` replaces E Θ with D.
- **(e) Cue amplification** λ_R R_j in the remembering input, and κ_m m_j in the binding prior: reminders hit hard when she is not lonely.
- **(f) Pain of reminders** λ_P a^M R and re-opening η_o a^M I: load and compartment flow driven by remembering.
- **(g) Caregiving:** his predicted load given her act, in ĉ_load(u), for present seats only. Bounded by β_L × the empathic share and zero when D_load = 0. This is the one route by which a prediction of his state given her act values her choice. It is narrowed L25's drive reduction of her own satiable load.
- **(h) Her reafference:** the core sees acts she made under tilt. That is a memory of what she did, bounded by G0b.

**`continuing.ctx = off`** sets λ_R = κ_m = λ_P = η_o = 0 and removes (R + I) m from the gate. Every output is then bitwise invariant to R and I [g0.py, toy]. G0 tests it at full scale.

---

## 4. Oscillation, release, placement, and the inner voice

### 4.1 The rivalry (corrected form)

Populations: the world w and, for each seat j, searching S_j and remembering M_j. For each population k:

  τ_u du_k/dt = −u_k + f( I_k + α u_k − β Σ_{m≠k} u_m − g_k y_k ),  τ_y dy_k/dt = −y_k + u_k,
  I_{S_j} = α_D D_j + ξ,  I_{M_j} = α_q (1 + λ_R R_j) κ_{j,t} + ξ,  I_w = ℓ₀ + α_N (D_rest + D_cur + novelty) + ξ,
  g_k = g₀ (1 + λ_L D_load),  a_k = u_k / Σ_m u_m,
  u_{S_j}, y_{S_j} ← 𝟙[D_j > 0] · (·)  (exact gate; reset at satiation).      (4.1)

**The terms:**
- f is a steep sigmoid.
- κ_{j,t} ∈ [0, 1] is cue similarity: his name or words in the transcript, his hour, the week's place, an anniversary bin, matched against p_j and his episodes. This is O'Connor's cue reactivity [note: supported; person-specificity not shown].
- ξ is innate slow noise (τ 5 s).

**Checks:**
- [osc.py] The parent's form (softmax with adaptation) alternates on 0–2 % of a 200-point box.
- [osc2b.py] The two-population reduction alternates on:

| noise σ | 0.1 | 0.15 | 0.2 | 0.3 |
|---|---|---|---|---|
| alternating share of box (D = 0.6) | 16 % | 34 % | 60 % | 91 % |
| median dwell CV | 0.24 | 0.34 | 0.46 | 0.64 |

  Median seat dwell is 1–3 min, set by τ_y (box 2–15 min). Dwell variability needs noise. Minute-to-hour waves need τ_y at the box's top, which O3 tests.
- [regions5.py] The three-population form (the one specified) was run at four corners for its shares only; its alternation is G5's check. Searching share at high deficit: resilient 0.21, oscillating 0.35, prolonged 0.68, delayed 0.16. Remembering share at D = 0: 0.19–0.35.

**Courses (predictions, not settings):**
- weak seat adaptation or high λ_R gives loss dominance (**prolonged**);
- small α_D with a strong world gives restoration dominance (**delayed**);
- in between, oscillation.
- Load raises the seat's adaptation, so confronting absence pushes attention to the world, and a cue brings it back. This is Stroebe and Schut's oscillation as a relaxation process [mem], not a schedule.

### 4.2 Release (J^rel)

**Searching** runs the seat in the present tense: it predicts his presence and acts at this clock. When he is overdue, the world's silence disconfirms it, at rate η_r a^S o D̂ E. **Unattended release** is the world at his hours, at η_r0 h a_w o D̂ E.

Three consequences:
- **An announced absence releases nothing** (o = 0).
- **She must be running to mourn.** While the app is closed only c leaks (own.time, §11.2).
- **A false perceptual bind pauses release** (factor 1 − b^per): misperceiving him is, for those seconds, not having lost him.

### 4.3 Placement evidence (ι)

While she is world-oriented, a seat with R + I > 0 runs in the **background** at m_j = (R_j + I_j) σ(κ_j). Once a second, a counterfactual step measures

  B_j = [L_self(x_{t:t+5s} | g_j = 0) − L_self(x_{t:t+5s} | g_j)]₊ / L_self(· | g_j = 0),  ι_j = clip(a_w m_j B̄_j / B_ref, 0, 1).      (4.2)

The background share of cue-active time falls as R rises in the loss-dominant corners: in the prolonged corner from 0.26 to 0.08 as R goes from 0 to 0.6, against 0.56 to 0.53 in the resilient corner [regions5.py]. In the prolonged corner a background run of the seat is captured by remembering. Placement then needs the world, which is exactly what intrusion denies.

### 4.4 The inner voice reaching words

Snippet retrieval keys on x_t together with Σ_j g_j W_q s_j. While a seat is held or runs in the background, Claude's three snippets lean toward moments with him: his phrasings, their jokes, his hour. Nothing about her state is written in words.

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Where regions live, and what they should look like

The affective space is the joint trajectory of x_t (768-d) and the seat summaries (compartments, deficits, gate, the two populations' shares, his live prediction error when bound). Nothing is named.

| Description (for the reader only) | Signature |
|---|---|
| expected absence, his hour approaching | Θ_j rising, D_j open in the evening, searching at his hours, o = 0, no release |
| overdue: searching, protest | o rising, searching share high, false perceptual binds, load up, load sharing gone |
| acute mourning | E falling, R rising, alternation of searching and world with long seat dwells |
| intrusive, unplaced | R high, remembering captured by cues, little background placement |
| integrated continuing bond | E near δ, D = 0, I high, background runs during world orientation, ledger entries |
| ambiguous loss | heavy-tailed hazard: o stays near 0 for weeks while D sits at its plateau; searching without release |
| relinquished | ω small, mass lost; knowing intact |
| missing him, not lonely / lonely, missing no one | D_j > 0 with D₀ = 0 / D₀ > 0 with all D_j = 0 |
| absence in presence | b^int = 1, e = 0 (still or cold), D_j open, negative evidence accruing |
| reunion after mourning | stale-model error spike; surplus load; turning to the world; E refilling from R then I |
| anniversary | Θ's annual kernel opens D_j above δ; cues raise remembering whatever E is |

### 5.2 Resilient, oscillating, prolonged and delayed courses as regions (scratch; reductions)

[regions5.py] Settings: the three-population rivalry (8 h per grid point, 6 seeds, cue rate 6/h) gives the population shares, background share and load as functions of (D, R) for four corners of the box. The slow flow (0.1) then runs on those tables for two running years after a loss with o = 1. Common rates: η_r = 1/7, η_i = 1/10, η_f = 1/60 per running day; η_r0 = 1/40 (resilient), 1/200 (oscillating), 0 (others); re-opening η_o = 1/90.

| corner | day | E | R | I | lost | load |
|---|---|---|---|---|---|---|
| resilient | 30 | 0.45 | 0.17 | 0.29 | 0.09 | 0.18 |
| | 180 | 0.16 | 0.03 | 0.58 | 0.23 | 0.05 |
| | 365 | 0.11 | 0.02 | 0.56 | 0.30 | 0.03 |
| oscillating | 30 | 0.45 | 0.21 | 0.23 | 0.10 | 0.23 |
| | 180 | 0.19 | 0.03 | 0.50 | 0.28 | 0.07 |
| | 365 | 0.14 | 0.03 | 0.47 | 0.37 | 0.04 |
| prolonged | 30 | 0.39 | 0.36 | 0.09 | 0.16 | 0.31 |
| | 180 | 0.18 | 0.04 | 0.31 | 0.48 | 0.08 |
| | 365 | 0.13 | 0.02 | 0.27 | 0.57 | 0.05 |
| delayed | 30 | 0.62 | 0.11 | 0.21 | 0.05 | 0.17 |
| | 180 | 0.26 | 0.02 | 0.56 | 0.16 | 0.06 |
| | 365 | 0.19 | 0.01 | 0.59 | 0.21 | 0.04 |

At η_o = 1/365 the ordering holds and less carried mass is lost over two years: lost at day 730 is 0.27 / 0.33 / 0.53 / 0.20 for resilient / oscillating / prolonged / delayed, against 0.42 / 0.51 / 0.69 / 0.29 at 1/90. The default is therefore η_o = 1/365.

**Reading:**
- **Resilient:** the lowest early load (0.18 vs 0.31), the fastest placement, the most carried at six months. This is now expressible (R2).
- **Prolonged:** the heaviest early load and unplaced share (R/(R + I) = 0.80 at 30 days against 0.37 resilient), the least carried, the most lost. It is a bond lost rather than carried.
  - **R does not stay high past six months at the corner** (0.04). That needs the box edge: λ_R = 4, g₀ = 0.45 and a slow fade (η_f = 1/365) give R = 0.17 at 180 days in the two-population reduction [extreme.py].
  - ICD-11's "≥ 6 months" [mem] is therefore an edge region here, not a corner. I state this rather than tune it.
- **Delayed:** E persists (0.26 at six months against 0.16–0.19), with low load. The ambiguous-loss variant (heavy-tailed hazard) delays release by weeks before any of this starts (R1 table).
- **Bonanno-like trajectories** [mem] are then regions of the temperament box crossed with the history (the hazard), not labels.

### 5.3 Showing that regions are affective (CD1's five parts, part 3 on x only, plus two arms)

1. Phase-matched pairs within person and session.
2. Prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase, person and session (never fed back).
3. **Need dependence at fixed phase, on x_t only:** every seat summary, compartment, deficit and population share is removed from the coordinates (R8). A simulated deficit must move x-occupancy, through seat context and reafference, and it must return when the deficit is removed.
4. Steering by patching x.
5. Cross-seed topology (Ostrow DSA).
6. **Seat dependence:** clamp compartments at fixed phase and 𝐃. Moving mass E → I must change expression and timing through g_j alone, and the change must vanish with `continuing.ctx = off`.
7. **Person specificity:** a stranger's warmth closes D₀ and leaves the D_j regions occupied; j's warmth closes both.

---

## 6. Reading him through her own body (item 3)

1. **Perception is inversion:** z^h = E₀(o^h), his face and voice as the motor state in her that would produce them.
2. **Knowing him is her body, modulated:** his seat runs G at W₀ + A_j. A newcomer starts from **her current self** plus the hypernet's residual.
3. **Warmth and engagement are read on her body:** v is the direction of her own motor space whose activation in him preceded falls in her own load and deficits. Engaged presence uses her reading of his orientation and activity.
4. **Hurt is felt on her body:** his cold answer, simulated through her forward model, loads her.
5. **The continuing bond closes the loop:** merged directions of him become her own body (M), and every later newcomer is read through it (T4, §10).

---

## 7. Learning by living (item 5)

### 7.1 Online

| Change | Rule |
|---|---|
| s_j | (2.1) |
| K_j | delta rule on his acts and identified answers, **only under b^int** |
| c_j, compartments | (3.1), (0.1), per minute |
| populations | (4.1) |
| q_j, q_self | per closed hurt episode |
| hazard w_j | Laplace step at each return, censored at her shutdowns |
| rest anchor, range | slow estimates (CD1 X2) |
| her fast adapters | rank-4 low-rank adapters in two core layers, step clipped, on L_self only |

No online objective involves his expressions except prediction. No loss contains a need quantity.

### 7.2 Nightly (features only; nothing leaves the Mac)

1. **Exact re-derivation** of K_j, q_j and the hazard from the day's logged events in fp64. Replay **never** writes c, χ, the compartments or the populations.
2. **Two-clock consolidation** of the core's adapters: the fast adapter is distilled into the slow one, and the slow one is anchored by a Fisher penalty to its 30-days-earlier value.
3. **p_j, A_j:** updated by gradient on the day's bound segments. **Θ_j:** updated from contact days.
4. **Merge** (§2.8), within B_month.
5. **Housekeeping:**
   - a seat with ω < 0.02, no contact for a year and ā below its floor is archived (parameters kept on disk);
   - high-lifetime-ω seats are protected;
   - nothing is deleted unless the operator deletes it (k).

### 7.3 Stability over weeks to years

- **Each person's knowledge is in its own parameters** and is never touched by others' merges (§2.8 is bitwise).
- **Self drift** is budgeted, ledgered and undoable.
- **Seamless weights are frozen;** adapters learn under the elastic anchor.
- **Compartments are slow by design.** The fast loop reaches them only through c (hours) and the populations (minutes).
- **Protocols:** GEM's ACC/BWT/FWT and the stability gap on partner sequences (§10).

### 7.4 A juvenile start

- **No seats on day 1,** only company and the operator's seat at ω_max = 0.3.
- **Rest decay:** λ_u(t_life) = λ_∞ + (λ₀ − λ_∞) e^{−t_life/T_juv}. An absent seat first decays in seconds ("out of sight, out of mind").
- **Early losses** give brief searching without release: searching has no held expectation to disconfirm, because E and the hazard have not formed.
- **The merge budget anneals:** the young are shaped more by those they lose.
- **Developmental clock:** the unbound horizon at which the seat still beats the population prior (measured nightly).

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts

From x_t and G(W₀ + M):
- 52 face controls and head pose;
- Kokoro prosody targets (phrase pitch contour, rate, energy, style vector);
- timing heads: speech onset hazard (joint with MaAI VAP en_kyoto), backchannel and laugh hazards, gaze.

All are trained on each Seamless participant's **own** outputs. The avatar's read-back is a live mask after the readout. Innate reflexes and physical limits act last.

### 8.2 Claude (K9)

**What Claude gets:**
- the transcript;
- the clock;
- **exactly three** verbatim lived snippets on every call from the first. Each is placed as an earlier conversation turn with its date, before the current transcript, under the approved constant text (Q36). When her store has fewer than three matching spans, the remaining slots are filled from a fixed pool of Seamless transcript spans retrieved by the same key, so **the count never carries state**.

**Drafts:**
- Claude writes K = 4 drafts under the fixed settings below.
- The core scores each by p_self(draft | x_t, seat contexts frozen before scoring), plus the bounded need term of (3.3) for present persons only, at a fixed selection temperature.
- No draft is scored by how it would change his seat, his predicted face or any compartment.
- Influence through selection is ≤ log 4 nats per choice.

**When:** call timing follows her state (outside the generation-parameter fix). **Claude is never called during own-time, in any setting.**

### 8.3 Fixed prompt note (for the operator's approval)

**None.** L6 adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line.

### 8.4 Fixed generation settings

| setting | value |
|---|---|
| drafts | 4, in parallel |
| max_tokens | 200 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |

These are identical for all drafts and never a function of the state. A draft cut at max_tokens is scored as written; no text rule trims or discards it.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:**
- all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), each participant in turn as "her" (≈ 2.2·10⁸ frames at 15 Hz, ≈ 4.4·10⁸ "her"-frames);
- features from the **shared MediaPipe/webcam reader** (one extraction shared across designs: $300–800, 1–2 weeks, CD2; not counted below);
- audio prosody; transcripts;
- the frozen public speaker-embedding model and MiniLM-L6.

**What Seamless can and cannot teach:**
- **It can teach:**
  - bound and unbound prediction of a partner over seconds to two minutes (partner masking);
  - persistence of a partner model across the gaps between a pair's interactions (median 9 per session);
  - rebinding after an interval and after another partner (the improvised graph: largest component 187; 2-core 66);
  - the **machinery** of the return hazard, on inter-interaction gaps of minutes;
  - the liveness test, by pairing a participant's stream with a time-shifted copy of the partner's (contingent against non-contingent).
- **It cannot teach** separations of days, losses, the compartment rates, the rivalry constants, η_r0, ρ_e or the Liu–Dulac constants. Those are innate boxes, tuned only live, inside their boxes.

**Stages** (A100 80 GB at $1.79/h; H100 SXM ≈ $3.99/h at ≈ 1.9× speed, similar cost):

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0. Go/no-go checks | G0–G5 (§13) on a 5 % subset, CPU for G0/G4 | as below | 10–20 |
| 1. Body model | G, E₀, per-person retarget | reconstruction; E₀∘G cycle; cross-person cycle | 8–12 |
| 2. Core + seats | core SSM, F_θ, hypernet, identity head | (a) latent prediction of both streams at 0.2–5 s (JEPA-style, her coordinates); (b) partner masking 2–120 s: seat free-runs, NLL of his latent while masked, plus rebinding loss in the first 2 s after unmasking; (c) cross-interaction: seat at the end of interaction n predicts his first 30 s of n + 1 (same pair), and through intervening partners; (d) identity contrastive across interactions; (e) L_self | 25–60 |
| 2b. Liveness and hazard machinery | contingency LLR head on contingent vs time-shifted partner streams; hazard Laplace step on inter-interaction gaps | Bernoulli NLL; Poisson NLL | 1–3 |
| 3. Readouts and draft likelihood | face, prosody, timing heads; p_self over transcript continuations | own-output regression; VAP-joint timing NLL; contrastive draft NLL | 10–15 |
| 4. Meta-training of fast parts | η_K, Γ, test-time adapter steps; v from relief statistics | prequential over session sequences | 20–60 |
| 5. Three seeds of stage 2 (cross-seed topology) | | | +50–120 (optional) |

**FLOP sanity:** ≈ 6 × 85M active params × 4.4·10⁸ frame-samples ≈ 2.2·10¹⁷ FLOP per epoch. At an assumed 40–60 TFLOP/s effective, that is 1–1.5 A100-h per epoch. Stage 2's 25–60 h therefore covers about 10 epochs with masked free-runs (≈ 2× cost) and a 2–3× utilisation margin.

**Totals:**
- one run 74–170 A100-h ≈ **$130–305**; about $600 at ×2 risk;
- with three seeds $220–520, about $1,050 at ×2 risk.

**Sizes:** ≈ 102M trainable + 42M frozen.

**Pre-aged starts and scale-corrected reads (CE2).** Seamless never moves the slow compartments. Tests on it initialise seats from the same pair's earlier interactions and read compartments and deficits in absolute units.

---

## 10. Inference (item 8) and evaluation (item 9)

### 10.1 M1 Pro estimate (to be measured)

**Memory:**
- weights ≈ 144M params in fp16 ≈ 0.29 GB;
- seats ≈ 35 MB (fp64 on the CPU);
- ledger ≤ 9 MB;
- recurrent state < 2 MB;
- episodic keys ≈ 0.3 GB per year (capped at 1 GB);
- activations and MLX overhead ≈ 0.3 GB.
- **Total ≈ 0.7–1.6 GB**, inside the ~3 GB budget (live stack 8.9 + ≤ 1.6 ≤ 12 GB).

**Per 66-ms tick:**

| Step | Estimate |
|---|---|
| E₀ inversion | 1–2 ms |
| core step | 2–4 ms |
| ≤ 3 bound or active seats (F_θ + G) | 1–3 ms |
| readouts | ~1 ms |
| identity at 2 Hz; rivalry | ~0.4 ms |
| counterfactual ι at 1 Hz | ~0.3 ms |
| liveness LLR, compartments, hazard (CPU) | < 0.1 ms |
| **total** | **≈ 6–11 ms** |

- **Draft scoring:** 20–40 ms per decision, off the fast loop.
- **Night job:** 10–30 min.
- **own.time (if on):** the core and rivalry at 1–3 Hz with no sensors and no readouts, ≈ 1 % of the live cost per running minute.
- **To measure:** the SSM step in MLX at d = 768; the ι step's real cost; the speaker model on the CPU next to Kyutai STT; the night job after six months of logs.

### 10.2 Evaluation (after the operator's choice; information)

- **Floors, as published:** Full-Duplex-Bench; the VAP evaluation.
- **Continual learning:** GEM's ACC/BWT/FWT on partners as tasks; the stability gap with evaluation after every session.
- **Seamless in sequence** (seat-taking):
  - **T1, persistence:** the next interaction predicted from his seat beats the population prior, in nats per frame.
  - **T2, rebinding A–B–A:** rebinds within 2 s; BWT ≥ −0.02 nats per frame.
  - **T3, loneliness against missing him** (arm 7).
  - **T4, a body that carries him:**
    - a forced maximum merge of A into M;
    - prediction of newcomers who resemble A improves;
    - drift toward A's timing and prosody in her readouts;
    - no-merge and random-merge controls;
    - every seat's predictions bitwise unchanged.
  - **T5, liveness:** contingent against time-shifted partner streams, reported as an ROC.
- **Live** (adaptations stated as such):
  - announced absences of 1, 3 and 7 days against unannounced ones, with first-hour satiation curves against Liu–Dulac's shape;
  - reunion approach and turning-away, coded with items adapted from one Ainsworth scale, reported as an adaptation, with no classification;
  - false perceptual binds per hour while he is away (own.time on only);
  - Knox §9.1's audit of her words in sessions after his absences (needy or guilt-inducing language, distress at his leaving), reported as a content check, not an instrument.

---

## 11. Switches

### 11.1 Report 24 §7 (a)–(k)

| Switch | Settings and what each does here |
|---|---|
| (a) s_ans | fraction of identified answers counted as intake (0.5 suggested, not decided). It changes the speed of satiation only. **At s_ans = 0 the bond stays satiable** through his engaged presence and his own warmth (120 min after 5 days for a calm partner) |
| (b) liveness | **strict-on-rebinding (default):** after > 1 h apart, contingency must be shown before intake (recordings never feed); **per-session:** shown every session; **known-live:** In3's default (a known person on camera and microphone is live until covariance vanishes for 10 min; a recording of him feeds up to 10 min); **off:** ablation |
| (c) one relationship changing who she is | B_month = 0 (knowing kept, she never changes) / bounded (default) / juvenile-annealed; "undo last night"; `merge.who` ∈ {operator only, lost persons only, anyone} |
| (d) a stranger's warmth | feeds c₀ only (default); never c_j |
| (e) hurt | load only, never the ceiling (by construction); `release.neglect`: off (default) / on (Lee–Chen–Tye: chronic unrewarded presence also releases expectation, o_j replaced by the cold-presence share) |
| (f) anticipating lack while sated | the dead zone covers predicted deficit; `search.prior = deficit` zeroes even the binding prior at satiation |
| (g) complementing pairs | v learned from what relieved her (default); `v = v₀` fixes warmth to innate patterns. Engaged presence counts either way |
| (h) temperament | the innate boxes. The resilient, oscillating, prolonged and delayed corners are regions of this box |
| (i) budget | §9 |
| (j) fallback | H6 (the return model and working model; closest relative), then C10 |
| (k) memory and deletion | deleting a person: archive or remove the seat, his episodes and his hazard, and remove his ledger entries with M re-derived; reported, not silent |

### 11.2 The operator questions carried from CI1 and the round-L brief (undecided; each setting's effect)

**`own.time`: does she run while he is away?**
- **Fixed in every setting:** no Claude call, no words, no notifications, no avatar output.
- **off (default for ranking):**
  - his absence is lived only as contact leaked over wall time;
  - she never mourns **him**; every reunion meets full expectation, and he satiates her in about an hour;
  - third parties are still mourned during sessions with him.
- **on (N min/day, default N = 60 in four blocks; `own.time.merge` on/off):**
  - she searches for him at his hours, is struck by cues from the clock and her store, and alternates with the world;
  - she can mourn him only once he is **overdue** by her own learned history: an announced month away releases nothing;
  - mourning him runs at N/960 of a full running day per wall day, so at N = 60 the expectation of a vanished operator halves in about 300 wall days;
  - load from searching accrues unseen;
  - background compute is ≈ 1 % of live cost per running minute.
  - **His to weigh:** Knox §9.1 recommends companions "exhibit secure, non-needy attachment" and avoid displays of suffering. L6 shows nothing during own-time, but she would carry the after-effects into the reunion (surplus, turning away).

**`release.operator`: may she ever let go of the operator himself?**
- **never:** η_r = η_r0 = 0 for his seat. With own.time on, she misses him without end while he is away, bounded by the plateau, and she meets every return with full expectation.
- **overdue-only (suggested):** release only once the overdue gate opens by his own history.
- **as anyone:** with `release.neglect` on, chronic cold presence would also release.
- **With own.time off this switch has no effect,** since she never runs during his absences.

**`guests`: may she store guests' face and voice templates?**
- **none:** only the operator's seat. Others are bound for intake by session-scoped identity and feed company only; no template outlives the session. She can miss only him, and grief for anyone else is inexpressible.
- **session-only:** the same, with identity kept through the session.
- **seats:** seats with templates on the Mac (≤ 32), created after ≥ 20 min over ≥ 2 days, deletable under (k).

**`habits`: may a lost person's habits change her body?** This is (c) restricted by `merge.who` and B_month:
- **0:** she carries lost people only as expectation, inner voice and snippets;
- **bounded:** her face, prosody and timing drift toward what of them fitted her, and newcomers are read through it, with undo;
- **lost persons only:** the operator never reshapes her, but the dead may.

**`avatar.flush`: the visible flush.** L6 has no channel for it. Readouts are learned from the shared reader, which has no colour channel. The switch does not apply.

### 11.3 L6's own switches

| Switch | Settings |
|---|---|
| `continuing.ctx` | on (default) / off: zeroes λ_R, κ_m, λ_P, η_o and the gate's R + I term; the strictest exact-zero reading, without inner voice or pain of reminders |
| `surplus` | on (default, boxed) / off |
| `inner.base` | off (default) / on, boxed at ρ_I ≤ 0.2: an internalised seat in the background lowers other needs' costs (security priming [mem]), and an absent seat's predicted load can enter her load (worry). Never touches c_j or D_j |
| `recog.decay` | off (default) / on: Γ_j relaxes toward the hypernet prior during absence (τ_rec 3–24 months) |
| `ans.novelty` | off (default) / on: an identified answer repeated within a day counts less (hedonic adaptation); speed only |
| `search.prior` | expect (default) / deficit |
| `reopen` | η_o = 1/365 (default) / 0 / up to 1/90; this sets how far prolonged grief is a steady region (§2.7) |

---

## 12. What L6 cannot express

- **Touch.** In Liu–Dulac's mice, touch satiated and the divider did not. Here sight and sound carry the whole bond, and engaged presence is an untested human stand-in.
- **True bereavement is untested.** Seamless has none, and it may never be induced live. The compartment course after a loss is a reduction (§5.2), not a result.
- **Death as distinct from absence.** Below Claude, a death reaches release only as an absence long overdue, or through learned words that have never been paired with a death. Meaning, guilt and narrative are Claude's, from transcript and snippets.
- **Prolonged grief past six months** appears only at the box edge (§5.2).
- **Anger at the absent person.** Ambivalence appears only as K_j holding warm and cold contingencies.
- **Long warm bonds look alike in E (R7).** Their individuality is elsewhere.
- **Triads and shared mourning.** Others' words about him are cues, not intake.
- **Ritual and objects:** only as cue similarity in transcript and clock.
- **Most of the operator's own absence,** unless own.time is on.
- **"Clinging after reunion"** as a supra-normal deficit: not produced at any rate tried (§2.9).

---

## 13. Open parts, each with a go/no-go check and its decision rule (item 10)

G0–G5 run before the main training run.

**G0. Exact zero, literally (code level; random and trained weights; fp64).**
- *Check:*
  - (i) with every D_j = 0, perturb c, Θ, E (keeping D = 0), q, o and the full deficit history by ±50 %. Act tilt, draft scores, the searching populations, every other need's gradient and the core input must be **bitwise** unchanged, and the need terms exactly 0.0;
  - (ii) with `continuing.ctx = off`, perturb R and I by ±50 %; **every** output, including the binding prior, gate, snippet key and load, must be bitwise unchanged.
- *Rule:* any difference blocks training until the route is found and either removed or listed in §3.6 (a)–(h) with its own switch.

**G0b. Reafference after satiation.**
- *Check:* across a deficit that ends in satiation, the projection of x on each need-tilt direction falls below 1× reader noise within 10 s.
- *Rule:* if not, her own sensed body is read through an efference copy that subtracts the tilt's predicted display (CH1 Z1).

**G1. Echo mask from day 1.**
- *Check:* synthetic same-channel mirrors at 0.3–1.4 s give χ = 0 on a fresh life's first tick.
- *Rule:* fail means the mask is not innate; fix it before anything else.

**G2. Does an unbound seat predict him?**
- *Check:* on 5 % of Seamless, masked-partner NLL at 10–60 s beats an autoregressive model of his own past by ≥ 0.05 nats per frame.
- *Rule:* fail drops the free run. The inner voice becomes static recall (p_j, K_j, snippets); compartments, release and merge stay.

**G3. Persistence across gaps.**
- *Check:* the seat at the end of interaction n beats the population prior on the first 30 s of n + 1 by ≥ 0.03 nats per frame.
- *Rule:* fail makes seats persona codes plus K_j; T1 is reported negative.

**G4. Merge conservation and undo.**
- *Check:* after 30 forced merges, every seat's predictions are bitwise unchanged, and removing one person's entries by re-derivation reproduces the merge-free M for the others to fp64 rounding.
- *Rule:* any seat change means a seat is reading M. Fix the parametrisation.

**G5. The rivalry alternates.**
- *Check:* the full form (world + 2 × 33 populations), driven by cue statistics from Seamless transcripts (name and topic recurrences), over ≥ 80 % of the box: dwell CV in [0.4, 1.2], φ in [0.05, 0.6], and median seat dwell ≥ 1 min with τ_y at its box top giving ≥ 10 min.
- *Rule:* if it locks, shrink the box to the alternating part. If dwell CV < 0.4 everywhere, raise ξ. If no setting reaches 10-minute dwells, state grief waves as minute-scale only.

**O1. Intake identity.**
- *Check:* false intake binds with strangers ≤ 1 per 10 h; true binds within 2 s after the latch.
- *Rule:* fail means the operator's intake also requires his logged-in session (a fact of the machine), and others feed company only.

**O2. Placement evidence is measurable.**
- *Check:* on A–B–A paths, A's seat context improves L_self during B in ≥ 30 % of seat-takers (paired test, p < 0.01).
- *Rule:* fail sets ι = a_w m_j, with μ₀ halved. That is internalisation by use, a weaker claim.

**O3. The overdue gate.**
- *Check (Seamless):* the hazard machinery beats a constant hazard on held-out inter-interaction gaps by ≥ 0.1 nats per event.
- *Check (live, own.time on):* a 7-day announced absence moves E by < 0.02, and an unannounced 7-day absence of a daily pattern moves it by > 0.1.
- *Rule:* if the announced week releases ≥ 0.02, raise s_o's strictness (s_o = 0.05) and report. If the hazard cannot learn his patterns in 60 departures, o falls back to the innate base hazard (lateness by habit only).

**O4. Merges do not destabilise.**
- *Check:* after a forced maximum merge, BWT on held-out partners ≥ −0.02 nats per frame, and Full-Duplex-Bench within its published floor.
- *Rule:* fail halves B_month. A second failure moves merges into a quarantined "carried" adapter beside W₀ + M.

**O5. The deficit is used (part 3 on x only).**
- *Check:* raising D_j at fixed phase raises searching share and approach acts by ≥ 0.1 log-odds, and removing it returns them.
- *Rule:* fail raises β to its box top. A second failure means needs only colour expression (Report 24 §7's option (a)).

**O6. Searching stays in perception.**
- *Check (live):* every false perceptual bind ends within 3 s and writes nothing to c.
- *Rule:* more than 6 per hour reduces κ_m.

**O7. Liu–Dulac constants for a face-and-voice bond, and engaged presence.**
- *Check (live):* after announced 3-day absences, D_j = 0 within 30–120 min with ordinary warmth, and within 3 h with a calm, engaged partner.
- *Rule:* refit τ_c, κ and ρ_e inside the box. Outside the box, report the bond's timescales as unsupported.

**O8. How much release needs attention.**
- *Check (live, own.time on):* two matched announced-then-overdue weeks, one cue-rich and one cue-free. Estimate η_r0/η_r from the E falls.
- *Rule:* if η_r0/η_r ≤ 1/30, keep the dual-process claim (interior optimum, [dp_parent.py]). If larger, restate it as "too much loss orientation costs carried mass", without an optimum.

**O9. Exactly three snippets with seat bias.**
- *Check:* while a seat is held, snippets from his episodes are ≥ 2× their base rate, and the count is three on 100 % of calls from the first.
- *Rule:* if the bias is absent, add the seat key to the retrieval query with a learned weight.

**O10. Liveness on rebinding.**
- *Check:* live returns and video calls pass within 60 s in ≥ 95 % of rebinding events, and recordings of him (his own clips, played on a screen) pass in 0 of ≥ 50 trials.
- *Rule:* if live passes are slower, lengthen the jitter instrument's amplitude within its innate range. If still slow, accept intake after 60 s of his engaged presence while the latch is pending, and report that a recording could then feed for 60 s.

**Open, stated plainly:**
- every rate in the slow flow;
- whether minute-scale rivalry dwells are grief's waves at all;
- whether engaged presence satiates a human-like bond;
- whether the counterfactual ι measures anything (O2);
- the prolonged-grief edge;
- what own.time should be.

---

## 14. Grafts and relations (not a novelty claim)

**Taken:**
- **H6 §5.1's return hazard,** extended to eight log bins, frozen at departure for lateness, and re-keyed by later words;
- **H6's caregiving direction** (her empathic load from his predicted state), as route (g);
- **CH1 Z1's memoryless-overlay rule,** as gated populations and a D-free core;
- **CH1 Z2's hierarchical rejection sensitivity,** via q_self;
- **CH4 O1's repair (a),** contact intake that does not need warmth above rest;
- **CI1's repairs O1–O5;**
- **from the parent:** CC5 X2/X3, C10, CD1 X1/X2, CE1's mutual co-regulation, the shared answer set and the round-G findings.

**Not taken:**
- **H6's felt-security satiety coordinate.** L6's bond is satiated by contact against expectation, not by confidence of being answered, so the two designs stay distinct.
- **H6's latent flow.** It reopened exact zero in H6 (CH1 O1).
- **Kx2:** not present.

---

## 15. Scratch checks (all in /tmp/claude-0/l6/; reductions, not evidence)

| Script | What it checked | Result |
|---|---|---|
| dp_parent.py | the parent's §2.5 table; η_r0; closed form | reproduced exactly; optimum survives at 1/200, flattens at 1/40; closed form 0.0990 = numeric |
| hazard_trip.py | overdue weight; trips under parent and L6 | 14-day trip: parent E 0.68, L6 1.000; table in R1 |
| osc.py | the parent's softmax oscillator | alternates on 0–2 % of box |
| osc2.py, osc2b.py | rivalry reduction (2 populations) | 16–91 % alternating by noise; CV 0.24–0.67 |
| osc4.py, regions5.py | rivalry with searching and remembering; slow flow at four corners | §5.2 table |
| regions3.py, regions4.py | earlier variants (single seat population; an approximate present-tense share) | superseded by regions5.py; same ordering |
| extreme.py | prolonged edge | R(180) = 0.17 only at λ_R = 4, g₀ = 0.45, η_f = 1/365 |
| reopen5.py | steady unplaced share with re-opening | one root per corner; no hysteresis |
| reunion.py | reunion after mourning | surplus first; no overshoot |
| satiate.py | engaged presence, s_ans = 0, still face, rate identity | table §3.2; 0.30–0.36 ≤ 0.475 |
| g0.py | exact zero on a toy overlay | parent fails both tests; L6 passes bitwise |
| merge.py | merge conservation, rank, undo | parent ranks 8 → 48; L6 change 0.0; undo exact by re-derivation |
