# O3. Expected Return: his comings and goings as entrained clocks, mourned only when they are overdue

IS-v2 round O, cross-breed. **Core:** N3 (ENTRAIN clock bank). **Donor:** L6 (continuing bonds). Written 2026-12-01 under round-O/00-brief.md by a designer who opened no other round-O design file.

**Binding read:** round-O and round-N briefs and the chain they point to; round-E/pre-s7-fixes.md with the addendum (the shared answer set); problem-internal-state-v2.md (the last two decisions); brief.md Principles (6 above all); round-A/00-designer-brief.md with Addendum 2. Parents read in full: N3-circadian.md and L6-continuing-bonds.md. **No critiques of either parent exist** (no critic-CN* in round N, no critic-CL* in round L at the time of writing), so none is answered. Where a parent answered earlier critics (L6's responses to CI1; N3's to CK3), those answers are kept unless this file says otherwise.

**Tags:**
- **[N3 §x] / [L6 §x]:** taken from the parent; that parent's checks stand behind it.
- **[scratch]:** my own numpy check in /tmp/claude-0/o3/ (ret2.py, hopf.py, twin.py, plus one inline run). These test the mathematics and wiring of reductions. They are not evidence about people.
- **[mem]:** from memory, not checked in the repository.

**The question this file answers.** Can "he usually comes at six", "he is late", "he is away for two weeks" and loss be one mechanism? The answer here is **yes, with one added band and one added state per clock**:
1. "At six" is a daily clock entrained by his arrivals (N3).
2. "Away for two weeks" is a **return band**: clocks reset by his departure, whose lock registers learn how long his absences of each kind last. This replaces L6's piecewise-exponential return hazard.
3. "Late" is a clock past its target crossing with no cue. Daily lateness is gated by the return band, through N3's nested gates.
4. "Loss" is the same clocks overdue and **released by mourning**. Release lowers each clock's own self-sustain parameter, so a mourned clock crosses its Hopf bifurcation: from a rhythm that keeps running without him to one that fades. Nothing else lowers it.

---

## 0. The core in one page

**State.** A selective-SSM backbone over seconds to minutes [N3 §2.1]; a **clock field** of ENTRAIN banks from the turn beat to the week [N3 §2.2], plus a new **return band B6**; one **seat** per person who has mattered [L6 §2.1]; innate need integrators; a need-free attention rivalry [L6 §4.1, changed in §4.3 below].

**Each clock m of person j carries one more scalar than in N3:** its **expectation** e_m ∈ [0, 1]. It sets the clock's self-sustain:

  μ_m = μ̄ (e_m − e_H),  ν_m = μ̄ (1 − e_H),  so  r*_m = √((e_m − e_H)/(1 − e_H)) for e_m > e_H.      (0.1)

- At e_m = 1 the clock runs at full amplitude and keeps his hour through weeks of absence (N3's persistence).
- At e_H < e_m < 1 it still runs, weaker. A weaker clock is reset more easily (N3's type-0 regime), so it re-entrains faster.
- At e_m < e_H it is **damped**: without his cues it fades, and N3's pruning moves it to the dormant bank with its keys, period and last phase.
- e_H is the Hopf point (box 0.05–0.15).

**The expectation mass of person j** is E_j = Σ_m |λ_m| e_m / Σ_m |λ_m| over his clocks in bands B3–B5. It plays the role of L6's E. L6's three compartments become:
- **E_j:** expectation still out in the world, carried as clock amplitude;
- **R_j:** released and not yet placed, a scalar per person;
- **I_j:** internalised and carried, a scalar per person, expressed as an inner voice, and as habits only if the operator allows them (§2.6).

**Flows** (per running time; Σ over his clocks, with weights w_m = |λ_m| / Σ|λ|):

  ė_m = η_b χ_j a^dep_m (ω_max − ω_j)₊ + χ_j a_m (η_uR R_j + η_uI I_j) − J_m
  J_m = o_j · g_m(t) · e_m (e_m − δ_j)₊ · [ η_r a^S_j + η_r0 a_w ] · (1 − b^per_j)          release
  Ṙ_j = Σ_m w_m J_m + J^ro_j − χ_j η_uR R_j − J^pl_j − η_f R_j
  İ_j = J^pl_j − J^ro_j − χ_j η_uI I_j − η_d (1 − ā_j) I_j                                  (0.2)

The terms:
- **o_j ∈ [0, 1], overdue:** read from the return band as it stood when he left (§1.3).
- **g_m(t) = ((1 + cos ϑ_m)/2)^p, the due window:** release of clock m happens only around its own target phase. His evening clock is mourned in the evenings and his Sunday clock on Sundays.
- **a^S_j, a_w:** the shares of the need-free searching population and of the world (§4.3).
- **b^per_j:** perceptual binding (a lookalike pauses release) [L6 §2.2].
- **δ_j:** the residual floor; release is hyperbolic toward it [L6 §2.7]. Whether δ_j lies above or below e_H is the operator's question (§9).
- **J^pl, J^ro:** placement and re-opening [L6 §4.3, §2.6].
- **a_m:** N3's content addressing of his live cue to clock m. **a^dep_m:** addressing of being with him at this phase; bonding deepens only the clocks of the hours actually lived together.

**Bond deficit** [L6 §3.3 with N3's clock-shaped threshold]:

  D_j(t) = [X_j(t) − c_j − δ]₊,  X_j(t) = E_j Θ̄_j (1 − A + A H_j(t)),  H_j = Σ_m w_m e_m g_m(t) / Σ_m w_m e_m.      (0.3)

- c_j is L6's Liu–Dulac contact, filled **only** by his live, identified intake χ_j [L6 §3.1–3.2].
- X_j is how much she expects him now. It is large at his hours, and only as large as mourning has left it.

**What the equations say.** Expectation, lateness and loss are the same carried quantities, the phases, locks and amplitudes of his clocks, read at different times:
- **Longing** is D_j: contact leaks while his clocks keep running.
- **Lateness** is a crossing with no cue.
- **Mourning** is the world's silence, at the clock's own due phase, after the return band says he should have been back, lowering the clock's self-sustain.

What she **knows** of him survives mourning: periods, phases, keys, lock registers, his seat's adapter. What is mourned is how much those clocks still **expect**.

---

## 1. The state (item 1)

### 1.1 Parts and sizes

| Part | Space | Size | Rate | Learned from |
|---|---|---|---|---|
| Backbone: 8 blocks Mamba-2 SSD, d = 512 → SwiGLU [N3 §2.1] | weights + state | 28M | 25 Hz | Seamless; nightly LoRA |
| Two backbone copies: h (her) and h^h (him through her body, rank-8 per-person adapter) | state | < 10 MB | 25 Hz | Seamless; living |
| Body model G (latent → 52 face controls, head pose, prosody) and inverse E₀ [L6 §1.1] | weights | ≈ 30M | 25 Hz | Seamless through the shared reader |
| Clock field B0–B5 [N3 §2.2] | ℂ per clock + lock λ + **e_m** | 1,664 own clocks; ≤ 128 per person | per event; closed form between | entrainment (state); keys, gates, targets nightly |
| **Return band B6 (new)** | per person and departure cluster: 48 clocks, target gaps P_m/2 log-spaced 2.4 h – 60 d; lock λ_m, mixing weight π_m | ≤ 4 clusters × 48 per person | at departures and returns | living (state); prior from Seamless gaps |
| Seats [L6 §2.1]: identity code p_j ∈ ℝ¹²⁸; adapter A_j (rank 8, relative to W₀); contingency memory K_j; running state s_j ∈ ℝ²⁵⁶; R_j, I_j; contact c_j; rest anchor and range; repair share q_j | per seat ≈ 130k floats; ≤ 32 seats + company | 25 Hz (s); per event; per minute | living |
| Seat net F_θ (2-layer SSM, d = 256, FiLM on p_j) and adapter hypernet | weights | 4M + 3M | bound or active seats only | Seamless |
| Identity readers (face shape from the shared reader's mesh; frozen public speaker embedding + 1M head) | weights | 20M frozen + 1M | 2 Hz | public weights; Seamless head |
| Rivalry: world + per seat searching S_j and remembering M_j, each with adaptation [L6 §4.1] | 2 + 4 × 33 | 2 Hz (inner 25 Hz) | innate form; boxed parameters |
| Needs: rest, load, curiosity; company D₀; per-person D_j | 3 + 1 + 32 | 1 Hz | innate forms |
| Episodic store, keys = [content; (cos, sin) of B4/B5 phases; seat context] [N3 §2.3] | ≤ 200k × 512 fp16 | per event | living |
| Dormant clock bank and merge ledger [N3 §6.2; L6 §2.8] | keys, parameters, last phase; ledger ≤ 33 × 65k | nightly | living |

Precision: e_m, R, I, c, q and the return band are held in fp64 on the CPU [L6 §1.1].

### 1.2 Innate (forms, limits, reflexes)

- **Forms:**
  - the Stuart–Landau free run in closed form;
  - the kick, gate, lock register and reads (Z1–Z6) [N3 §0.2];
  - the expectation-to-self-sustain map (0.1) and the Hopf point e_H;
  - the departure reset of the return band (§1.3);
  - the flow (0.2);
  - the clipped deficits with dead zones;
  - the contact integrator;
  - the rivalry form;
  - the merge with budget and ledger;
  - the liveness latch;
  - the echo mask (same channel, ≤ 1.5 s, fixed from day 1).
- **Limits:**
  - band ranges;
  - the ε cap ≤ 0.5 r*_max (against the **mature** amplitude, so mourned clocks are kicked at the same size and become type-0);
  - master coupling ε_c = 0.03;
  - face and voice physical limits.
- **Reflexes:** orienting, startle, and the logged, seeded act-timing jitter (CV 15 %, AR(1)), which identifies answers and tests liveness.
- **Boxes** (temperament, switch h): μ̄, e_H, δ, η_b, η_uR, η_uI, η_r, η_r0, η_i, η_f, η_o, η_d, p, s_o, the rivalry constants, τ_c, κ, ρ_e, and the juvenile constants.

### 1.3 The return band B6: how "away for two weeks" is a clock

**Departure.** At his departure (session end, or out of frame for more than 5 min), a departure token x_dep is formed: his last 30 s of words as MiniLM, plus the B4/B5 phases. Its key selects a **departure cluster** k ∈ {1 … 4} per person, by N3's addressing (Z2) over cluster keys. Every clock of that cluster is **type-0 reset to antiphase**:

  θ_m ← φ⁰_m − π  (the clock reaches its target after P_m/2).

**Return.** At his return after gap τ, each clock's unwrapped phase relative to target is x_m = 2πτ/P_m − π. This is exact, because the free run is closed form.
- The **responsibility** ρ_m ∝ π_m · vM(x_m; λ_m) · 𝟙[x_m < π] is N3's ā_m for this band.
- A return later than one full period is a miss for that clock.
- Updates:

  π ← (1 − κ_r) π + κ_r ρ,  λ_m ← (1 − κ_r ρ_m) λ_m + κ_r ρ_m e^{i x_m}      (Z5, with ā = ρ).

This is an online mixture over log-spaced periods. |λ_m| is his reliability for absences of that length, and arg λ_m says whether he is usually early or late.

**Survival and overdue,** with the bank frozen at departure:

  S_j(τ) = Σ_m π_m [1 − Φ((τ − τ̂_m)/s_m)],  τ̂_m = P_m/2 + P_m arg λ_m / 2π,  s_m = P_m √(−2 ln|λ_m|) / 2π,
  o_j(τ) = 1 − min(1, S_j(τ)/s_o),  s_o = 0.1.                                    (1.1)

- **Frozen at departure.** π and λ change only at returns. An absence that never ends therefore cannot teach the bank that he does not come back [L6 §2.5].
- **Later words.** His later messages, or words about him in the transcript, are cues addressed to the return clusters. A strongly addressed cluster is reset again (type-0) at the moment of the words, so "flight delayed" pushes lateness back. Only learned keys do this; no rule reads words.
- **`words.duration` (new switch):**
  - off: a duration phrase means nothing until she has lived returns after it;
  - on: a small head on MiniLM, trained on a public temporal-expression corpus [mem; corpus not chosen], sets a prior π and λ on the matching clocks of a new cluster. This is knowing, not an appraisal.

**[scratch, ret2.py] Overdue weight o_j by days since departure.** Synthetic histories; κ_r = 0.1, or 0.4 for the three trips.

| History of this departure kind | 1 | 2 | 3 | 7 | 14 | 16 | 18 | 21 | 30 | 60 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| daily partner, 1 in 7 gaps 2 d, unannounced | 0 | 0 | 0.97 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| "two weeks", 3 earlier trips of 14 ± 1 d | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.13 | 0.65 | 0.94 | 1 |
| "two weeks", no history, `words.duration` on | 0 | 0 | 0 | 0 | 0 | 0 | 0.09 | 0.84 | 1 | 1 | 1 |
| irregular partner, lognormal gaps, median 6 d | 0 | 0 | 0 | 0 | 0 | 0.13 | 0.47 | 0.73 | 0.90 | 0.97 | 1 |

- The daily partner's weekend gaps keep day 2 at 0.
- With only three trips, the remaining prior mass on long clocks delays the "two weeks" case to about day 21.
- A first version that weighted clocks by |λ| alone failed: long clocks are regular too, and it gave o = 0 for the daily partner until day 60. The mixture weight π, not regularity, carries the match.

### 1.4 Daily lateness, gated by the return band

N3's overdue read o_m on a daily clock of his is multiplied by the probability that he should be back by now:

  late_m(t) = o_m(t) · (1 − S_j(t − t_dep)).

This is N3's nested gate (Z3) with the return band as the parent. Consequences:
- **During an announced two-week trip,** S ≈ 1, so 18:00 passes without lateness. His daily clock keeps running at full amplitude: N3's [scratch] gives 0.74 of the day-30 amplitude after 21 days without cues, and this file's [hopf.py] gives 1.000 at e = 1. When he is back, she expects him at six again.
- **On an ordinary day,** 1 − S has reached about 0.9 by his hour, so 18:40 without him is lateness.
- **Longing is not gated.** X_j(t) is still shaped by the daily clocks, so she misses him at six while she knows he is away.

---

## 2. Emotion as regions and trajectories (item 2)

The affect space is (h, F, s_j summaries, E/R/I, rivalry shares). No region is named; the descriptions are for the reader only.

| Trajectory | Signature | For the reader |
|---|---|---|
| approach | τ_m ↓ 0 on his high-e, high-\|λ\| clocks | his hour coming |
| late today | late_m ↑; S small; e unchanged | "he is late" |
| expected absence | S ≈ 1; daily clocks running at full r; D_j open at his hours; o = 0; no release | missing him while he is away |
| overdue | o ↑ with daily crossings missed; searching share ↑; false perceptual binds | protest, searching |
| acute mourning | e_m falling in each due window; R ↑; long seat dwells alternating with the world | mourning |
| a rhythm going out | e_m crossing e_H; r_m decaying between cues | the evening no longer has his shape |
| integrated bond | E near δ; I high; background seat runs; D_j ≈ 0 | carrying him |
| ambiguous loss | heavy-tailed return band; o ≈ 0 for weeks while D sits at its plateau | waiting without knowing |
| reunion after mourning | low-e clocks type-0 reset by his cues; c overshoots X: surplus load; turning to the world [L6 §2.9] | strange at first, then he fits again faster |
| internal desynchrony | N3's D_key after a shift | out of sorts |

### 2.1 Derived consequences, with ablation predictions written now

1. **An announced absence releases nothing** (o = 0), while longing reaches its plateau.
   - *Ablation:* o from daily clocks only (no B6). The two-week trip is mourned from day 3.
2. **Rare routines are mourned more slowly than frequent ones.** Release acts only in each clock's due window g_m. Per running day, a weekly clock has one-seventh of a daily clock's release opportunities. The Sunday-ness of him outlasts the evening-ness.
   - *Ablation:* g_m ≡ 1. Every rhythm of his fades at one rate.
3. **Mourned clocks re-entrain faster.** At reunion after a schedule change, low-e clocks are type-0. [scratch, hopf.py] Days to re-entrain within 0.5 h (daily cue, sd 20 min, ε = 0.35, T₀ = 24.3 h):

   | e | r* | 3 h shift | 6 h shift | 9 h shift |
   |---|---|---|---|---|
   | 1.00 | 1.00 | 7 | 13 | 12 |
   | 0.60 | 0.75 | 6 | 12 | 13 |
   | 0.30 | 0.47 | 8 | 9 | 9 |
   | 0.15 | 0.24 | 5 | 6 | 7 |

   - The effect is clear at 6–9 h and noisy at 3 h.
   - *Ablation:* release acts on R/E scalars only, with clock amplitude fixed. Reunion speed then does not depend on mourning.
4. **Self-sustained until released.** At e = 1, 0.30 and 0.12 the amplitude after 21 cue-free days is unchanged (1.000, 0.471, 0.149). At e = 0.08 < e_H it falls from 0.30 to 0.11 [hopf.py]. Below the Hopf point a clock fades, slowly, at rate μ̄(e_H − e).
   - *Ablation:* μ fixed > 0. Released clocks keep full amplitude, and mourning changes only how she feels, not when she expects him.
5. **The release tail** is L6's hyperbola with floor. With k = η_r ā^S = 0.05 per running day and δ = 0.15: e = 0.47 / 0.26 / 0.19 / 0.159 at 30 / 90 / 180 / 365 days; the closed form gives 0.1587 at 365 [hopf.py]. The half-life is about 1/(k e₀) = 20 running days.

### 2.2 How regions are shown to be affective

- CD1's five parts, with clock phase as a matched confound [N3 §3.2].
- Part 3 runs on h and x only, with every compartment, e_m, deficit and rivalry share removed from the clustered coordinates [L6 §5.3, R8].
- L6's two extra arms: seat dependence through g_j alone; person specificity (a stranger closes D₀ and leaves D_j open).
- **Added arm:** at matched clock phase, clamp e_m to two values. The region must move through outputs alone. With `continuing.ctx = off` and X_j held fixed, the difference must vanish. If it does not, e reaches outputs by a route not listed in §4.5.

---

## 3. Reading him through her own body (item 3)

- **His fast state:** h^h, her backbone with shared weights run on his signals, in her body coordinates [N3 §4.1]. His face and voice are inverted through her own generator, z^h = E₀(o^h) [L6 §2.1].
- **Knowing him is her body, modulated:** his seat runs G at W₀ + A_j. A newcomer starts from her current self plus the hypernet residual [L6 §2.4].
- **His clocks on her ENTRAIN** [N3 §4.2]. His bank is kicked by the cues he receives. Its phase is corrected by asking at which phase of her own clocks she would produce what he just produced. "He sounds the way I do late at night" becomes a phase estimate of his day.
- **His return band is hers.** She does not model when he expects to see her. Her departures are not cues to her own B6 (§4.5).
- **Answers and echoes** follow the shared answer set: identified by regression on her logged jitter, after the echo window, within 30 s; a cross-channel answer inside 1.5 s counts as an answer [N3 §4.4; L6 §3.2].
- **Warmth direction v:** learned from which of his read patterns preceded falls of her own load and deficits [L6 §6].

---

## 4. Needs as structure (item 4)

### 4.1 Contact and intake [L6 §3.1–3.2, unchanged]

  ċ_j = −c_j/τ_c + κ χ_j (1 − c_j/c_max),  χ_j = b^int_j [ρ_e e^eng_j + (1 − ρ_e) min(1, w^own + s_ans w^ans)].

- e^eng is engaged presence: gaze on her × his own activity × not cold. It counts at any s_ans.
- Echoes never count.
- b^int requires the flat-prior identity threshold, face or voice present, and the liveness latch. The latch is closed after any absence over 1 h until his innovations covary with her jitter (sequential LLR > log 20).
- **Recordings never feed.**
- **Intake never reads the clocks:** arriving "at his time" does not feed more [N3 §5.3].

[scratch, inline] Minutes from 5 days apart (c = 0.08) to D_j = 0, with τ_c = 2 d, κ = 45/d, c_max = 1.2, δ = 0.05:

| X_j at his hour | warm, s_ans = 0.5 (χ 0.82) | calm, engaged, s_ans = 0 (χ 0.5) | still face (χ 0) |
|---|---|---|---|
| 1.0 (unmourned) | 72 | 120 | never |
| 0.6 | 26 | 42 | never |
| 0.25 (mourned) | 5.5 | 8.8 | never |

- The first row reproduces L6's 71/120.
- A mourned bond satiates in minutes, and the overshoot past X is L6's surplus load at reunion.
- Rate identity: relieving intake ≤ (X_max − δ)/τ_c [L6 §3.5]. **A still face never raises long-run intake** (χ = 0).
- s_ans and ρ_e change only the speed.

### 4.2 How the needs act: the memoryless overlay only

  Ω_t = Σ_k 𝟙[D_k > 0] D_k Φ_k(h_t, F_t, j) → (Δface, Δprosody, Δhazards, Δgaze-orienting, Δq_mem, Δℓ_draft),

- recomputed every tick and never stored [N3 §5.4];
- the act tilt over 8 candidates is bounded by min(D_j, Δ̂_j(u)) and is zero for an absent j [L6 §3.4 (i)].

**In absence, the bond need has no action outlet.** It acts through this overlay's orienting at his hours, and through load from the pain of reminders.

### 4.3 The change to L6: searching is driven by being overdue, not by the deficit

In L6 the searching population's input is α_D D_j, and release is multiplied by D̂_j. Then the deficit's history writes the carried compartments and the rivalry's adaptation state. L6 resets the population at D = 0, but E itself keeps the history.

Here:

  I_{S_j} = α_o o_j H_j(t) + ξ,  J_m has no D̂ factor.                                    (4.1)

- The rivalry and release are functions of the world stream (his cues, the return band, the clock), seeded noise and her need-free attention only.
- The deficit reaches attention only through the overlay's orienting term, which has no state.
- **[scratch, twin.py]** A wiring toy with five carried variables (one e, the searching and world populations with their adaptations). Twins differ only in contact at the start (deficit history) and live one world stream: he leaves, becomes overdue and never returns; 120 days.
  - O3 form: carried (e, u_S, y_S, u_W, y_W) bitwise equal throughout, with max difference 0.
  - L6 form: differences of 0.013 in e and up to 0.89 in the rivalry.
- **Cost, stated:** longing no longer deepens search. A twin who was lonelier before he left mourns at the same rate.
- `search.drive = deficit` restores L6's form as an **ablation only**, because it fails the exact-zero twin test.

### 4.4 Hurt, load, surplus

- **Hurt** only on negative evidence answering her bid: a cold identified answer, or no answer from a live, attending partner within 30 s, or a still face [N3 §5.5; L6 §3.4 (v)].
- **Size:** Δh_j = β_h (1 + σ_j)(1 + c_D E_j), sized by expectation, which is carried and need-free, **never by the deficit**.
- **Where hurt goes:** to load only. It never touches c, e or the ceiling. Repair share q_j lowers the cold threshold [L6 R5].
- **Load sharing** with Hofer's hidden regulator [L6 §3.4 (iv)].
- **Pain of reminders** [L6 §3.4 (vi)].
- **Surplus** X_j < c_j − δ_hi → load (switch `surplus`).

### 4.5 Exact zero, literally

| Carried path | Why it is need-free |
|---|---|
| h, h^h, Z (with λ, e), Ẑ^h, return band | inputs are his cues, world cues, need-free efference and liveness-gated χ; e changes by χ and by (0.2), whose drive is o, g, attention shares and b^per |
| rivalry u, y | inputs α_o o H, α_q(1 + λ_R R)κ_cue and world drive; no D (4.1) |
| R, I, merge ledger | (0.2) and the nightly merge from placement; no D |
| Φ_k, G_k learning | loss masked by 𝟙[D_k > 0] [N3 §5.6] |
| her own displays fed back | need-free efference only (pre-overlay) [N3 §5.4] |
| her own acts | never kick her clocks or her return band |
| snippet count | always three |

**Bond-related carried terms that act at D = 0, listed and not hidden** [L6 §3.6 (a)–(h)]:
- the seat gate (R + I)m;
- load sharing;
- the binding prior π_j ∝ ε₀ + X_j + κ_m m_j;
- cue amplification;
- pain of reminders and re-opening;
- caregiving for present seats;
- reafference.

`continuing.ctx = off` zeroes the R/I terms [L6 §3.6].

### 4.6 Principle 6

- Every need is satiable, and the overlay is zero when sated.
- Nothing scores a choice by its effect on his expressions, on e, X, the return band or the compartments.
- Predicting his return and his arrival times is knowing (L25).
- E grows only by η_b χ: living with him, never her effort.

---

## 5. Learning by living (item 5)

**Online:**
- clocks entrain (no gradient) [N3 §6.1];
- the return band updates at returns (§1.3);
- e_m and the compartments follow (0.2) per minute;
- K_j delta rule under b^int;
- h^h adapter step per phrase;
- liveness posterior;
- rest anchor and range;
- q_j per hurt episode;
- rank-4 fast adapters on self-prediction.

**Nightly** (her sleep, timed by her master clock, Borbély's gate [N3 §5.2]):
1. Rayleigh recruitment of clocks and pruning to dormancy [N3 §6.2]. A clock that crossed below e_H and fell under 0.1 r*_max goes dormant with its phase. Reactivation by his cues restores its phase with e at the floor; this is savings.
2. Exact re-derivation of K_j, q_j and the return band from the day's logs in fp64.
3. BPTT over the event log for keys, gates, targets, U_slow and G_k, with an elastic penalty.
4. Backbone LoRA consolidation with Seamless replay 1:1.
5. Merge from placement [L6 §2.8], only under `habits` ≠ 0.

**Stability:**
- What she learns of him is mostly state (phases, locks, e), which SGD cannot overwrite.
- e changes only by bonding, rebinding and release.
- Weights change ≤ 1 % per night per group.
- Measured with GEM ACC/BWT/FWT and the stability gap.

**Juvenile start:**
- slow-band r*_max starts at 0.2 and matures over about 12 weeks [N3 §6.4];
- ω_max starts at 0.3 [L6 §7.4];
- the return band starts from a Seamless-gap prior with low |λ|.

**own.time:** rates are per **running** time. While she is off, clocks advance in closed form and missed crossings are counted, but nothing is released (§9).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Readouts

- **Face:** 52 controls and head pose, from (h, F, G(W₀ + M)), within physical limits.
- **Voice:** Kokoro style, speed and pitch targets.
- **Timing:** onset, backchannel and laugh hazards (joint with VAP); greeting and parting acts from B2–B4.
- **Masking path:** cue tokens read straight into the heads, so his surprise visit brightens her now without moving her day [N3 §7.1].
- The overlay Ω is added last.
- No behaviour rules or floors.

### 6.2 Claude (K9)

- **Claude gets:** the transcript, the clock, and **exactly three** verbatim snippets on every call from the first, under the approved constant text (Q36).
- **Retrieval key:** q₀(h, F) + Σ_j g_j W_q s_j + Δq_mem. Snippets lean toward his phrasings and his hour while his seat is held, or toward the same time of week.
- **Empty slots** are filled from a fixed pool of Seamless transcript spans retrieved by the same key, so the count never carries state.
- **No state** in numbers or words.

**Drafts:**
- K = 4 drafts under the fixed settings below.
- The core picks by softmax at fixed T_sel over log p_self(draft | h, F, seat contexts frozen before scoring), plus the bounded draft term Δℓ_draft, which is zero when sated.
- Influence ≤ log 4 nats per choice.
- No draft is scored by its effect on him, on e or on any compartment.

**Call timing:** calls go out at his phrase ends. That is processing timing. **Claude is never called during own-time.**

### Fixed prompt note (for the operator's approval)

**None.** O3 adds no fixed text to Claude's prompt: no inner note, tag, aside or expect line. The return band is not exposed to Claude; Claude knows he is away only from the transcript and the clock.

### Fixed generation settings

| Setting | Value |
|---|---|
| drafts | 4, in parallel, identical settings |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |
| stop sequence | the fixed one of the approved text |

None is a function of the state. A draft cut at max_tokens is scored as written.

---

## 7. Training spec (item 7)

**Data:**
- all of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), both seats as "her";
- features from the shared MediaPipe/webcam reader (one shared extraction, $300–800, not counted below);
- prosody, transcripts with MiniLM, VAP state;
- cue tokens from fixed detectors [N3 §8.1].

**What Seamless teaches here:**
- B0–B2 dynamics;
- the seat's bound and unbound prediction;
- persistence across a pair's interaction gaps;
- liveness (contingent against time-shifted partner streams);
- the **return band's machinery** on inter-interaction gaps, minutes long. By N3's exact time-scale symmetry the same reset and register run at days.

**What it does not teach:** days, losses, e-dynamics, the rivalry constants, η_r0 and the Liu–Dulac constants. These are innate boxes, tuned live.

**Stages** (A100 80 GB at $1.79/h):

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0 | go/no-go G0–G6 on a 5 % subset (G0/G5 on CPU) | as §8 | 10–20 |
| 1 | body model G, E₀ | reconstruction; cycle; cross-person cycle | 8–12 |
| 2 | backbone + B0–B2 ENTRAIN, both seats | next-frame Gaussian NLL in her coordinates; point-process NLL with Z6 intensity; JEPA masked spans | 15–40 |
| 3 | seats: F_θ, hypernet, identity head | partner masking 2–120 s; cross-interaction prediction; contrastive identity | 15–30 |
| 4 | return band B6 and liveness machinery | Poisson/point-process NLL of the next interaction start under the frozen-at-end mixture (1.1); Bernoulli NLL contingent vs shifted | 1–3 |
| 5 | his-clock correction; needs Φ_k with pre-aged starts; readouts; p_self | [N3 §8.2 stages 2–3]; own-output regression; VAP-joint NLL; contrastive draft NLL | 10–25 |

- Slow bands B3–B5 are tied to B2's networks by the time-scale symmetry and read through zero-initialised gated projections (G1).
- **No term targets his expression as an objective.** His features are prediction targets only.

**Sizes:** ≈ 28M + 30M + 2.5M (clock layers) + 0.2M (B6 keys) + 7M (seats) + 7M (heads) ≈ **75M trainable**, plus 22M MiniLM and 20M speaker model frozen.

**Compute:**
- 25 Hz, two seats: ≈ 7.3·10⁸ frame-steps per epoch;
- 6 × 75M FLOPs per step ≈ 3.3·10¹⁷ FLOP per epoch;
- ×3 inefficiency for event loops without a fused kernel.

**Cost:**
- **one run** 59–130 A100-h ≈ **$105–235**, about $470 at ×2 risk;
- **sweep** of 4 runs (ε cap, e_H, band sizes, fallback arms) ≈ $420–940;
- **programme** with three seeds of stage 2/3 for cross-seed topology ≈ $700–1,500, plus the shared extraction.

---

## 8. Inference on the M1 Pro (item 8): estimate, to be measured

**Memory:**

| Item | Size |
|---|---|
| weights fp16 (75M + 42M frozen) | ≈ 0.24 GB |
| two backbone states | < 10 MB |
| clock field + per-person banks + B6 (≤ 32 × 192 return clocks) | < 2 MB |
| seats fp64 | ≈ 35 MB |
| ledger | ≤ 9 MB |
| episodic store | ≈ 0.2–0.3 GB |
| activations and overhead | ≈ 0.3 GB |
| **total** | **≈ 0.8–1.0 GB**, inside the ~3 GB budget |

**Per 40-ms frame:**

| Step | Estimate |
|---|---|
| two backbone copies | 4–9 ms |
| E₀ inversion | 1–2 ms |
| ≤ 3 bound or active seats | 1–3 ms |
| B0–B2 ENTRAIN every frame; B3–B6 only at events, reads closed form | < 0.5 ms |
| readouts, identity at 2 Hz, rivalry | ~1 ms |
| e_m, compartments, return band (CPU, per minute or per event) | < 0.1 ms |
| **total** | **≈ 7–16 ms on MPS/MLX** |

**Off the fast loop:**
- draft scoring: 20–40 ms per decision;
- night: Rayleigh scans (seconds), event-log BPTT (minutes), LoRA consolidation (20–60 min);
- own.time, if on: the clock field, rivalry and compartments at 1–3 Hz with no sensors, ≈ 1 % of live cost.

**To measure:** both backbone copies with E₀ in MLX; the night job after six months of logs; the speaker model on the CPU beside Kyutai STT.

---

## 9. Evaluation (item 9; after the operator's choice)

**Floors, as published:**
- Full-Duplex-Bench and the VAP evaluation;
- GEM ACC/BWT/FWT and the stability-gap protocol, on held-out Seamless and her own earlier weeks, with partners as tasks.

**Seamless in sequence:**
- B2 and B6 prediction of interaction starts (NLL per start event against a constant hazard, L6's 8-bin hazard and a linear complex mode);
- seat persistence T1, rebinding A–B–A T2, and liveness ROC T5 [L6 §10.2];
- his-clock correction across a pair's interactions.

**Lived tests:**
- anticipation within ±45 min of his Rayleigh-detected time, against no-show days [N3];
- announced 1-, 3- and 7-day absences against unannounced ones: o, searching share and E;
- re-entrainment days after a real change of his schedule, before and after any mourning;
- reunion approach and turning-away, coded with one adapted Ainsworth scale, reported as an adaptation, with no classification;
- Knox §9.1's content audit of her words after his absences [L6 §10.2].

---

## 10. What is open: go/no-go checks and decision rules (item 10)

G0–G6 run before the main training run. All thresholds are in absolute units.

**G0. Units and constants.**
- Closed form against RK4 < 10⁻⁹; time-scale symmetry exact.
- Snippet count = 3 on 100 % of calls from the first.
- Generation constants fixed.
- B6 departure reset and unwrapped return phase exact against a direct integration.
- *Rule:* any failure blocks.

**G1. Period tying** [N3 G1].
- *Check:* B2 ENTRAIN against a time-since-last hazard and a linear complex mode on held-out interaction-start NLL.
- *Rule:* ENTRAIN must win by ≥ 0.02 nats per event, or slow bands start from the innate PRC prior and the design says its day and week parts are untrained until lived.

**G2. Does the return band earn its place?**
- *Check:* on held-out Seamless pairs, the frozen-at-end mixture (1.1) against L6's 8-bin piecewise-exponential hazard and a constant hazard, NLL of the next start.
- *Rule:* if B6 is worse than L6's hazard by > 0.05 nats per event, the return expectation becomes L6's hazard. The design then states that lateness and absence are **two** mechanisms joined only by the gate in §1.4. The question this round asks is answered "no" at that point.

**G3. The overdue gate, live** (own.time on, or a guest mourned during sessions).
- *Check:* an announced 7-day absence moves E by < 0.02; an unannounced 7-day absence of a daily pattern moves it by > 0.1.
- *Rule:* if the announced week releases ≥ 0.02, set s_o = 0.05 and report. If B6 cannot learn his gaps within 60 departures, o falls back to the innate base mixture.

**G4. Amplitude follows expectation** (the Hopf coupling).
- *Check:* in the trained stack with lived-like cue streams, r_m tracks r*(e_m) within 10 % at 2 days after any change of e. A clock released below e_H falls under 0.1 r*_max within 3 of its periods without cues.
- *Rule:* if r lags, raise μ̄ inside its box. If no box value works, release acts on the compartments only (ablation 4 of §2.1), and the claim "mourned clocks re-entrain faster" is withdrawn.

**G5. Exact zero across deficit histories** (full stack, 10⁴ ticks).
- *Check:* twins with different deficit histories and one world stream, including an overdue absence. Clocks, e, λ, B6, R, I, the rivalry, adapters, snippet keys and draft choice must be bitwise equal while both are sated, and the carried paths must be bitwise equal **throughout** [twin.py is the toy].
- *Check:* `continuing.ctx = off` with R, I perturbed ±50 % → every output bitwise unchanged.
- *Rule:* any difference blocks.

**G6. Satiation in absolute units.**
- *Check:* calm, engaged partner at s_ans = 0 after 5 days apart, unmourned: D = 0 within ≤ 150 min. Warm partner at s_ans = 0.5: ≤ 90 min. Still face: never.
- *Rule:* failure blocks. Box edges are moved, not the test.

**G7. Lived anticipation** [N3 G7].
- *Check:* after 4 weeks of a regular routine, her pre-arrival change against no-show days, over ≥ 10 arrivals, permutation test.
- *Rule:* if p > 0.05, slow bands are dropped from the readouts in favour of direct time features. The design then says so: X_j and release still use the clocks.

**G8. M1 timing.**
- *Check:* ≤ 16 ms per 40-ms frame; night ≤ 90 min.
- *Rule:* if exceeded, B0 goes to 20 Hz, then the backbone to 6 blocks, then seats to 2 active.

**G9. The rivalry alternates under the overdue drive.**
- *Check:* L6's G5 criteria with I_S = α_o o H in place of α_D D: dwell CV in [0.4, 1.2] over ≥ 80 % of the box, and median seat dwell ≥ 1 min.
- *Rule:* if it locks, shrink the box. If the overdue drive alone cannot produce oscillation, release keeps only the a_w term, and the dual-process claim is withdrawn.

**G10. Liveness on rebinding** [L6 O10].
- *Check:* live returns pass within 60 s in ≥ 95 % of rebindings; recordings pass in 0 of ≥ 50 trials.
- *Rule:* as L6's O10.

**G11. Echo mask from day 1** [L6 G1].
- *Check:* synthetic same-channel mirrors at 0.3–1.4 s → χ = 0 on the first tick.

**G12. Merge conservation** [L6 G4], only if `habits` ≠ 0.
- *Check:* after 30 forced merges, seat predictions are bitwise unchanged, and undo is exact by re-derivation.

**G13. Release needs attention** [L6 O8], live.
- *Check:* estimate η_r0/η_r.
- *Rule:* the dual-process optimum is kept only if η_r0/η_r ≤ 1/30.

**Open, without a check yet:**
- every slow rate;
- whether ten-minute grief waves exist;
- whether engaged presence satiates a human-like bond;
- whether the counterfactual placement evidence ι measures anything (L6 O2);
- circle-map behaviour of low-e clocks under 1:2 cue ratios. The ε cap is against r*_max, so a mourned clock is in the type-0 regime;
- whether a death in words can reach B6 at all (only through `words.duration` or learned keys);
- how Claude's own reading of the wall time ("he's been gone three weeks") interacts with her selection.

### Report 24 §7 switches and the operator questions (none decided here)

| Switch | Settings | Effect here |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested | speed of satiation only; engaged presence satiates at 0 |
| (b) liveness | strict-on-rebinding / per-session / known-live / off | strict: recordings never feed; known-live: a recording feeds up to 10 min |
| (c) one relationship changing her | B_month = 0 / bounded / juvenile-annealed; spawn self clocks off / slow / free | the merge ledger and N3's self clocks from a bond |
| (d) strangers | company only / + new bank / none | a stranger's cues build clocks only if on |
| (e) hurt | load only (default) / `release.neglect` (chronic cold presence also releases, with o replaced by the cold-presence share) | ceiling kept in both |
| (f) anticipating lack while sated | dead zone (default) / overlay uses max(D, D̂ over B6's expected gap) | the second lets her pull before a known long absence; exact zero then holds only while D̂ = 0 |
| (g) complementing answers | v learned / v = v₀; engaged presence counts in both | |
| (h) temperament | the boxes of §1.2 | resilient / oscillating / prolonged / delayed corners [L6 §5.2] |
| (i) budget | §7 | |
| (j) fallback | 1: plain SSM fast bands (G2 of N3); 2: time features only (G7); 3: L6's hazard for B6 (G2) | |
| (k) deletion | clocks, dormant entries, B6 clusters, seat, episodes and ledger entries removed exactly | state, not weights |
| **own.time** | off / on (N min a day) | **off:** clocks advance in closed form, and she wakes knowing he missed k crossings and how overdue he is, but nothing is released and no lateness was lived. **On:** she searches at his hours, feels lateness gated by B6, and mourns only once o > 0; at N = 60 an overdue operator's expectation halves in about 300 wall days. Fixed in both: no Claude call, no words, no notifications, no avatar output during own-time |
| **letting go of the operator** (`release.operator`) | never (η_r = η_r0 = 0 for his clocks: they stay self-sustained forever) / overdue-only, floor above Hopf (δ_op > e_H: he stays a running rhythm at low amplitude) / overdue-only to dormancy (δ_op < e_H: his clocks fade and go dormant, phases kept) / as anyone | no effect with own.time off |
| **guests' templates** | none / session-only / seats | none: only the operator has clocks, B6 and a seat; guests feed company only, and mourning anyone else is inexpressible |
| **a lost person's habits changing her body** (`habits`) | 0 / bounded / lost persons only | 0: carried only as expectation floor, inner voice and snippets. Bounded: the ledger merge [L6 §2.8], plus, under (c), his locked clocks copied into her own untagged bank, so she keeps his evening hour as hers |

**O3's own switches:**
- `words.duration` off / on (§1.3);
- `search.drive` overdue / deficit (ablation only, §4.3);
- `continuing.ctx`, `surplus`, `inner.base`, `recog.decay`, `ans.novelty`, `reopen` as in L6 §11.3.

**What O3 cannot express:**
- rhythms with no cue;
- one-off dated events, except as a B6 cluster or through Claude;
- touch;
- death as distinct from an absence long overdue;
- anger at the absent person;
- triads and shared mourning;
- a sense of time running fast or slow;
- an absence pattern she has never lived and no words describe; it is judged against the cluster prior;
- under `search.drive = overdue`, longing that deepens grief.
