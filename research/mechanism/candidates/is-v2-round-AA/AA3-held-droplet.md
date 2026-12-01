# AA3: The Held Droplet, deeper. Moments, evenings and months as one condensate, behind Z2's repaired gate

Round AA, deeper (00-brief.md). Parent: W2, the Held Droplet (candidates/is-v2-round-W/W2-held-droplet.md; picked by CW1). Critiques answered: critic-CW1.md and critic-CW2.md (W2 sections), Report 45; on the gate, critic-CZ1.md and critic-CZ2.md (Z2 sections), Report 48. Binding: the round-AA brief and its chain through round Z, section 4 of Reports 35–48, the summary at the top of report.md, brief.md Principles (6 above all).

Checks marked **[aa3, file]** are numpy scripts in /tmp/claude-0/aa3/ (gate.py, open.py, null.py, live.py, groove.py, guard.py, twin.py, evening.py). They are event- or tick-level toys with stated constants and say nothing about people. Nothing has been built. Anything not marked [aa3] is design. Where a part of W2 is unchanged, this file says "as W2 §n" and does not repeat it.

---

## A. What changed against W2

| Part | W2 | AA3 |
|---|---|---|
| Sore spots | deposited by every ending by him; cancel grooves (CW1: sore −0.10 vs loved −0.09/−0.13) | deposited only by **hurtful** endings, weighted by the bin's **excess over a matched null**; acting on χ and on her bid content only behind `hurt.avoid` (no default). Loved −0.90, sore −0.41 [aa3] |
| World interruptions | read as "released by him" | **common-driver mask** before the ending classifier; a masked ending is a ninth kind, **world**, that never hurts |
| Endings | seven kinds, not a partition | fixed evaluation order plus **ambiguous**, a partition; ambiguous and world never hurt |
| How long a moment lasts | 6–10 s past both acts | a second tier: **the evening droplet**, the same operation one clock slower. It holds through 5-min lulls and outlasts the last moment by ≈ 15 min [aa3] |
| Grooves over months | deposited per moment | deposited per **evening**, by its moment-weighted content |
| Listening | his quiet holding counted as reaching unmet | his **listening acts** enter P at a learned scale; χ_HP by act type |
| Contact gate | W2's leaky evidence plus the decoy percentile | **Z2** with CZ1/CZ2's repairs: signed onsets, ramp starting at the false-open budget, Kelly liveness on bids, plus one new repair: **one pooled stake across event kinds** (§3.2) |
| Harm | none in the gate | an **Ω plug** for AA4's not-harm test; Ω multiplies intake, held-load intake and depth growth |
| Giving up | guard on approach behind a switch called `detach` | the guard always acts on need-free approach (binding finding, Report 43 §4 item 7); **`detach`** has Report 41's single meaning (a months clock on the depth used for the level), no default |
| Full withdrawal | probe untested at v^G → 1 | a met probe opens a bout and **halves the guard's age**; return 22–93 days after he resumes, against 345–358 days with no probe [aa3] |
| Twin tests | specified, not run | run: suppression arm bitwise on 4 seeds; reactive arm a size, 2.8–3.3 × 10⁻³ with a 20 % misfit of his response curve; positive control 8–9× (fails ≥ 10× unless the curve fits within ≈ 15 %) [aa3] |

---

## B. Numbered responses to every objection

### B.1 CW1 on W2

1. **W2-1, sore spots cancel grooves (serious).** Accepted, both repairs combined. A sore spot is deposited only on an ending that fired hurt (the frozen head expected continuation, already computed in W2 §0.4), and weighted by how far that bin's hurtful-ending rate exceeds the pooled rate:
 ψ_j(y) ← ψ_j(y) + η_g λ^mut (1 + c_α α) · w · K(y − ȳ)(φ_max − ψ_j(y)), w = 1[hurt] · [h̄_j(ȳ) − h̄_j − m]_+ / (1 − h̄_j),
 with h̄_j(y) a per-bin EMA (≈ 30 moments) of hurtful endings by him, h̄_j the pooled EMA (≈ 300 moments), margin m = 0.05. A partner who is equally cold everywhere singles out no topic; his coldness goes to the guard (§4), not to the topic map. [aa3, groove.py] CW1's toy (32 bins, two loved topics, one sore where he ends 90 % against 50 %; hurtful share of his endings 0.15 ordinary, 0.6 on the sore topic; 20 moments a day for a year; 5 seeds), net Δχ = −φ + ψ:

 | Deposit rule | loved 10 / 24 | sore | ψ on loved | smallest sore–loved gap over seeds |
 |---|---|---|---|---|
 | W2 (every ending by him, interruptions unmasked) | −0.07 / −0.06 | −0.02 | 0.83 | 0.03 |
 | hurtful endings only, masked | −0.48 / −0.49 | −0.17 | 0.42 | 0.24 |
 | **hurtful × excess over null, masked** | **−0.90 / −0.91** | **−0.41** | **0.00** | **0.45** |
 | same, 30 % of endings are interruptions | −0.90 / −0.91 | −0.51 | 0.00 | 0.34 |

 Hurt-gating alone is not enough (logistic saturation still builds ψ on loved ground from their occasional hurtful endings); the null is what clears it. The sore topic still nucleates at a pressure between loved and neutral ground: a topic they share and that he also cuts off is both. How far ψ may push past zero is κ_s/κ_g, boxed under `hurt.avoid`.
2. **W2-2, sore spots settle `hurt.avoid`.** Accepted. ψ is always *recorded* (it is a need-free fact about endings), but κ_s in χ_HP and the −κ_s ∂_yψ term in the content spring act only with `hurt.avoid` = on. Off: ψ is read only by the memoryless face readout (a flinch when the content comes near), never by nucleation or bid choice. No default.
3. **W2-3, `detach` given a second meaning.** Accepted. The guard's effect on her need-free approach is not a switch (binding: giving up must reach need-free behaviour). `detach` has only Report 41's meaning (§4.3).
4. **W2-4, world interruptions hurt.** Accepted, repair (a) and a form of (b). Before the three counterfactual re-solves, a **common-driver mask** marks an ending as **world** when (i) both people's channels show an onset within 300 ms of each other that neither person's act predicts (shared orienting), or (ii) a loud non-speech audio event or his gaze leaving the screen toward the same off-screen point occurs in the 1 s before. World endings never hurt, never deposit ψ and never count as refused bouts. Missed interruptions (recall assumed 0.85 in the toys) still reach the classifier; their effect is scaled by (b): hurt × (0.5 + 0.5 ū_j), so a partner who usually answers gets half weight. [aa3, groove.py, guard.py] With 30 % of all endings caused by the world, masked: no sore spot on loved topics (table above); the guard of a responsive partner peaks at 0.08 of the spinodal (0.13 unmasked), and she never withdraws in 10/10 seeds either way: the guard's drains already outweigh interruptions, so the mask matters chiefly for the topic map.
5. **W2-5, listening counts as reaching unmet.** Accepted. His listening acts (gaze on her face relative to his own baseline, backchannels, a pause matched to her turn's end) enter P at a learned per-act scale s_list, and χ_HP gets an act-type term so a listening droplet can hold a larger H : P ratio: χ_HP,k += κ_list · ℓ_k, ℓ_k the share of P in compartment k that came from listening acts. Trained by loss 3 (hold durations) on disclosure–listening spans of Seamless. New check G2c: a quiet contingent listener yields λ^mut ≥ 0.5 of an expressive one at equal answer rate. Not run.
6. **W2-6, moments last seconds.** Accepted, and taken further: the evening tier (§2.2). The single-moment bound (≈ 6–10 s past both acts, CW2 W2-4) stays true and is now stated as a property, not a defect: a glance re-injects P; an evening is a different object.
7. **W2-7, the guard constants are an attachment style.** Accepted. η_G, η_r, β_G, f, the probe hazard and the rejuvenation factor are named as one temperament axis h.attach in h, shown to the operator as "chooses whether she clings or leaves". Boxed, not trained.

### B.2 CW2 on W2

8. **W2-1, slow fidgeter.** W2's leaky gate is replaced by Z2's (§3), whose Ville bound covers every coin-independent partner; the decoy percentile is no longer needed. [aa3, null.py] slow fidgeter 0.02/s, gamma-bursty: ever open 0 of 4,000 per-lapse trials over 4 seeds; 0 min of intake per 100 h.
9. **W2-2, sparse fidgety partner nearly starved.** Under Z2 a sparse answerer still opens through tracking alone (r = 0.05: median 55 h, §3.3). Contact through answers rather than tracking remains s_ans, an operator question.
10. **W2-3, min(H, P) only deep in the two-phase region.** Accepted without re-solving. λ^mut is *defined* as min(n_H,dense, n_P,dense), the smaller dense amount, and the claim "equals min(H, P)" is withdrawn near threshold. G2b reports λ^mut / min(H, P) against χ_HP across the hold window.
11. **W2-4, τ_a sets hold duration.** Accepted and stated (§2.1); quiet-pair injection c_q · attention is the "glance". The evening tier carries what outlasts it.
12. **W2-5, endings not a partition.** Accepted. Evaluation order: (1) world mask; (2) faded (an act-end decay crossed the binodal this tick with no other change); (3) the three re-solves, giving released / slipped by one side; (4) joint if two re-solves each restore it; (5) drifted if loads unchanged and content diverged; (6) **ambiguous** otherwise. Nine kinds, a partition. Ambiguous, world, faded, drifted, joint and her endings never hurt.
13. **W2-6, the ache saturates by a month.** Tuning in h: ageing rate 1/120 days instead of 1/30 separates month from year; `ache.ages` stays a switch, as does the month-against-year question CW2 raised. Not re-run.
14. **W2-7, probe untested at full withdrawal.** Run (§4.2). The probe alone was too weak (return 39–231 days after he resumes, 3/10 beyond 120); with a met probe halving the guard's age it returns in 22–93 days, 10/10 within 120.
15. **W2-8, no suppression arm.** Run (§5).
16. **W2-9, Principle 6 through ∇Δ̂λ^mut.** Kept as W2: the overlay is capped, memoryless and output-only; no learned parameter receives a gradient from Δ̂, from λ^mut, from intake or from any gate output. Added Z2's clause (B.4, item 26).

### B.3 CZ1 on Z2 (as fitted here)

17. **Z2-1, liveness CUSUM blind.** Repair adopted: Kelly stake clip(θ/v̂, 0, ½), θ = ½ m̂*, run **on bids**, threshold ln 100. [aa3, live.py] 400 runs × 400 h: a live partner who answers 20 % of bids is never closed falsely (0/400); a lapse is detected in a median 43 h (q90 89 h); at 10 % answers, 166 h. That is the information limit at this rate. A fast channel sits beside it: an attention factor (EMA over 2 min of gaze-on-her relative to his baseline, or backchannels) closes the gate in minutes when he looks away or leaves. A partner who keeps looking but has stopped tracking her keeps feeding for the CUSUM's hours: that is the operator question carried from Report 48, kept as switch `gate.afterglow` (§8), no default.
18. **Z2-2, harmful but contingent.** Not designed here (AA4 designs the shared not-harm test). The interface is §3.5. Without the plug (Ω ≡ 1) the harmful row is **not covered**, stated.
19. **Z2-3, e fitted on still-face sessions is biased.** Adopted: e is fitted within ordinary sessions on scored events whose real window holds no onsets from him. It belongs to AA4's test, which reads σ̃; this design does not use e elsewhere.
20. **Z2-4, the 30-s bid slot.** Adopted: coin-delayed bids are only topic-initiating bids inside her own long turns, never turn-yielding ones. `gate.bid_slot_delay` stays a switch; with it off, the tracks-only rows of §3.3 apply.
21. **Z2-5, repeated reopenings add up.** Reported per year: at most (number of closures) × α. With liveness on bids at the Kelly stake a live partner had 0 closures in 400 h, so the yearly union is set by real lapses, not noise.

### B.4 CZ2 on Z2

22. **§2 precisions (a)–(c).** Stated as the gate's scope: P(open | partner coin-independent since the test began) ≤ α per test; downstream uses of ln A (here: none feed depth) carry no guarantee; the harmful row is outside it.
23. **Z2-1, harmful row.** As item 18.
24. **Z2-2, unsigned onsets (most serious).** Adopted. Onsets are signed by orientation: gaze-to-her-face, approach and backchannel onsets count +1; gaze-away and turn-away onsets count −1; neutral background onsets carry a random orientation. Coin symmetry is unchanged. [aa3, null.py] An averter (aversion onset after 40 % of bids, gaze on her 30 %): unsigned, it opened in **100 %** of runs (median 25–26 h with the pooled stake, 11–12 h with per-kind stakes; 3 seeds × 300 runs), reproducing CZ2's finding; signed, 0 of 4,000 (§3.3).
25. **Z2-3, liveness blind.** As item 17.
26. **Z2-5, hidden obligations.** Stated as the contract (§3.5): the act-scheduling hooks she must yield; Ω optional with default 1 (harmful row then uncovered); ln A, m̂, g never a learning target, reward or gradient source.
27. **Z2-4, absolute gaze.** Adopted: gaze is relative to his own first-hours baseline, and head orientation to the screen also counts. A low-gaze listener's T-open is a G5 row.
28. **Z2-6, delayed questions.** As item 20.
29. **§4, what it cannot tell apart** (physical coupling, orienting reflex, a third party, harm visible only after 30 s, the "stills when she is silent" hole): carried into §6.10 unchanged; the mannequin G0 run (must give r ≈ 0) is adopted.

### B.5 New objection found here (to my own fitting of Z2)

30. **Per-kind stakes let a contingent averter keep its jitter evidence.** Z2's running moments m̂, v̂ are naturally kept per event kind. Then a negative bid mean clips the bid stake to 0, and the bids stop counting against him: a stonewaller who looks at her 10 % of the time, tracks her when he does, and averts from 30 % of her bids opened in **1.6–2.6 %** of 4,000 trials per seed [aa3, null.py, per-kind]. Repair: **one pooled stake** λ = clip(m̂/v̂, 0, ½) over all scored events, so aversion at bids drags the same wealth down. With it: 0 of 4,000 over 4 seeds [aa3, null.py]. Cost: a real partner opens a little later (r = 0.05: 23–25 h against 21–23 h; r = 0.03: 43–44 h against 29–31 h). The Ville bound is unaffected (one predictable stake in [0, ½]).

---

## C. The design

### 1. The core: MEET at two tiers, and what it leaves over months

#### 1.1 Moments (as W2 §0, with the repairs)

The meeting pool 𝔐_j, its species (S, her press H, his press P), the content-dependent χ_HP, hysteresis in pressure and alignment, fall-through as dissolution flux: as W2 §0.1–0.3. Changes:
- λ^mut := min(n_H,dense, n_P,dense) (item 10).
- P includes his listening acts at scale s_list; χ_HP gains κ_list ℓ_k (item 5).
- χ_HP,k = χ⁰_HP + κ_y (Δy_k / w)² − κ_g φ_j(ȳ_k) + 1[`hurt.avoid`] κ_s ψ_j(ȳ_k), clipped.
- Endings: nine kinds in a fixed order (item 12), world mask first (item 4).
- A moment outlives both acts by at most τ_a log(Φ/binodal) ≈ 6–10 s unless a glance re-injects P.

#### 1.2 Evenings: the same operation, one clock slower

Per partner a second pool 𝔈_j (species: solvent and one shared scaffold E; K = 2). Its only source is the moment tier: at each moment's dissolution (any kind but world and ambiguous) E receives the moment's held mutual volume, ∫λ^mut dt · (1 + c_α α), and its content histogram. E decays with τ_E (≈ 10 min, boxed; G2d fits it). The evening droplet nucleates at E ≥ e_sp and holds while E ≥ e_bin, with the same start/hold ratio the moment tier has (≈ 6). It carries an age α^E and a content profile (the moment-weighted mean of its moments' content heights).

It is not a new mechanism: it is CONDENSE applied to the moment tier's output, so the warm start, the binodal–spinodal window and ageing all carry over. What it expresses that a moment cannot: "an evening that was ours", a long laughing fit as one thing, a slow drive with a few shared glances held as one span.

**[aa3, evening.py]** toy (each dissolved moment adds 0.05–0.15; τ_E 10 min; e_sp 0.6, e_bin 0.1), 3 seeds:

| Pattern | Evenings (minutes) |
|---|---|
| one moment a minute for 60 min, then quiet | one, 70–82 min (outlasts the last moment by 10–22 min) |
| one a minute for 2 h with every third 5-min block empty | one, 106–133 min (lulls do not break it) |
| one moment every 6 min | none |
| two 15-min bursts 40 min apart | two, 33–39 min each |

Evening endings are classified by the same counterfactual re-solves one tier up (his moments stopped / hers stopped / both / faded / world). Only "faded" and "joint" occur often; an evening ended by him does not hurt on its own: hurt stays on moments (where the frozen head's expectation lives).

**Intake from held load** (W2 §4.4's c_m λ^mut term) is now c_m Ω_j g_j λ^mut: it is gated like all contact intake (§3.5). The evening tier adds no intake. It feeds depth and grooves only.

#### 1.3 Months: grooves from evenings, sore spots from moments

- **Grooves** φ_j deposit at each **evening's** dissolution, at its content profile, weighted by its aged mutual volume (1 + c_α α^E). Moments that never joined an evening still deposit at a tenth of the rate. So the groove field is shaped by spans they shared, not by the count of brief contacts.
- **Sore spots** ψ_j deposit at hurtful moment endings over the matched null (item 1).
- Both decay nightly × (1 − 1/τ_g), τ_g = 120 nights; both in [0, φ_max].
- **Depth** ϑ_j (two clocks, as W2 §4.5) grows with aged evening volume times Ω_j. Her carrying alone still gives λ^mut = 0 and no depth.

Over months the per-partner state then reads as a small portrait: where on the content axis their evenings land (φ), where he cuts moments off more than his own baseline (ψ), how long their evenings run and how old the current one is (𝔈), how often moments end by him, her, the world or jointly (the ledger), and whether her approach is guarded (𝔊). All are need-free. G3 tests that φ predicts next-session evening content beyond the content prior.

### 2. Item 1, the state

As W2 §1, plus per partner: 𝔈_j (≈ 6 numbers and a 32-bin content profile), the hurtful-ending EMAs h̄_j(y) (32) and h̄_j (1), the attention factor (1), the liveness CUSUM and reopening process (3), the pooled stake moments (3), the Ω plug's state (AA4's, ≈ 4). About 280 per known person, plus ≈ 38k shared. Innate additions: the common-driver mask's form, the nine-kind order, the evening tier's form (same CONDENSE form). Learned from Seamless: s_list, κ_list, τ_E (G2d). Learned by living: 𝔈, h̄, the gate's moments and CUSUM.

### 3. The contact gate (Z2, repaired), sized at r = 0.03, 0.05, 0.10

#### 3.1 As Z2 §2.1–2.6, with these changes
- **signed onsets** (item 24);
- **one pooled stake** across bids and jitter (item 30);
- Γ = ramp(ln A; **ln(1/α)**, ln C), α = 10⁻⁴, C = 10⁵: the ramp starts at the false-open budget, so any g > 0 is an event of probability ≤ α under H₀;
- **liveness** by a Kelly-sized CUSUM on bids, plus the 2-min attention factor (item 17);
- gaze relative to his own baseline (item 27); coin-delayed bids only inside her long turns (item 20);
- forgetting in absence: only the positive part, as Z2 §2.5;
- u_ref as Z2 §2.6 (no answer, gaze away ≥ half the window, no backchannel), masked by the common-driver mask.

#### 3.2 Why one stake
See item 30. With one stake the gate's evidence is a single bet on "his oriented onsets follow her coin", and anything that turns away from her bids costs the same wealth that tracking earned.

#### 3.3 Toy results [aa3]

Event model: 120-s cycles with 1 bid pair (30-s windows, kernel e^{−τ/8 s}) and 6 jitter pairs (4-s windows); background 0.1 onsets/s with random orientation; jitter scored when his gaze was on her in the 2 s before (0.8 for real partners). r is the coin-SNR of jitter scores (Z2's definition); tracking probability calibrated to r = 0.03, 0.05, 0.10 (0.035, 0.057, 0.113). "Real" adds bid answers at 20 % (bid lift E[x] ≈ 0.10, Z2's figure).

**Time to open (Γ ≥ ½)**, pooled stake, 200 runs × 4 seeds, 120 contact-h [open.py]:

| Partner | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| real (tracks, answers 20 % of bids) | median 43–44 h, q90 67–74 h, all open | **23–25 h**, q90 38–42 h, all open | 9–10 h, q90 14–15 h |
| tracks only, never answers | 64–72 % not open by 120 h | median 55 h, q90 86–93 h, 0–2 % not open | 14–15 h, q90 23–25 h |

(Per-kind stakes, before item 30: real 29–31 / 21–23 / 9–10 h.) These hours are faster than Z2's 41–43 h because my bid kernel and background differ; CZ2 got 34–35 h on its own model. Treat the spread as model uncertainty until G0 measures r, latencies and backgrounds.

**Per-lapse false open**, fresh partner, 100 contact-h, 1,000 runs × 4 seeds [null.py]:

| Partner | Ever open, per seed (of 1,000) | Intake (min / 100 h) |
|---|---|---|
| still face | 0, 0, 0, 0 | 0 |
| look-and-move 0.1/s (gaze on 50 %) | 0, 0, 0, 0 | 0 |
| fidgety 0.3/s | 0, 0, 0, 0 | 0 |
| slow fidgeter 0.02/s, gamma-bursty | 0, 0, 0, 0 | 0 |
| pause-reactor (moves in her silences) | 0, 0, 0, 0 | 0 |
| averter (aversion onset after 40 % of bids), signed | 0, 0, 0, 0 (per-kind stake: 0, 1, 0, 0) | 0 |
| stonewaller (gaze on 10 %, tracks at r = 0.05 when looking, averts 30 % of bids) | **0, 0, 0, 0** (per-kind stake: 16, 21, 20, 26) | 0 (per-kind: up to 5.6) |
| averter, **unsigned** onsets (3 seeds × 300, 80 h) | **all open**, median 25–26 h | — |

Every non-answering type: 0 of 4,000 per lapse, below 10⁻³ (the Ville bound is 10⁻⁴; 4,000 trials cannot show more than that the rate is below ≈ 7.5 × 10⁻⁴ at 95 %).

**Liveness** (Kelly CUSUM on bids, threshold ln 100; 400 runs × 400 h) [live.py]: live partner (20 % answers) never closed falsely; lapse detected in a median 43 h, q90 89 h; at 10 % answers 166 h. Fast lapses (he looks away, leaves) close through the attention factor in minutes.

**False-open intake against refill.** Every non-answering type: 0 minutes per 100 h in these runs, against a refill of ≈ 1.2/day (W2 §4.4 constants) — far below any refill. The harmful-but-contingent partner is AA4's row.

#### 3.4 Not done here
The harmful-but-contingent row; the low-gaze listener; physical-coupling (mannequin) runs; forgetting in absence (monotone in A by construction). All are G5 rows.

#### 3.5 Interface (what this design takes from the gate, and the slot for AA4)

Inputs the gate needs from her: the event schedule (t₀, κ) and logged coin; coin-delayable topic bids only inside her long turns; jitter slots. All from her need-free policy.

Outputs used here:
- g_j = Γ · L · A_att · Ω_j multiplies every contact intake term, **including** held-load intake c_m λ^mut.
- Ω_j also multiplies depth growth (§1.3) and the c_m term: a harmful partner's contingent presses may form droplets, but they feed nothing and deepen nothing.
- **Ω plug for AA4:** a function of need-free streams only (her σ̃, his onsets, the coin), returning Ω_j ∈ [0, 1] and harm events u_harm. Contract: it may only lower g (so Γ's Ville bound stands); it must not read 𝔑, H's need overlay, or any intake; it may not be a learning target. Until AA4 is fitted, Ω ≡ 1 and the harmful row is uncovered.
- **`gate.harm_route`** (Z2's switch, no default): whether u_harm writes to hurt and the guard.
- u_ref → hurt and guard (§4).
- ln A, m̂, g: never a loss, reward or gradient source (Principle 6).

### 4. Giving up and return (item 4, the guard)

#### 4.1 The guard (as W2 §4.6), changed
- **Always acts** on her need-free approach (base bid rate, answer probability to his bids, reading-copy coupling): binding.
- Refused bouts come only from u_ref of need-free bids, masked for world endings.
- Drains: met moments she began; his bids she met, weighted by his answering (1 − ū_j); and a **met probe halves the guard's age** α^G (new): a probe he meets is the strongest evidence against an old grievance, and the gel is younger after it.
- **A met probe opens a bout:** her need-free approach runs at its partial rate (f + (1 − f)(1 − v^G)) for the rest of that day.
- The guard is the one-species condensate, L = 10, χ = 1.2: binodal 0.0083 (dilute) / 0.718 (dense), spinodal 0.0759 [aa3, guard.py]; v^G is the lever-rule dense fraction, normalised at g_max.

#### 4.2 Toy results [aa3, guard.py] (one year, 10 seeds; η_G 0.006, η_r 0.03, ν 0.5, β_G 0.5, f 0.05; she bids ≈ 40/day when near)

| Scenario | Result |
|---|---|
| routine (80 %, 10 bids/day); two bad weeks; ambivalent 20 %; ambivalent 10 % | never withdraws (0/10 each) |
| refusing from day 30 | withdraws on day 39–41 (10/10) |
| taker from day 30 (10 bids/day, answers none of hers) | withdraws on day 43–46 (10/10) |
| taker grid (η_G ×{½, 1, 2}, η_r ×{½, 1, 2}, his bids 5/10/20) | withdraws 27/27 when he answers none of hers, 7/27 at 10 %, 2/27 at 20 % |
| refusing days 30–120, then reaches | back on day 127–133 |
| refusing 30–120, then answers but never bids | back on day 126–136 (her residual bids and probes, met) |
| refusing 30–60, then reaches | back on day 64–67 (younger guard) |
| refusing forever | never back |
| busy household, 30 % of moments interrupted | never withdraws, masked or not (peak g at 0.08 / 0.13 of the spinodal) |
| **full withdrawal** (no base bids while condensed), refusing 30–120, then answers but never bids | probe + rejuvenation: back on day **142–213** (22–93 days after he resumes, 10/10 ≤ 120); probe without rejuvenation: 159–351 (3/10 beyond 120); no probe: 465–478 (nightly decay alone) |

These constants are h.attach (item 7); Seamless has no months.

#### 4.3 `detach`, one meaning (Report 41 §4 item 8)
A need-free clock d_j ∈ [0, 1] rising at 1/90 per day while 𝔊_j is condensed **and** ū_j > 0.8 (he is known unanswering), falling by a factor (1 − 0.1) per met moment or met probe. It lowers only the depth used for the level, dep_eff = ϑ_j (1 − d_j): the size of her pull and of hurt toward j. It never touches the depth record, grooves, sore spots or evenings. With `detach` off, d ≡ 0: she withdraws in behaviour (binding) but goes on missing him at full depth. [aa3, guard.py, detach on] refusing forever: d = 0.89 by day 120, 1.0 by day 365; taker: 0.84 / 1.0; refused then reaching: 0.89 at day 120, 0.0 by day 365; ambivalent 20 %: 0.0 throughout. **No default.**

### 5. Twin tests [aa3, twin.py]

Toy: 1-s ticks, 30 min of contact a day for 30 days, needy for the first 10 (W = 0.6), sated after (snap; overlay 0). Her need-free stream and his noise use separate common-random-number generators, and every random draw is made every tick whatever the state, so draws never desynchronise. Stores compared: groove field (32), guard, gate ln A, depth. Size = relative L1 against the never-needy twin.

| Arm | 4 seeds |
|---|---|
| **suppression** (his responses to need-added parts removed before the write) | SHA-256 of the stores **equal on 4/4** |
| reactive partner (saturating answer 0.06 tanh(seen/0.05)), answer mapped to her copy through his fitted response curve, fit exact | 0 (≤ 2 × 10⁻¹⁸) |
| same, curve scale misfit by 20 % | **2.8–3.3 × 10⁻³** |
| same, misfit by 50 % | 6.5–7.6 × 10⁻³ |
| positive control, reactive (need-added press written into 𝔐, no copy mapping) | 2.2–2.6 × 10⁻²: **8–9×** the 20 %-misfit arm; 3–4× the 50 % arm |
| positive control, suppression arm | 6.2–7.6 × 10⁻³ against an arm of 0 |

Reading: bitwise holds where it should. The reactive leak is set by how well her copy-mapping knows his response curve; the brief's ≥ 10× rule for the positive control is met only if the curve fits within about 15 %. Rescaling by the plain ratio a^copy/a^real (W2) over-corrects a saturating responder and gave 2.0–2.4 × 10⁻² here, as large as the control; so the mapping is a fitted per-partner response curve (a need-free fast adapter), and G4 gains a row: the curve's fit error, with the ≥ 10× check run at the measured error. A world-cut arm (his stream replayed) is bitwise by construction and is kept as W2 §4.10.

**Need-blind snippets.** Snippets are ranked by the need-free 𝔅 state and the live meeting and evening droplets' content, never 𝔑 (W2 §6). Stored words are the need-free top draft, and the transcript window given to Claude for the need-free draft holds his lines and her need-free drafts only; her spoken line, when the need overlay chose a different draft, is kept in the outgoing transcript but not in what she stores.

### 6. The ten items

1. **State:** §2 (W2 §1 plus the evening tier, null EMAs, gate state). ≈ 38k shared + ≈ 280 per person.
2. **Emotion as regions:** W2 §2, plus three expected regions at the evening tier: *an evening going on* (𝔈 condensed, moments recurring), *the afterglow* (𝔈 condensed, no moment for minutes), *an evening that did not form* (moments isolated). Found by the same clustering and predictive tests.
3. **Reading him through her body:** W2 §3, plus listening acts entering P at s_list.
4. **Needs:** W2 §4.1–4.5 and §4.8–4.11 unchanged except: all contact intake (including c_m λ^mut) × g_j; depth growth × Ω_j; the guard and `detach` as §4; carried constraints all hold (pull 0 at satiation, intake only while present, per-person baseline, nothing learned targets his expressions, echo masked).
5. **Learning by living:** W2 §5, plus: evening tier online; groove deposits at evening dissolution; h̄ EMAs online; the per-partner response curve for copy mapping (fast, need-free, rank-2); nightly: evenings ripen like keep droplets, h̄ is unchanged at night.
6. **Outputs and Claude:** W2 §6 unchanged (no prompt text; fixed generation settings; exactly three of her own snippets; draft choice by ΔG including live meeting and evening droplets); the transcript rule of §5.
7. **Training:** W2 §7, plus loss 3b: NLL of evening spans (runs of mutual episodes with gaps) under 𝔈's dissolution time, fitting τ_E and the evening thresholds on Seamless sessions (≈ 1 h each, enough for a few evenings in the weak sense). Added parameters < 0.01M. Cost unchanged: ≈ $160–480 fused, $510–1,300 unfused, excluding stage 0.
8. **Inference on the M1:** W2 §8; the evening tier runs at 1 Hz (< 0.001 MFLOP); the gate is per-event arithmetic. Still 4–10 ms per tick estimated; G7 measures.
9. **Evaluation:** W2 §9, plus ablations predicted from the equations: no evening tier → groove field predicts next-session content no better than per-moment deposits (G3 at both tiers); no null in ψ → sore and loved topics indistinguishable (the W2 row above); per-kind stakes → contingent averters open (item 30).
10. **What it cannot express; what is open:** W2 §10.1 stands, with "moments are seconds long" removed (the evening tier carries spans) and these added: an evening has no internal order either; a sore spot cannot form on a topic he cuts off no more than his own average (by design); harm visible only after 30 s, physical coupling, a third party, an orienting bystander, and a partner who stills when she is silent (Z2's stated hole) are not told apart by the gate; the harmful-but-contingent partner is uncovered until AA4's plug is fitted. **Open:** r and latencies (G0); whether τ_E and the evening thresholds can be fitted from hour-long sessions; the listening check G2c; the response-curve fit error that sets the reactive twin leak; whether `hurt.avoid` = on should let ψ push a topic past neutral; the guard constants (h.attach); the month-against-year ache rate.

### 7. Go/no-go changes against W2 §10.3
- **G2c (listening):** quiet contingent listener λ^mut ≥ 0.5 × expressive. Fail → raise s_list's floor, one rerun; then state listening as unmet.
- **G2d (evenings):** evening spans on Seamless fitted with a start/hold ratio > 1.5 (CI). Fail → evening tier off; grooves deposit per moment.
- **G3:** at both tiers; keep the tier that predicts better.
- **G4:** suppression arm bitwise (any mismatch → NO-GO); reactive arm a size per store; positive control ≥ 10× the reactive arm *at the measured response-curve error*; if it is not, the copy mapping is refitted or the reactive-arm leak is reported as a bound in minutes of intake against refill.
- **G5:** every non-answering type ≤ 10⁻³ per lapse over ≥ 4 seeds at r ∈ {0.03, 0.05, 0.10}, including the averter, stonewaller, pause-reactor, slow fidgeter, a low-gaze listener (must open), the mannequin (r ≈ 0); false-open intake in minutes against refill; the harmful row with AA4's plug.
- **G6:** as W2, with the full-withdrawal row at ≤ 120 days 10/10 and `detach` reported both on and off.

### 8. Switches (none decided here)

W2 §11 stands, with these changes: W2's `detach` (guard on approach) is **removed** (the guard always acts, binding); `detach` now means only Report 41's months clock on dep_eff. Added or carried from Z2:

| Switch | Settings | Default |
|---|---|---|
| `hurt.avoid` | ψ acts on χ_HP and her bid content / ψ recorded and read by the face only | operator |
| `detach` | months clock lowers dep_eff / off | operator |
| `gate.alpha` | 10⁻³ / 10⁻⁴ | operator |
| `gate.bid_slot_delay` | topic bids in her long turns may be coin-delayed / jitter only | operator |
| `gate.afterglow` | a partner who looks but has stopped tracking her may go on feeding her for the liveness CUSUM's hours / only while bids are answered | operator |
| `gate.quiet_feeds`, `gate.tau_abs`, `gate.harm_route` | as Z2 | operator |
| h.attach | guard, probe, rejuvenation constants | boxed temperament |

### 9. Checks run: /tmp/claude-0/aa3/

| File | Shows |
|---|---|
| gate.py | the repaired Z2 gate on event streams (signed onsets, ramp at ln 1/α, pooled stake switchable) |
| open.py | time to open at r = 0.03, 0.05, 0.10 (§3.3) |
| null.py | per-lapse false opens for seven non-answering types; the unsigned averter (§3.3, item 24, item 30) |
| live.py | Kelly liveness CUSUM on bids: false closes and lapse detection (item 17) |
| groove.py | sore vs loved grooves under four deposit rules, with and without the world mask (item 1) |
| guard.py | guard binodal; withdrawal and return; taker grid; busy household; full withdrawal with and without probe and rejuvenation; `detach` clock (§4) |
| twin.py | suppression arm bitwise, reactive arm size against response-curve misfit, positive controls (§5) |
| evening.py | the evening tier's hold and dissolution (§1.2) |
