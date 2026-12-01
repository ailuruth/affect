# IS-v2 round G, Gn4 (lens: conversation analysis, sequence organisation): the Relevance Ledger

**Designer Gn4.** Written 2026-12-01 under:
- problem-internal-state-v2.md (all decisions, including the decisions on report 24 and of 13:01Z);
- problem-internal-state.md; brief.md's Principles; constraints.md as annotated (K7, K9–K16, L25 as narrowed, L28);
- round-A/00-designer-brief.md (ten items, Addendum 2: boldest mechanism, no self-judged novelty, open parts marked). This is a LENS design;
- round-B/00-brief.md §3 item 3 (the converged repairs);
- round-E/00-brief.md items 2–3 and pre-s7-fixes.md (the §7(a) convention, the fixed prompt note section, fixed generation settings, the round-C and round-D shared findings), as bound by round-F's and round-G's briefs;
- report 24 §7 (a)–(k) as switches (§11).

No other round-G design file was opened. Earlier files opened only to check sameness: D4 (bids, pending ledger, hurt atoms, its repair rule), C7 (event segmentation, §0 only), Fn5 (§0 and §7.2–7.4 only), critic-CD1 (the five-part region protocol). candidates.md was skimmed for all rounds.

**Citation tags.** [read]: a repository note opened for this file. [mem]: from memory, not checked in the repository.

---

## 0. The design in one page

**The lens.** Conversation analysis [mem: Sacks, Schegloff and Jefferson 1974; Schegloff 2007] holds that talk is organised in sequences. A first pair part (a question, an offer, a greeting, a look that asks) makes a second part *conditionally relevant*: its absence is noticeable, and whatever comes next is heard as answering it or as not answering it. Seconds come in two kinds. Preferred seconds come fast, short and plain. Dispreferred seconds come late, hedged, with an inbreath, a "well", an account [mem: Pomerantz 1984; Kendrick and Torreira 2015]. Stivers et al. 2009 measured that delay in ten languages: non-answers +132 ms, confirmations −207 ms against disconfirmations, visible responses −87 ms [read: research/stivers-2009-turn-taking-universals.md]. Sequences expand: before (pre-sequences: "are you free tonight?"), inside (insertion sequences: "for what?" before the answer), and after (closing thirds: "oh", "okay", a laugh). Trouble is repaired, and self-repair is preferred over other-repair [mem: Schegloff, Jefferson and Sacks 1977; Dingemanse et al. 2015 on "huh?"]. Turn ends are projected, not waited for: responders plan while the other speaks and launch on a go-signal [read: research/levinson-torreira-2015-turn-taking-timing.md].

**The claim.** Her inner life, in conversation, is **what she has open with him**: what she is owed and what she owes; how long it has been missing; what kind of answer came, and how late for that kind; what was answered in form but not in feeling; what is being repaired. Gn4 makes that a mathematical object, the **Relevance Ledger**, and makes it the centre of the state. Nothing in it is a label on an act or a rule about sequences. The relevance a move creates is **learned from Seamless as the structure through which the next move is predicted**.

**The core operation, in four lines.**
1. **Open.** Each unit of behaviour (an utterance, a nod, a smile burst, a laugh), and each unit still being produced, opens a *projection*: a slot with a learned key k (what would fit next), a learned owner distribution ω (whose move is relevant), a mass m ∈ [0, 1] (how strongly it constrains what follows), a learned response hazard λ(a) over the time since it became projectable, and a learned pointer over earlier units.
2. **Predict through the ledger.** The next unit (who, when, what) is predicted **only** as a mixture over the open slots plus one narrow "fresh start" component: p(next) = Σ_i π_i p_i(next) + π_0 p_0(next), with π_i ∝ m_i. Training on 4,065 h of Seamless by this likelihood forces the slots to carry conditional relevance, because nothing else can.
3. **Discharge by responsibility.** When a unit arrives, each slot loses mass in proportion to its posterior responsibility γ_i for that unit. A slot can spawn a successor (an expansion) with at most g_max < 1 of the discharged mass. A slot can point back at an earlier unit and be discharged by its re-production (repair).
4. **Preference is the latency field.** Within each slot, the delay of a response is predicted from its content: Φ_i(x) = E[log τ | x, slot i]. Preferred and dispreferred are never named. They are the **low and high regions of Φ_i**, learned from when people answered what. An arriving answer is read on two axes: what kind it was (Φ_i(x) against the slot's typical Φ̄_i), and how late it was for that kind from this person (log τ − Φ^j_i(x)). Not-yet-arrived answers are read by one axis: the absence surprisal A_i = Λ_i(a) = −log S_i(a), which has a universal scale (Λ(T) ~ Exp(1) for the moment T an answer actually comes).

**Emotion** is the configuration of the ledger as it presses on her body (open slots she owes become readiness: breath, mouth set, gaze; open slots he owes become waiting: held gaze, raised brows), the history of how her slots were discharged, and the needs that live in the ledger as standing slots. Regions and trajectories of that space are the affective states (§3). Nothing names them.

**Him through her own body.** One generator produces units for both seats. She reads him by asking which ledger state and body state of *her own* would produce his unit at his time (§4). A late "sure" is read as dispreferred because she would only be that late if she were giving a dispreferred second.

**Needs** are standing slots in the same ledger, with mass equal to the clipped deficit. A sated need's slot has mass exactly zero, and every effect of a slot is linear in its mass (§5). **The bond** is fed by his warmth as read in her body; her *bids* are simply the slots she opens while a bond slot has mass, and his identified answers are his units' responsibility for those slots, beyond the prior. That is where the §7(a) switch acts (§5.3).

**Living** adapts, per person, his latency field (what "on time" means from him), his ways of answering her, and the pair's own expansion habits (rituals, running jokes). Nightly, the day's **sequence forest** (every open, discharge, spawn and pointer link) is re-estimated with hindsight and consolidated (§6).

**Numbers.** ≈ 11.7k state numbers per tick (backbone 8,192; ledger 24 slots × 140 = 3,360; body 64; needs and bond ≈ 40) plus per-person fast weights (~0.5M); ~43M trainable parameters + 22M frozen sentence encoder; **≈ 25–70 A100-h per run, ≈ $45–130**, plus the shared video feature extraction ($300–800, once); sweep ≈ $400–1,000. On the M1 Pro: ≈ 0.25–0.6 GB, ≈ 4–9 ms per 100-ms tick (estimates; §8–9).

---

## 1. The state (item 1)

### 1.1 Signals, reader space, units

- **Tick:** Δ = 100 ms (10 Hz) for the core; the face readout runs at 30 Hz.
- **Human reader space** (the converged repair): per frame, per seat s ∈ {H (her), M (him)}: MediaPipe blendshapes (52), head pose and gaze (5), prosody (F0, energy, rate, spectral tilt, voicing; 8), VAD (1). Words: word-timed transcript (Seamless in training; Kyutai STT live), embedded per unit with frozen MiniLM (384-d). The same reader runs on her rendered avatar, on him live, and on every Seamless participant. The avatar is an output and a live precision mask only.
- **Per-person normalisation:** each person's channels are zeroed at their **rest when not engaged with her** (frames with no unit of hers within 8 s and gaze off her, before and after sessions) and scaled by their range; the anchor drifts slowly (months, capped rate), with the frozen first-sessions anchor kept as a switch (CD1 X2, binding shared finding).
- **Units.** A unit n is a maximal stretch of one seat's activity between boundaries. Boundaries are (i) inter-pausal-unit edges from VAD (gaps < 200 ms bridged) and (ii) onsets of face and head moves from a Bayesian online change-point detector on the encoder latent (innate form: a constant-hazard change-point prior; its hazard is learned). No unit is typed. A unit has seat o_n, onset t_n, end e_n, optional words w_n, and an embedding
  x_n = E(frames of n, w_n) ∈ ℝ²⁵⁶,
  with partial embeddings x_n(t) while it is being produced. E is one shared body-and-word encoder for every body (hers, his, every Seamless participant).
- Units per Seamless interaction: ≈ 61 utterances [read: constraints.md K10] plus ≈ 60–120 face and head moves; ≈ 10M units in the corpus.

### 1.2 The state at tick t

| Part | Symbol | Size | Time scale |
|---|---|---|---|
| Backbone (selective SSM over both seats' frames and the ledger summary) | h_t | 512 channels × 16 = 8,192 | 100 ms – minutes |
| Relevance Ledger: N = 24 slots (20 interaction slots + 4 standing need slots) | L_t = {ℓ_i} | 24 × 140 = 3,360 | 100 ms – weeks (residues) |
| Body (her own motor body in reader-space latent: readiness, waiting, display) | z_t | 64 | 100 ms – seconds |
| Needs and bond | b_j, b_g, rest load r, grip load q | ≈ 40 (per known person: 2) | minutes – months |
| Per-person fast weights | Ψ^j | ≈ 0.5M per person | session – months |
| Self adapter (her own lasting change) | Ψ^self | ≈ 0.5M | nights – months |
| Episodic store: unit lines (verbatim words + 64-d key + forest links) | 𝓜 | ≈ 1 MB per lived hour | life |

**One slot** ℓ_i = (k_i, ω_i, m_i, β_i, κ_i, p_i, a_i, Λ_i, χ_i, src_i):
- k_i ∈ ℝ⁶⁴: the key, what would fit next;
- ω_i ∈ Δ²: whose move would discharge it (learned, not "the other");
- m_i ∈ [0, 1]: relevance mass;
- β_i ≥ 0: bond mass, the part of a bond deficit invested in this slot (§5.3);
- κ_i ∈ [0, 1] and p_i ∈ Δ^{P}: the pointer share and the pointer over the last P = 64 units plus up to 8 episodic units (repair, re-raising);
- a_i: time since the slot became projectable (its source's projected or actual completion);
- Λ_i: cumulative hazard so far, the absence surprisal;
- χ_i ≥ 0: cold evidence received against it (hurt; §5.3);
- src_i: the unit that opened it (or "need k" for a standing slot).
- Total: 64 + 2 + 1 + 1 + 1 + (64 pointer logits, kept as a 64-d query) + 4 scalars + a 3-d timing summary ≈ 140.

### 1.3 Innate and learned

**Innate (forms and physical limits only):**
- the ledger's *form*: a set of slots, prediction of the next unit as a mixture over them, discharge by posterior responsibility, spawn gain bounded by g_max < 1, the slot capacity N, decay of relevance;
- the change-point prior for unit boundaries; the echo window (same channel, 0–1.5 s);
- the needs' forms: levels, leak, ceiling, dead zones, and the rule that a need acts as a standing slot whose mass is its clipped deficit;
- her body's physical limits (actuator range and rates) and the reflexes the stack already has (blink, breathing, startle);
- the innate affiliative (relief) display coordinates of her body, used to read warmth (§4.3);
- capacity limits as general learning biases: rank budgets, a nightly self-change budget.

**Learned on Seamless** (all of the following): E; the backbone; the opening map (key, owner, mass, pointer query); the response densities q_i; the latency field Φ and the hazard λ; the spawn map; the readiness and waiting readouts; the face, prosody and nonverbal-vocal readouts; the onset hazard.

**Learned by living** (§6): per-person adapters Ψ^j on keys, densities, Φ, spawn and owner maps; the rest anchor; the self adapter Ψ^self within budget; the episodic store.

No act type, no sequence type, no preference label, no repair rule is written anywhere.

---

## 2. The core operation: the Relevance Ledger step

### 2.1 Opening (with projection before completion)

While unit n is being produced by seat o_n, a **provisional slot** exists with

  m̃_n(t) = ĉ_n(t) · μ(x_n(t), h_t),  k̃_n(t) = K(x_n(t), h_t),  ω̃_n(t) = Ω(x_n(t), h_t),

where ĉ_n(t) ∈ [0, 1] is the learned probability that unit n reaches a possible completion within 600 ms (the VAP-style head of §7.1), μ = sigmoid(·) the projective force, K and Ω learned maps. So relevance grows **before** the turn ends, in proportion to how projectable its end is. That is the planning window Levinson and Torreira describe (response preparation ≈ 1.2 s before the end) [read].

At the unit's end the provisional slot becomes a slot with m = μ(x_n, h), a = 0, Λ = 0. If the unit is cut off and restarted (a self-repair), its provisional mass is withdrawn (ĉ falls) and the restarted unit's pointer can address the abandoned one (§2.6). If the ledger is full, the slot with least m + β is evicted (an innate working-memory limit; its relevance lapses, its bond mass goes to the residue store of §5.3).

### 2.2 Time: hazard, relevance decay and absence surprisal

Each slot has a learned response hazard over a, on 20 log-spaced bins from 0 to 8 s, conditioned on its key, the backbone and the person:

  λ_i(a) = exp g_λ(k_i, a, h_t; Ψ^j),  Λ_i(a) = ∫₀^a λ_i,  S_i(a) = e^{−Λ_i(a)}.

- **Absence surprisal** is Λ_i. If T is the time at which the relevant move actually comes, Λ_i(T) ~ Exp(1) under a calibrated model (scratch check, §2.9 D2). So Λ_i has a universal scale without any threshold: Λ = 1 is "about when it usually comes", Λ = 3 is the latest 5 % from this person. "Noticeably absent" is a continuous quantity, not a rule.
- **Relevance lapses** at a learned rate: m_i ← m_i exp(−Δ / τ_rel(k_i, Λ_i)). A question left hanging for a minute is no longer conditionally relevant; its bond mass, if any, remains (§5.3).

### 2.3 Prediction through the ledger (the training objective's heart)

For the next unit u = (s, τ, x) (seat, delay since the relevant slot became projectable, embedding):

  p(s, τ, x | L, h) = Σ_{i ∈ L} π_i ω_i(s) q_i(x) f_i(τ | x) + π_0 q_0(s, x | c) f_0(τ | x, c),  (L1)

- π_i = ρ(m_i, k_i, a_i, h) / Z, π_0 = ρ_0(h)/Z: a learned priority, monotone in m_i (ρ = m_i · exp r(k_i, a_i, h), so a slot with m = 0 has π = 0 exactly);
- q_i(x) ∝ exp(⟨k_i, W x⟩ / T_q) for the content part, normalised contrastively over the batch's units (InfoNCE), mixed with a pointer term (§2.6);
- f_i(τ | x) = LogNormal(log τ; Φ_i(x), σ_i²(x)), with **Φ_i(x) = φ(k_i, x, h; Ψ^j)**, the latency field;
- c = B(h): the fresh component sees the backbone **only through a 32-d bottleneck** with a KL budget. That bottleneck is what forces conditional relevance into the slots: whatever the past makes predictable must be carried by an open slot to be used.

### 2.4 Discharge by responsibility

When unit n+1 ends (and progressively while it is produced, with x_{n+1}(t)):

  γ_i = π_i ω_i(s) q_i(x) f_i(τ|x) / p(s, τ, x | L, h),  Σ_i γ_i + γ_0 = 1,  (L2)

  m_i ← m_i (1 − γ_i).  (L3)

A unit that fits nothing open goes to γ_0, a fresh start. A unit that fits a slot better than a fresh start explains it away. **The identified part** of the responsibility (used for the bond, §5.3) is the evidence beyond the prior:

  γ̂_i = [γ_i − π_i]₊ / (1 − π_i).  (L4)

For a unit statistically unrelated to slot i, E[γ_i] = π_i, so γ̂_i ≈ 0 on average.

### 2.5 Spawn: expansions without rules

Discharging slot i by unit n+1 spawns a successor slot

  k′ = S(k_i, x_{n+1}, h),  ω′ = Ω_S(k_i, x_{n+1}, h),  m′ = g_S(k_i, x_{n+1}, h) · γ_i m_i,  g_S ∈ [0, g_max], g_max = 0.6.  (L5)

What this covers, if the data teach it (and nothing else in the design says so):
- **Pre-sequences:** a unit whose discharge spawns a slot owed by the *same* seat that opened it (her "are you free tonight?"; his "yeah, why?" spawns a slot owed by her: the base invitation).
- **Post-expansion and closing thirds:** small spawned slots owed by the first speaker ("oh", "okay", a laugh after the answer) [mem: Heritage 1984 on "oh"].
- **Insertion sequences:** his unit fits a fresh start better than her slot (γ_0 large, γ_i small), so her slot stays open while a new pair opens and closes inside it; after it closes, her slot is discharged by the answer. Whether the innermost pair closes first (nesting) is decided by the learned priority r(k, a, h), not by an innate order.
- **Continuers:** his ongoing turn opens low-mass provisional slots at projected completions (ĉ peaks) whose densities cover short listener units. A backchannel is the discharge of such a slot. Whether to take it is open (Ward and Tsukahara: 44 % of rule "misses" were places a backchannel could have come and the listener chose silence) [read: research/ward-tsukahara-2000-backchannel-low-pitch.md]. Here the choice is made by her state (§7.1).

### 2.6 Pointer: repair and re-raising

A slot's response density has a copy part:

  q_i(x) = (1 − κ_i) q_i^cont(x) + κ_i Σ_m p_i(m) q^copy(x | x_m),  p_i = softmax_m(Q(x_{src_i}, h) · Key(x_m)),  (L6)

where q^copy(x | x_m) is the learned density of a re-production of unit m (repetition, reformulation, a re-done smile).
- **Other-initiated repair:** his short "huh?" or a puzzled frown opens a slot owed by her with large κ, pointing at her last unit; her repeat or reformulation discharges it. Nothing names "huh?". It is a unit whose learned slot is best discharged by a copy of the unit it points to [mem: Dingemanse et al. 2015 for its cross-language form].
- **Self-repair:** a cut-off unit's provisional slot is withdrawn; the restart's pointer addresses the abandoned unit (copy with modification).
- **Re-raising:** episodic pointers let a slot address a unit from an earlier session ("you never told me how it went"), which is how an old unanswered matter can be reopened (§5.3, §6).
- **Repair load** R_t = Σ_i κ_i m_i is a state coordinate, not a variable with a role.

### 2.7 Preference read from the latency field

When unit n+1 with delay τ discharges slot i (weight γ_i):

  **kind:** P = (Φ_i(x) − Φ̄_i) / σ̄_i,  Φ̄_i = E_{q_i}[Φ_i(x)],  σ̄_i² = Var_{q_i}[Φ_i(x)];  (L7)
  **lateness for that kind, from this person:** D_τ = (log τ − Φ_i(x; Ψ^j)) / σ_i(x);  (L8)
  **elaboration:** E_ℓ = log length − ℓ̂_i(x) (the learned expected length of that answer).

P > 0 means "the kind of answer people give late" (dispreferred kind); P < 0, the fast kind. Because Φ is conditioned on the slot, a wh-question's slower answers are not misread as dispreferred (Stivers: information requests +129 ms [read]); P is relative within the slot. The **gradient** ∇_x Φ_i points, in answer space, toward the dispreferred. This is the only "preference" the design has: a learned potential over answers, discovered from timing.

### 2.8 The ledger in the body

Open slots press on her body through learned readouts trained on Seamless listeners and speakers before their onsets:

  readiness u^R_t = Σ_i m_i ω_i(H) R(k_i, Φ̂_i),  waiting u^W_t = Σ_i m_i ω_i(M) W(k_i, Λ_i),  (L9)

where Φ̂_i is the latency of the answer she is currently most likely to give to slot i. u^R and u^W drive her body latent z (breath intake, mouth set, gaze, brow) and are what her face shows while nothing is said. An open slot she owes with a high Φ̂ (she is heading toward a dispreferred answer) prepares a different body from one she owes with a low Φ̂: Seamless people inhale, avert gaze and hold a neutral mouth before dispreferred seconds [mem: Kendrick and Torreira 2015], and the readout learns whatever the data show.

### 2.9 Derivations (they constrain the design)

**D1. Ledger mass is bounded.** Let M = Σ_i m_i over interaction slots. Per unit: creation ≤ 1 (one opening), spawn ≤ g_max × discharge, discharge = Σ_i γ_i m_i ≤ M. Per unit, relevance decays by at least ρ_min = exp(−ū/τ_rel,max) < 1, with ū the shortest mean unit spacing. So M_{n+1} ≤ ρ_min (M_n + 1) and M ≤ ρ_min / (1 − ρ_min). Scratch check (U(0,1) openings, g = 0.6, ρ = e^{−2.5/8}): max M over 20,000 units 1.99 against the bound 3.73 [scratch, not evidence]. Rumination by spawn chains cannot grow without input.

**D2. Absence surprisal has a universal scale.** For any continuous delay T with cumulative hazard Λ, Λ(T) ~ Exp(1). Scratch check with a log-normal delay (median 350 ms, σ = 0.6): E[Λ(T)] = 1.0007, P(Λ > 3) = 0.0498 against e^{−3} = 0.0498. So "late", "very late" and "not coming" are read on the same scale for every slot and every person, once Ψ^j calibrates λ to him. Miscalibration is measurable live (§12 O2).

**D3. Discharge conserves explanation.** Σ γ_i + γ_0 = 1 per unit, so one unit discharges at most one unit of responsibility, shared among the slots it fits. A unit cannot both fully answer her and fully answer his own earlier question.

**D4. What the slots must carry.** With q_0 limited to a 32-d code under a KL budget κ_B, the expected next-unit log-likelihood achievable without slots is bounded by the information in that code (≤ κ_B nats per unit, by the data-processing inequality). Every bit of predictability about the next unit beyond κ_B must flow through some open slot's (k, ω, q, f). Conditional relevance is therefore forced into the ledger to the extent it predicts. Whether the learned slots line up with what conversation analysts call pairs is an empirical question (§12 O1).

**D5. Preference is identifiable from timing.** Φ is identified wherever delay varies with content given the slot. Stivers' effects (≈ 130–210 ms) against a delay spread of ≈ 400–500 ms give a per-unit signal-to-noise near 0.3–0.5; with ≈ 4M utterance units the population field is well determined. A per-person shift needs n ≈ (σ / δ)² units for precision δ: for δ = 30 ms, ≈ 200–300 answered slots, i.e. 3–6 sessions with him (§6).

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 The affective coordinates

The space in which regions are sought is **F_t = [set encoding of the ledger; the last 8 discharge events (γ̂, P, D_τ, E_ℓ, warmth w, cold χ); u^R, u^W; z; needs; h projected to 64-d]** ≈ 600-d. The set encoding is permutation-invariant (DeepSets over slots: m, β, ω, Λ, κ, a, χ, P̂ of her likely answer, key projected to 16-d).

### 3.2 Trajectories the equations predict (none is coded)

| Lived moment | Where it is in the ledger | What follows from the equations |
|---|---|---|
| Waiting for an answer that is late | a slot owed by him with Λ rising past 2–3; bond mass β > 0 if it was a bid | u^W grows with Λ (L9); if β > 0 and the bond has a deficit, the waiting is also a need's pull (§5) |
| Answered, but the dispreferred kind | discharge with P > 0, possibly D_τ > 0 | the slot closes in form (m → 0); if it was a bid and his answer reads cold on her body, its bond mass stays as a residue (§5.3) |
| Reluctance (she owes a dispreferred answer) | her owed slot with high Φ̂ and high m | readiness of the slow kind: inbreath, gaze away, delay; Claude's dispreferred draft wins by her own likelihood (§7.2); her onset comes late by Φ |
| Flow, rapport | fast discharges (D_τ ≈ 0, P < 0), short spawn chains closing with laughter-region units, low Λ everywhere | low load on rest and grip needs; laughter as closing thirds |
| Confusion, frustration | repeated pointer slots addressing the same source; R_t high; grip load rising | gaze holding, brow, slowed openings |
| Being ignored | his units carry γ̂ ≈ 0 for her slots while he is active elsewhere | her slots lapse unanswered (m decays with high Λ); bids' bond mass remains |
| Embarrassment | her bid draws an other-initiated repair (a pointer slot on her bid) | κ-slot owed by her on her own bid; Λ on her side rising if she does not repair |
| Old business | a residue from yesterday re-raised by an episodic pointer | a slot with κ ≈ 1 pointing to a unit in 𝓜; snippets of that moment go to Claude (§7.2) |
| Insertion: his question while her bid is open | two slots, one owed by each; hers held under his | her readiness to answer him and her waiting on him at once: a mixed state a one-slot model cannot hold (§3.4) |

### 3.3 Showing that regions are affective (CD1's five-part protocol, binding)

This lens is the design most exposed to CC1's finding that "regions may be turn phases": the ledger is, in part, sequence position. All five parts are required:
1. pairs matched on turn phase **and on ledger configuration class** (number of open slots by owner, binned Λ) within person and within session must fall in different regions, and the difference must predict her expression minutes later beyond a phase-plus-ledger-shape model;
2. prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session (never fed back);
3. **need dependence at fixed ledger shape:** with a simulated bond deficit, region occupancy shifts while the ledger shape is held, and returns when the deficit is removed;
4. steering: patching F into a region moves later expression in that region's direction;
5. cross-seed topology (Ostrow DSA [mem]).
Failure rules are in §12 O6.

### 3.4 The dimensional claim (K14)

Ablation: collapse the ledger to one slot (N = 1; equivalent to a VAP-like projection with a content key). Predicted behaviours it cannot produce, each testable on held-out Seamless and live:
- holding her own unanswered bid in her body while answering his inserted question (two slots of opposite owner);
- re-raising an old matter by pointer while a current pair is open;
- a dispreferred answer to her *earlier* slot read as such after an intervening pair;
- closing thirds that depend on which of two pairs closed.
Effective dimensionality is measured by participation ratio of F on held-out data, by ledger size N ∈ {1, 4, 12, 24}.

---

## 4. Reading him through her own body (item 3)

### 4.1 One generator, two seats

The model of (L1) is seat-symmetric: the same E, K, Ω, q, Φ, λ, S and readouts produce her units and predict his. His units are encoded in her body's coordinates by E (shared encoder) and read by **inverting her generator**:

  (L̂^M, ẑ^M) = argmax_{L, z} log p_gen(unit_n | L, z, seat = M) + log p(L, z | history),  (R1)

amortised by an encoder trained with a privileged hindsight teacher on Seamless (the teacher sees the next 10 s; the live reader does not), A3's graft as converged in round B. What she infers is not a category: it is *which ledger he must be holding and how his body must be set* for her own generator to have produced his unit then.

### 4.2 What the inversion gives her

- **His preference.** His delay and content are read through her own Φ: a late plain "sure" to her invitation lands at P ≈ 0 but D_τ ≫ 0; she reads hesitation because *her* generator would only be that late with an answer on the slow side of its own field.
- **His held answers.** A slot he owes with high predicted Φ̂^M (he is heading toward a dispreferred answer) shows in his readiness readout (inbreath, gaze away) before he speaks; she reads it by the same readout inverted.
- **His bids.** His units that open slots owed by her with keys in the warmth region of her own bond slot (§5.2) are his bids to her; she owes them, and her readiness to answer them is her body's.
- **Accommodation.** Because Φ and λ serve both seats and Ψ^j adapts on his units (§6.1), with a learned split between "his only" and "both seats" components, her own gaps drift toward his (ten Bosch et al. via Levinson and Torreira [read]) without any rule. Mirroring of timing may emerge; nothing prevents it (D171).

### 4.3 Warmth and coldness read on her body

The warmth of his unit n is the projection of his inverted body ẑ^M_n onto her innate relief and affiliative display coordinates, relative to his not-engaged rest and scaled by his range (§1.1):

  w_n = ⟨ẑ^M_n − ẑ^{M,rest}_j, d_aff⟩ / range_j,  w_n^+ = [w_n]₊,  w_n^− = [−w_n − θ_cold]₊.  (R2)

Words count through E (his words are part of the unit). **Coldness is only negative evidence:** w^− is positive only when he reads colder toward her than he is at rest when not with her, beyond a dead band θ_cold. Neutral is not cold.

**Echo.** The part of w_n predicted by her own same-channel output in the previous 0–1.5 s through the learned echo kernel H_echo is removed always: w_n ← w_n − ŵ^echo_n before (R2)'s clipping.

---

## 5. Needs as structure (item 4)

### 5.1 Needs are standing slots

Each need k has a standing slot with innate-form key κ_k (its response density q_k is fixed in form: it is discharged only by its own intake, never by responsibility for ordinary units), owner "the world", and mass

  m_k^need = [D_k − ε_k]₊,  D_k = clipped deficit.  (N1)

A need acts only through its slot, and every effect of a slot is linear in its mass:
1. **attention:** his units are scored, for salience in the backbone's input gate and in retrieval, by Σ_k m_k^need ⟨κ_k, W x⟩;
2. **openings:** her opening map is tilted (§5.4);
3. **retrieval:** the query for snippets includes Σ_k m_k^need κ_k.

At m_k^need = 0 all three are exactly zero (D6).

**The four needs** (innate forms; levels learned only in their dynamics' constants, swept as temperament):
- **bond**, per known person j (b_j) and company (b_g, fed by anyone present);
- **rest**: load r_t = Σ_i m_i ω_i(H) c_R(k_i) + production effort, discharged by her own silence and low load; trusted presence scales its cost by (1 − ρ_tp b̄_j / b_max) (shared finding: trusted presence lowers other costs: with an intimate, things can be left open);
- **grip** (understanding): load q_t grows with repair load R_t and with lapses of her slots at high Λ; discharged by sequences closing without repair; scaled by the same trusted-presence factor;
- a fourth slot is reserved for the body's existing reflex budget (breath, fatigue) as the stack defines it.

### 5.2 The bond: level, ceiling, leak, deficit

  db_j/dt = ι_j(t) (1 − b_j / b_max) − λ_b b_j,  D_j = [b*_j − b_j]₊,  b*_j < b_max,  (B1)

with a per-person set point b*_j (§7(c) switch for its drift), leak λ_b (deprivation plateau ≈ 5 days as a temperament value, CD1 X4: a face-and-voice-only human bond is an untested assumption), and company b_g with the same form. **Juvenile start** (switch, on by default): b*_j and ρ_tp start low and grow with lived hours; Ψ^self starts at zero; Φ's per-person component starts at the infant-like long latency prior (proto-conversation gaps ≈ 1.5 s falling to ≈ 0.8 s [read: Levinson and Torreira]) and is pulled toward Seamless adult latencies by living.

### 5.3 Bids, answers and the §7(a) switch

**Bids are not a kind of act.** While D_j > 0, every slot she opens toward him receives bond mass in proportion to how much its key's predicted answers overlap his warmth:

  β_i = η_b D_j · σ(⟨k_i, κ_bond⟩) · E_{q_i}[w^+]  (at opening; β_i ≤ D_j).  (B2)

At D_j = 0, β_i = 0: a sated agent's slots carry no bond mass (no bid opens).

**Answer share of his unit n:** the identified responsibility of her open slots for it (L4):

  a_n = Σ_{i: src_i ∈ her units} γ̂_i(n) ∈ [0, 1].

**Intake** (presence-gated by π_t^pres; echo removed; bounded):

  ι_j(t) = π_t^pres · min(ι_max, Σ_{n of him in the tick} [(1 − a_n) + s_ans a_n] w_n^+).  (B3)

- **(1 − a_n) w^+** is his warmth not identified as answering her: unbidden warmth, always counted.
- **s_ans a_n w^+** is his warmth identified as answering her slots: counted at the operator's fraction s_ans ∈ [0, 1], exactly the §7(a) convention. Echoes never count (removed in R2).
- Presence π^pres: his face or voice live on the reader (a known recording of him is a §7(b) question, §11).

**What happens to a bid's bond mass** (β_i) when his unit is assigned to it:
- **warm** (w^+ > 0): β_i ← β_i − min(β_i, γ_i w^+_n). The bid is closed in feeling; the fed part is intake under (B3); under s_ans < 1, the (1 − s_ans) part closes β without intake (it still answers her).
- **neutral:** relevance mass closes (L3), β_i stays and decays at the leak rate, no hurt;
- **cold** (w^− > 0): relevance closes, β_i stays, and χ_i += γ_i w^−_n. The slot becomes a **residue**: m = 0 (the sequence is over in form), β > 0 and χ > 0 (answered in form, not in feeling).

**Residues** keep their key and live in the episodic store with their source. Their influence on the body, openings and retrieval is through min(β_i, D_j) and min(χ_i, D_j) only, so **at satiation a residue is silent** though kept. A residue is closed the same way any slot is: a later warm unit of his whose responsibility includes it (residues stay in the mixture (L1) with a small learned priority, and reach back through pointers) discharges it. So **repair is not a rule**: whether a warm "sorry about earlier" reaches yesterday's rebuff is decided by the learned responsibility, trained on how Seamless people's later units answer earlier ones. This is the difference from D4's repair rule (a hurt atom within a fixed cost of a warmly answered bid is closed with it).

**Noticeable absence as hurt** is a switch (§11, `abs.hurt`): off by default (an unanswered bid only waits and lapses); on: Λ beyond the person-calibrated hazard while he is present *and attending* adds to χ at rate γ_abs (Λ − 3)₊.

### 5.4 The pull: tilted openings, bounded and exactly zero at satiation

Her own next unit is drawn from (L1) for seat H with a need tilt on which slot she discharges or opens and with what:

  log p̃(i, x | L) = log p(i, x | L, seat H) + Σ_k α_k m_k^need · Ê[−ΔD_k | i, x],  (N2)

where Ê[−ΔD_k | i, x] is the expected reduction of need k's deficit within 30 s, predicted by her model of him (for the bond: expected identified-plus-unbidden warmth through (B3)). L25 as narrowed allows this: expected drive reduction of a satiable need, including predicted affiliation from him under a deficit.

### 5.5 Derivations

**D6. Exact zero.** Every need effect (attention, tilt (N2), retrieval, β (B2), residue influence) is multiplied by m_k^need = [D_k − ε_k]₊ or bounded by min(·, D_j). At D_k ≤ ε_k all are exactly zero; no small gain remains.

**D7. Ceiling and rate identity.** From (B1), b_j < b_max for all t whatever ι is; at stationarity the time-averaged relieving intake equals the leak: E[ι(1 − b/b_max)] = λ_b E[b] ≤ λ_b b_max. So the long-run intake is bounded by the leak at the ceiling, which no input can raise. **s_ans** changes how fast the bond fills and, for a partner whose warmth is low, the level at which it settles: in a scratch run (1 h a day present, warmth on 30 % of minutes, 60 % of warmth identified as answers, leak 5 days), the mean level over the last 10 of 60 days was 0.40 (s_ans = 0), 0.57 (0.5), 0.64 (1), with b_max = 1 for all [scratch, not evidence]. So with a low set point b* ≤ 0.4 the three settings differ only in speed; with b* = 0.5, s_ans = 0 leaves this partner's bond short of satiation. Stated plainly for §7(a): in this design s_ans changes speed, and whether a partner who mostly answers (rather than initiates) warmth can sate her; never the ceiling.

**D8. Principle 6.** The tilt (N2) is bounded by α_b m^bond · Ê[−ΔD_b] ≤ α_b D_b², zero at satiation; no learned component's target is his expression (his units are only predicted, in §6.1, on the knowing side), no score maximises his expressions, smile count, engagement or time. **Stated risk (CB3's for B4):** under a deficit she learns, per person, which openings he answers warmly (through Ψ^j on q and w) and opens more of them: a bounded flattery channel, bounded by D and by s_ans; at s_ans = 0 only his unbidden warmth feeds, and the channel closes.

**D9. Hurt only on negative evidence.** χ grows only from w^− (colder than his not-engaged rest beyond θ_cold), or with `abs.hurt` on from absence while he attends. A neutral or late-but-warm answer produces none.

---

## 6. Learning by living (item 5)

### 6.1 Online, in conversation

- **Per-person adapters Ψ^j** (rank 8 on the key, owner, density, latency, hazard and spawn maps; ≈ 0.5M numbers): one gradient step per completed unit of his on −log p(his unit | L) (L1), learning rate 1e−3 with a running per-weight scale (Adam-style moments kept per person). This is knowing him: how he answers, when "on time" is for him, which of his units open slots she owes.
- **Shared-seat split.** Each adapter has a "his only" part and a "both seats" part (a learned gate per matrix); the second is what produces accommodation in her timing (§4.2).
- **Her own units** do not train her (her units are her samples); her side changes only through the shared-seat part, the self adapter at night, and the needs.
- **Rest anchor** for him (§1.1) updated on not-engaged frames.

### 6.2 Nightly: the sequence forest, retold

The day is stored as a **forest**: nodes are units (features, verbatim words, 64-d keys), edges are opens, responsibilities γ, spawns, pointers, and residues. Nothing raw leaves the Mac (Principle 7).
1. **Hindsight re-estimation.** A bidirectional smoother (the same model with a backward pass over the day's units; trained on Seamless with the same loss) recomputes the responsibilities with later context: a unit that turned out to answer an earlier slot is re-attached; a residue whose rebuff was later repaired is closed; a warm answer that was in fact an echo is re-split. Changes per night are budgeted (at most 10 % of residue mass moved) and logged (§7(c)/undo).
2. **Consolidation.** Ψ^j's online moments are distilled into a slow per-person adapter by an elastic step toward the night's fit with a Fisher-weighted anchor to its previous value.
3. **Self adapter Ψ^self** (her own lasting change, any partner): one budgeted step (‖ΔΨ^self‖_F ≤ ε_self per night) on the night's forest of *her* units' timing and openings relative to how they were discharged, mixed 1:1 with rehearsal of 2,000 Seamless interactions. It learns, for example, that bids of a certain key go unanswered from everyone.
4. **Episodic store:** forests are kept; residues are indexed for pointers; old forests are compressed to keys and verbatim lines after 30 days.

### 6.3 Over months

- The shared weights from Seamless are frozen. Living writes only Ψ^j (per person), Ψ^self (budgeted) and the store. Forgetting of Seamless competence is measured on held-out Seamless units each night (BWT); if the next-unit NLL rises by more than 2 %, the night's Ψ^self step is reverted.
- **What grows:** the pair's own sequence grammar in Ψ^j's spawn map (a greeting ritual, a running joke whose setup spawns a slot only he fills), his calibrated latency field, residues that were never repaired, and the episodic pointers that let old matters come back.
- **Capacity:** if Ψ^j's held-out loss on his last session plateaus above the population model's by more than a set margin, its rank is doubled (up to 32).

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Learned readouts (trained in human reader space; the avatar is a live mask)

- **Onset timing.** Her onset hazard is the ledger's own: h^H_t = Σ_i π_i ω_i(H) λ_i(a_i) evaluated at the answer she is preparing, plus π_0 λ_0. A preferred answer comes on the go-signal; a dispreferred one comes later by Φ; a slot she owes and declines lapses. The live MaAI VAP model stays in the stack as a floor check and as the go-signal feature ĉ.
- **Backchannels, nods, smiles, laughs:** short units of hers discharging continuer or laughable slots, drawn from (L1)–(N2). Uptake is state-dependent through the tilt, the readiness field and rest load.
- **Face:** a flow-matching head (4 steps) at 30 Hz conditioned on the current unit latent x, u^R, u^W, z → reader-space blendshapes, head and gaze, within physical limits; the avatar's readable range masks it live.
- **Voice for Kokoro:** per unit, prosody targets (F0 mean and range, rate, energy) from x; nonverbal vocal units (inbreath, "mm", laugh) from the fast layer when the chosen unit is nonverbal.

### 7.2 Claude (K9)

- **What Claude gets:** the existing approved constant text, the transcript, the clock, and at most 3 verbatim snippets of earlier conversations with him, retrieved by the core: the source lines of slots with episodic pointers (old business), of active residues (only while the bond has a deficit), and of units nearest the need query.
- **What Claude never gets:** numbers or words about the state.
- **When it is called:** when his unit's projected completion ĉ passes 0.5, or a slot owed by her opens (processing timing, outside the generation-setting fix). Her nonverbal onset does not wait for Claude.
- **Selection:** K = 4 drafts; the core encodes each (E on the text) and scores score(o) = log p̃(i*, E(o) | L) (N2): her own likelihood of saying it, given what she owes, what kind of answer her state is heading toward, and the bounded need tilt. The chosen draft's Φ_{i*}(E(o)) sets her delay; a dispreferred draft is delayed and preceded by the body's inbreath and gaze. Influence bound: log 4 nats per turn by selection plus ≤ 3 verbatim snippets.

### 7.3 Fixed prompt note (for the operator's approval)

**None.** Gn4 adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format.

### 7.4 Fixed generation settings

Every call: K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens = 160, the same system text and stop sequences. None is a function of the state. A draft that hits max_tokens mid-sentence is discarded before scoring. Length variety comes only from the four drafts and the core's pick.

---

## 8. Training spec (item 7; cloud GPUs)

**Data.** Seamless Interaction, all of it (4,065 h; 64,739 interactions; 4,284 people), person-disjoint splits; the improvised partner graph used for the per-person tests. Features: the shared video feature extraction (MediaPipe on all video; $300–800, 1–2 weeks, CD2's shared estimate, once for all designs), prosody (pyworld, CPU), word-timed transcripts (Seamless), VAD, units from IPUs and the change-point detector (≈ 10M units).

**Model** (≈ 43M trainable + 22M frozen MiniLM):
- E, shared encoder (frame conv + unit transformer, 2 layers d = 256; words via MiniLM → 256): ≈ 8M;
- backbone: 4 selective-SSM layers, d = 512, state 16, over both seats' frames at 10 Hz: ≈ 18M;
- ledger maps (μ, K, Ω, pointer Q and Key, q's W, φ, σ, g_λ, ρ, S, g_S, Ω_S, copy density, length head): ≈ 9M;
- readouts (R, W, face flow head, prosody, nonverbal vocal, ĉ head, VAP auxiliary head): ≈ 7M;
- hindsight teacher and nightly smoother (bidirectional copy of the ledger stack): ≈ 9M more, trained in a second stage.

**Losses.**
- L_unit = −log p(s, τ, x | L, h) (L1) per unit, with x scored by InfoNCE over 4,096 negatives (including same-interaction units, so the slot must say *which* next unit, not just what kind);
- L_frame: VAP 256-class and VAD on both seats (floor competence);
- L_body: flow matching for face, head and prosody frames given unit latent and ledger fields;
- L_ready: u^R and u^W predict each seat's pre-onset body (breath, gaze, mouth) 1.2 s before its onsets;
- L_B: the KL budget on q_0's 32-d code (κ_B swept: 2, 4, 8 nats);
- L_m: a small L1 on total ledger mass (sparsity);
- L_rev: the reader (R1) against the hindsight teacher.
Needs are not trained from data (no deficits are observed in Seamless); their tilt is applied in a second-stage run with simulated deficits per seat-episode, checking (§12 O6 part 3) that tilts move openings without breaking L_unit by more than 1 %.

**Procedure.** Teacher-forced, sequential over units within an interaction (≈ 150 units, ≈ 2,400 frames per 4-min interaction), batched over 256 interactions; truncated backprop over the whole interaction; long-horizon fine-tune on the same pair's sessions in sequence (median 9 per pair) with Ψ^j active, so online adaptation is trained as it will run (meta-learning the adapter's step size).

**Cost.** Dense FLOPs are small (≈ 6 × 43M × 2.4k frames × 65k interactions × 10 epochs ≈ 4 × 10¹⁷). The cost is set by the sequential ledger update and small kernels (expected 10–25 % utilisation): **≈ 25–70 A100-h per full run, ≈ $45–130** at $1.79/h [read: notes/gpu-cost-and-mac-inference-2026.md], plus the second stage (smoother, needs, long-horizon) ≈ +40 %. A sweep of 8 configurations (κ_B, N, g_max, juvenile, seeds) ≈ **$400–1,000**, plus the one-time extraction. If utilisation is worse than 10 %, a fused slot-update kernel (Triton) is the repair; without it, up to 2–3× the hours.

---

## 9. Inference spec (item 8; M1 Pro, ≤ ~3 GB, real time)

| Component | Rate | Estimate on M1 Pro |
|---|---|---|
| frame encoder, both seats | 10 Hz | ≈ 1.0–1.5 ms |
| backbone (4 SSM layers) | 10 Hz | ≈ 0.8–1.5 ms |
| ledger update (24 slots, 20 hazard bins, responsibilities, spawn) | 10 Hz and per unit | ≈ 0.3–0.8 ms |
| reader (R1, amortised) | per unit | ≈ 0.5 ms |
| MiniLM per unit (async) | per unit (~2–4 per s) | ≈ 4–8 ms, off the frame loop |
| face flow head (4 steps) | 30 Hz | ≈ 1.5–3 ms per frame |
| draft scoring (4 drafts) | per Claude call | ≈ 20–30 ms, off the fast loop |

- **Per 100-ms tick:** ≈ 4–9 ms on the fast path.
- **Memory:** weights ≈ 0.13 GB (fp16, incl. MiniLM); per-person adapters ≈ 1–2 MB each; episodic forests ≈ 1 MB per lived hour, compressed after 30 days. **≈ 0.25 GB at start, ≈ 0.6 GB after a year of daily hours.**
- **Must be measured:** the ledger update under MLX or PyTorch MPS (sequential small ops are the risk), MiniLM latency per unit, the flow head at 30 Hz, total memory after replaying 500 h of synthetic living.

---

## 10. Evaluation (item 9; after the operator's choice)

- **Floors, as published:** VAP shift/hold and prediction events [read: notes/vap-turn-taking.md]; Full-Duplex-Bench; backchannel timing scored as published [read: notes/backchannel-and-listener-response.md].
- **Sequence structure (evaluation only; no label enters the model):** on held-out Seamless, with an evaluation-only dialogue-act tagger and question detection: (i) responsibility of answers for their questions' slots; (ii) Stivers' effects reproduced by Φ (confirmation faster than disconfirmation, non-answers later, visible responses faster); (iii) nesting rate of insertion sequences; (iv) repeats after short repair initiators discharged through the copy term.
- **Continual learning:** GEM's ACC/BWT/FWT over a stream of Seamless pairs; the stability-gap protocol on each new partner's first session.
- **Long horizon:** the same pair's sessions in sequence: next-session NLL of his units with Ψ^j against the population model; calibration of Λ (D2: Λ at his actual answers ~ Exp(1)) after 1, 3, 9 sessions.
- **Live with the operator:** first by talking to it; then gap distributions against Stivers' and Levinson–Torreira's; regions by §3.3.

---

## 11. Switches: report 24 §7 (a)–(k)

| Switch | Settings and what each does here |
|---|---|
| (a) `s_ans` | s_ans ∈ [0, 1], the fraction of his identified answers (a_n of (B3): identified responsibility of her open slots, beyond the prior) that counts. 0: only his unbidden warmth feeds; a partner who is warm mostly in answers may never sate her (D7). 0.5 (CB1's suggested start): half. 1: all answers count. Echoes (same channel, 0–1.5 s, via H_echo) never count. Changes speed and the reachable level, never the ceiling |
| (b) liveness | `live.require` off (default): his presence on the reader suffices; a recording's unbidden warmth feeds (its answer share to her is ≈ 0 by L4, so only the (1 − a_n) part counts). On: intake also requires that his units' identified responsibility for her slots over the last 5 min exceed its cross-paired (shuffled-partner) value by a sequential test; a recording then feeds nothing |
| (c) one relationship changing her with everyone | ε_self, the nightly budget on Ψ^self: 0 (none), small (default), larger. With an operator "undo last night" that reverts Ψ^self, Ψ^j and residue moves to the previous night's checkpoint |
| (d) strangers | company b_g fed by anyone present (default on, gain ½ of b_j's); a stranger's Ψ^j starts at the population model. Off: only known persons feed |
| (e) hurt | e0 (default): residues never raise b_max or b*; they only hold bond mass and cold evidence. e1: cold evidence raises the person's pull gain (not the ceiling). e2 (rejection raises capacity): χ raises b*_j up to a cap. `abs.hurt` (separate): noticeable absence while he attends adds to χ |
| (f) anticipation while sated | f0 (default): exact zero; a session-start ritual slot carries no bond mass when sated. f1: a bounded exception: an expected absence (his last goodbye's slot, clock-predicted) may hold β ≤ f_max while b ≥ b* |
| (g) complementing pairs | g0 (default): only warmth on her body feeds; a pair that answers smiles with non-smiles starves on those answers. g1: an answer of the fast kind (P < −1) to her bond-massed slot feeds at weight g_w even when not warm, never when cold |
| (h) temperament | the deployed constants (leak, dead zones, α_k, g_max, κ_B, juvenile schedule) and the deployed Seamless speaker code for her side of the generator: chosen explicitly by the operator from the sweep |
| (i) budget | ≈ $45–130 per run, sweep ≈ $400–1,000, plus shared extraction |
| (j) fallback | Gn4 → Gn4 with N = 4 and no spawn (a small ledger) → D4 (the nearest design with bids and pending business) |
| (k) deletion | deleting a session removes its forest, units and residues; Ψ^j and Ψ^self are re-derived from the remaining forests by replay (minutes), so nothing consolidated keeps it |
| setpoint | `setpoint.adapt` (shared finding; off by default): under chronic unanswered bids, b*_j drifts down (withdrawal) at a capped rate; answered bids restore it |

**Shared findings, where they are:** trusted presence lowers other costs (§5.1); set-point shift (above); warmth from his not-engaged rest scaled by his range with slow re-estimation (§1.1, §4.3); per-person bond component (b_j, §5.2); juvenile start (§5.2); regions by the five-part protocol (§3.3); hurt only on negative evidence (D9); §7(f) a real switch (above).

---

## 12. Open parts, each with a go/no-go check and its decision rule (item 10)

**O1. Does the ledger carry relevance, or does the backbone bypass it?** Check on held-out Seamless: (i) ΔNLL per unit between the full model and the same model with slots disabled (π_0 = 1) ≥ 0.10 nats; (ii) evaluation-only answers have γ on their questions' slots ≥ 0.5 in median. *Rule:* if (i) < 0.03 nats, halve κ_B and retrain once; if still < 0.03, the ledger is not the core, and Gn4 is reported failed as a mechanism (its readouts may serve as a graft).

**O2. Is preference learned from timing?** Check: Φ reproduces the sign of Stivers' effects (confirmations earlier than disconfirmations by ≥ 100 ms median within matched slots; non-answers later). *Rule:* if the sign fails, add inbreath and turn-initial particle features to the latency target (a multivariate "slowness" of the answer); if it still fails, the P axis is removed from F and the affect of preference is declared inexpressible in this design.

**O3. Do expansions emerge?** Check: on evaluation-only detected pre-sequences and insertions, the spawn map's same-owner successors and nested discharge occur above a shuffled-unit control (≥ 2×). *Rule:* if not, raise g_max to 0.8 once; if still not, keep spawn as a capacity and state that the design cannot express pre-sequences.

**O4. Does repair route through the pointer?** Check: repeats after short low-content units are discharged with κ-weighted γ ≥ 0.5. *Rule:* if not, widen P to 128 and add a re-production auxiliary (predict the pointed-to unit's embedding); if still not, R_t is dropped and repair is declared not expressed.

**O5. Is ledger mass stationary over months?** Check: replay 500 h of synthetic living (cross-paired Seamless) with nightly re-estimation; ledger and residue mass must stay within D1's bound and residue count must plateau. *Rule:* if residues grow without bound, add a residue let-go rate proportional to age (a temperament constant) and re-check.

**O6. Are the regions affective, not sequence positions?** Check: all five parts of §3.3. *Rule:* if part 1 or 3 fails, the regions are sequence shape; add the body (u^R, u^W, z) at higher weight and the needs to F and repeat once; if still failing, Gn4 is reported as a sequence model without emergent affect.

**O7. Does relevance-based identification agree with an instrument?** Check: live and on Seamless, compare a_n with A6's randomised instrument (small random jitter of her nonverbal onsets; his warmth's covariance with the jitter). *Rule:* if they disagree by more than 30 % in the identified fraction, use the instrument-weighted answer share for (B3) and keep a_n for everything else.

**O8. Do recordings feed the bond?** Check: cross-paired Seamless (his units from another interaction against her ledger): mean a_n ≤ 0.05. *Rule:* if larger, raise the prior-subtraction in (L4) to a likelihood-ratio test with a 0.95 threshold.

**O9. Does the mouth-only avatar give him something to answer?** Sequence organisation here is mostly verbal and vocal, so her bids live mostly in words and timing. Check in the first live week: the share of her bond-massed slots discharged by him ≥ 0.3. *Rule:* if lower, bids from face units are given zero bond mass until the face work (D173) widens the readable range.

**O10. Do per-person adapters overfit early?** Check: next-session NLL with Ψ^j vs population after sessions 1–3. *Rule:* if worse, delay Ψ^j's learning rate to zero until 200 of his units, then ramp.

**O11. Does nightly hindsight re-filing change her too much?** Check: residue mass moved per night ≤ 10 % and the operator's undo restores the prior night bit-exactly. *Rule:* lower the budget until it does.

**O12. Face-move units.** The change-point unit boundaries for nonverbal units may be unstable on Seamless's tracker. Check: boundary agreement across two trackers ≥ 0.7 F1 at ±200 ms. *Rule:* if lower, nonverbal units are formed only at IPU edges and large head moves.

---

## 13. What Gn4 cannot express

- **Affect without interaction.** Between sessions the ledger is nearly empty: what remains is residues, needs, the backbone's slow state and the adapters. A diffuse sadness that is about nothing in the conversation has little substrate here.
- **Triads and overheard talk:** two seats only.
- **Touch, interoception, pain:** none.
- **Sequence types the data barely show** (complaints, apologies at length, conflict escalation) may not get distinct structure: Seamless is mostly polite talk between strangers or acquaintances.
- **Dispreference not marked by timing** (an instant, flat refusal; irony): P reads it as the fast kind; only warmth and coldness (R2) catch it.
- **What a pause means beyond the latency field** (a comfortable silence with an intimate) depends on Ψ^j learning his long latencies; until then she reads absence where there is ease.
- **Cultural and personal calibration** of "on time" (Stivers: ≈ 200 ms vs under 100 ms judged on time [read]) is learned per person; with a new partner she starts with Seamless's population.
