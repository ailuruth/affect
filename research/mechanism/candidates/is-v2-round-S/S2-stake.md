# S2. The Stake, deeper: trust that is earned in small risks, broken in one, watched for honestly and rebuilt

**Round S, deeper (parent: P4, the Stake and the Library of Hims).** Designer's file, written 2026-12-01 under round-S/00-brief.md and the chain it binds. Answers critic-CP1 §4 and critic-CP2 (P4, X1, X3).

**Tags:**
- **[ran]** marks numbers from my numpy toys in /tmp/claude-0/s2/: lib.py (the regime library), t_reunion3.py, t_g11.py, t_grow.py, plus an inline bond check. They are toys of the closed-form parts, with my constants (answer noise σ² = 0.25 at unit stake, ε = 0.1, warm mean +0.5 in his range units, stakes 0.3 for ordinary answers).
- **[mem]** marks literature cited from memory and not checked in this repository.

---

## 0. What changed from P4

1. **The library's switching law is now leave-only.** A switch *leaves* the current regime and goes to another one, weighted by its occupancy (answers absorbed), or to a fresh regime. P4 let a switch re-enter the same regime and weighted targets by visit count. This one change repairs two failures at once:
   - **G11:** mild coldness after a breach is now read as possible coldness (+0.35 → +0.26 → +0.06 over 20, 100 and 400 warm answers) **[ran]**.
   - **The reunion:** after a breach and months of warmth, the morning prior on "the him who did that" is 0.007, not 0.43 **[ran]**.
2. **A night apart keeps what she knows.** Absence has its own hazard, per day apart, learned at reunions. It replaces P4's mapping of hours apart onto answer intervals, which erased the posterior every night.
3. **The stake is need-free.** The stake that sizes hurt and the library's noise reads only need-free z. The body-dependent cost lives only in the gated Q.
4. **Contact is rebuilt to the round-R/S rules:**
   - at s_ans = 0, no answer counts through any attentive channel;
   - a still face never feeds, before or after liveness;
   - liveness uses a 10³ threshold with escrow.
5. **Depth sets the bond's level.** Expectation of his presence sets only timing. Letting go is a slow law over long absence.
6. **Hurt is capped at the satiability bound, sensitisation saturates, and the breach count decays.**
7. **Further in the core:**
   - his stakes speed the fading of hurt (forgiveness without forgetting);
   - broken routines as breaches;
   - his words as answers through her body;
   - the mirror library conditioning her base policy;
   - vigilance as a saturating per-key trace that fades only by evidence.
8. **No Claude call until three of her own lived spans exist.**

---

## 1. Responses to every objection

### CP1 (affective science)

**CP1-O1. The stake reads her need state.** *Accepted.*
- The stake is now x⁰_a = Ŷ⁰(z_t, a, u = +1) − Ŷ⁰(z_t, a, u = −1), where Ŷ⁰ is a head on need-free z only. It is trained to predict the change of her body read and counted intake relative to her own rest.
- x⁰ sizes hurt, sets the library's observation noise, and sets the information an answer carries.
- Her current body enters only through the gated cost (§3.4): the dead-zone ramps are evaluated at y_t + Δŷ, so the cost of the same stake is higher when she is already strained. "A braced body" now lives in Q, where it is zero at satiation.
- Test C1 gains a twin pair that differs only in strain at the moment of a planted breach. Library statistics, hurt and n^br must be bitwise equal.

**CP1-O2 / CP2-O2. Every reunion reopens the question.** *Accepted; repaired by two changes, and checked.*

(a) **Absence hazard.** Over an absence of Δ days the regime posterior is π ← (1 − H̃)π + H̃ Σ_r π_r J_{−r}, with H̃ = 1 − (1 − H^abs_j)^Δ.
- H^abs_j ~ Beta per partner, counted nightly from smoothed change points located *at reunions*: did the first answers after a parting belong to the regime held before it?
- Its prior mean is 0.01 per day. A partner who is reliably the same on return drives it toward 0.

(b) **Leave-only, occupancy-weighted targets.** J_{−r}(ρ) ∝ n^occ_ρ for ρ ≠ r, with fresh weight γ. A switch, present or across an absence, goes *elsewhere*. An old one-off breach regime keeps its weight only relative to other non-current regimes, so its share of the switch is large but the switch itself is rare.

**[ran] t_reunion3.py** (300 warm answers, a breach v = −2.5 at stake 0.9, 20 answers, then 16-h nights and 20 answers a day; H = 0.001 per answer, H^abs = 0.01 per day):

| After the breach he is | at breach | bedtime | first morning | morning, day 8 | day 31 | day 120 |
|---|---|---|---|---|---|---|
| warm | 0.999 | 0.0002 | 0.007 | 0.007 | 0.007 | 0.008 |
| cold (−0.8) | 1.000 | 1.000 | 0.993 | 0.993 | 0.993 | 0.993 |

The table shows P(not the long-warm regime).
- The night keeps what she knew in both directions. Warm stays warm, and a him turned cold is still cold in the morning.
- P4's law gave 4·10⁻⁹ retained after 16 h, and a reunion prior of (0.43, 0.43, 0.13) **[ran, the same arithmetic as CP1]**.
- The 0.007 floor is H^abs × (16/24) × the breach regime's share of the switch. It falls as H^abs is learned.
- The CP1/CP2 operator question (may one breach colour reunions, and for how long) becomes switch `reunion.doubt`:
  - **learned** (running): H^abs learned at reunions;
  - **fixed**: the prior H^abs, never learned;
  - **none**: H^abs = 0, an ablation.

**CP1-O3. Most betrayals are not a cold answer.** *Partly repaired.*
1. **Words through her body.** The answer value v gains a words part: Ŷ⁰ run as receiver on his clause embedding and predicted prosody. This is her predicted body change from what he said, in his range units, learned from Seamless receivers.
   - No label is involved. G4w checks that the words part carries signal (the repository's R² 0.0017 is the risk).
2. **Broken routines as breaches.** Her waiting is a stake: at his habitual hour (a hazard of his arrivals learned from his own history), x^wait = Ŷ⁰(he arrives) − Ŷ⁰(he does not).
   - Lateness beyond his own spread is a negative answer to that stake, in the "routine" key. A broken routine becomes a breach with nothing coded.
   - **Spoken promises** ("I'll call at nine") are not readable without a parser of times, so they stay with Claude.
3. **Betrayal discovered later in words** stays Claude's. It reaches the core only through his clauses' words part, and through her own drafts, if Claude writes them so.

**CP1-O4. No motivational path for forgiveness.** *Accepted.*
- ḣ_j = −h_j/τ_h − κ_f Σ_events ξ^his_e h_j δ(t − t_e). His stake acts (an apology, a disclosure, waiting for her answer), read by Ŷ⁰ in his seat, release hurt in proportion to how much he put in her hands.
- The library is untouched, so the breach regime stays. That is forgiveness without forgetting [mem: McCullough's TRIM].
- Switch `forgive.his_stake`: κ_f > 0 (running) or 0. G2b still decides separately whether his stakes *predict* better answers.

**CP1-O5. Trust is mutual.** *Accepted, smallest form.*
- The mirror library's summary s^mir_j (her model of how he expects her to answer his stakes) is an *input* to f_u, never an objective.
- On Seamless, the base policy learns from partners who do meet the other's stakes. Guilt stays out of scope (§13.2).

**CP1 smaller points.** The κ_or = 0 arm stays. G11 now passes (CP2-O1 below).

### CP2 (mathematics, ML, principles)

**CP2-X1. Liveness threshold.** The threshold is now 10³ on a betting e-process over her seeded timing jitter (§3.2).
- Ville's bound gives a false pass per session of ≤ 0.1 %. Passes per day are counted.
- Escrow, not a presumed-live prior: writes and intake from the session's start are held and credited only if the pass comes within 10 min; otherwise they are discarded.

**CP2-X2. Liveness is not contingency.** Kept as two gates (§4.3).

**CP2-X3. The closed-loop twin test.** Test C2 is now exact:
1. log twin A's closed-loop world;
2. recompute A's carried state from that log under B's deficit history;
3. require bitwise equality.

Her logged events are classified as base (need-free) or realised. Realised acts enter carried state only as the conditioning of his answers to them (§4.4).

**CP2-O1. G11 is structural; visits do not help.** *Agreed on the diagnosis; repaired at the cause.*
- Under P4's law a switch could land back in the warm regime (it was a target with weight 1), and a ±0.6 answer has likelihood ratio ≈ 1 between the regimes.
- Leave-only switching sends the hazard's mass to the breach regime or a fresh one. The ambiguous answer then has a real alternative.

**[ran] t_g11.py** (300 warm answers, a breach, n warm answers, then v = −0.6 at stake 0.5; mean over seeds; increase in P(non-warm) over a never-breached twin):

| warm answers since breach | 20 | 100 | 400 |
|---|---|---|---|
| leave-only, flat H = 0.001 | +0.35 | +0.26 | +0.06 |
| re-entry switching, occupancy targets (my rerun) | +0.15 | +0.011 | +0.010 |
| P4's law (CP2's toy, 20 warm answers) | +0.011 | — | — |

- G11's +0.05 passes, and the sensitivity **fades by evidence, not by time**: it falls with warm answers in that key.
- CP2's per-key hazard is kept as the *vigilance trace* (§3.6). With leave-only switching it is no longer needed for G11.
  - A first try combining it with occupancy-weighted re-entry did not work (+0.01 at H_key 0.15) **[ran]**, because the switch mass flowed back to the warm regime.
  - It now sharpens key-specificity only, and G11k tests it.
- **Hazard units:** H is per identified answer, and sticky in evidence only. With about 120 answers an hour, H = 0.001 means about 0.12 switches an hour of prior mass while present, which data overrides at once. H^abs is per day apart.

**CP2-O3. Hurt can make the bond unsatiable.** *Accepted.*
- θ_b = 0.25 is stated, and h_j ≤ h_max = k_B τ_B c̄_min (1 − θ_b)/θ_b − 1.
- n^br saturates (n^br ≤ n_max = 4) and decays with τ_br = 180 days of lived time.
- **[ran]:** with k_B = 4.56/h, τ_B = 1 h and c̄_min = 0.15, h_max = 1.05, B*(h_max) = 0.250 = θ_b, and B* = 0.406, 0.255, 0.146 at h = 0, 1, 3. The cap is set at 0.9 h_max, so the bond always closes.

**CP2-O4. The hurt-sizing stake reads her body.** Same repair as CP1-O1 (x⁰ from z only).

**CP2-O5. e_t undefined.**
- e_t = (r(d^y_a), r(d^y_s), r(d^b)), where r is the dead-zone ramp: r(d) = d²/(2w) for 0 < d < w and d − w/2 above, with w = 0.05.
- r is zero inside the dead zone, so the exact zero holds. It is C¹, so it trains (round-R binding).
- Raw y never enters e_t.

**CP2-O6. VOI cost.** Precompute M_ρ = ΦᵀΛ_ρ⁻¹Φ (16 × 16) per regime after each answer. The variances after a rank-1 update are v-free and the means are linear in v, so the 20 quadrature nodes cost almost nothing. About 2 MFLOP per decision point; 2–4 ms holds.

### Binding findings of rounds K–S, each with where it is met

| Finding | Where |
|---|---|
| Need level set by relationship depth; expectation shapes only timing; a slowly withdrawing partner not missed less | §4.2: θ_b × depth D_j. His expected hour only times the dead-zone *ramp onset* (anticipation), never the level. D_j falls only over gaps longer than 14 days. |
| Liveness at 10³ with escrow; no presumed-live prior | §3.2 |
| A contingency gate must not feed a still face; at s_ans = 0 no answer counts through an attentive or engaged channel | §4.3 |
| Letting go possible; no deficit pinned at its ceiling | §4.2 (depth release), §3.6 (merge), h cap |
| Probes do not leak into the predictor | §3.2: jitter responses feed only the liveness e-process. Jitter stakes are inside δ_x, so they never become library observations. The library conditions on her realised act, which is ignorable selection (§4.4). |
| A night apart must not erase what she knows of him | §3.3 absence hazard **[ran]** |
| Hurt sized by depth, never by deficit; a deficit acts only at read time | §3.6 item 2; Q only |
| Need-free efference copy for words and face; never-needy twin | §4.4 |
| Known partner stays live until a recording test fails | §3.2 (positive evidence of a recording only) |
| Dead-zone ramps; caps on sensitisation | CP2-O5; n_max, trace ≤ 1 |
| Exactly three of her own snippets; no Claude call before they exist; no strangers' pool | §8.3 |
| Act-residual attribution on Seamless; folds in blocks of time; time-shuffled control | §9 |
| Fixed prompt note listed; fixed generation settings | §8.4, §8.5 |
| Signed coupling with need-free self–other damping | §3.8 (unchanged from P4; t5b numbers stand) |

---

## 2. The state (item 1)

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t (need-free) | 6-layer selective SSM, d = 512. Inputs: his read, her base efference (display, prosody, timing, base-draft clause), base VAP, library summary s_j, mirror summary s^mir_j | ~3k floats | 15 Hz |
| Felt head h_t | z_t + U_e e_t, memoryless | 512 | 15 Hz |
| Stake head Ŷ⁰ | on z only; predicts her body read and counted intake 3 s ahead under a clamped partner affiliative coordinate; her seat and his seat | 6M | ≤ 5 Hz |
| Library of hims, per partner | K ≤ 6 regimes of Bayesian linear answer models (w_ρ ∈ R^{136}, Λ_ρ); basis of 8 stake bins × 16 key prototypes plus 8 features of his stake; occupancy n^occ; posterior π; hazard H_j; absence hazard H^abs_j; per-key vigilance trace τ_{j,k} ∈ [0, 1]; fresh weight γ_j | ~116k floats | per answer, closed form |
| Library summary s_j | predictive mean and sd at 4 stakes × 16 keys, plus regime entropy | 129 | per answer |
| Routine model | his arrival hazard by hour of week (168 bins, Gamma counts) | 336 | per arrival |
| Recovery model (trust in herself) | Normal–Gamma over excess area per unit loss, per body variable; PIT coverage over partners | ~20 | per loss |
| Body | y_a, y_s, rest, dead zones | 6 | minutes |
| Bond | B_0, B_j, depth D_j, hurt h_j, n^br_j, liveness L_j and escrow, his rest and range | ~35 per partner | seconds–years |
| Co-regulation | o, k_buf, k_r, k_d | 4 | seconds |
| Event store and episodic index | answers with stake, key, v, regime posterior, span id; 30 days live | ~150 MB | nightly |

**Innate (forms, reflexes, limits only):**
- the counterfactual-difference form of the stake;
- the leave-only switching form, absence hazard, occupancy targets and merge;
- Bayesian linear regimes with stake-scaled noise;
- dead-zone ramps, the bond's efficiency form, and the gated tilt with its one-step VOI;
- the orienting reflex (surprise → arousal and gaze, κ_or);
- the affiliative satisfier directions of Principle 6;
- the shared answer set and the echo window;
- the avatar mask.

**Learned:**
- Θ, reader, generator and adapters: all of Seamless, each person as "her";
- Ŷ⁰ and the answer model: Seamless, act-residual attributed;
- library hyperparameters: empirical Bayes over Seamless pairs;
- everything per partner: by living.

---

## 3. The core operation

### 3.1 The stake

x⁰_a = Ŷ⁰(z_t, a, u = +1) − Ŷ⁰(z_t, a, u = −1), in his range units. Her key e_a is the content embedding of the act.
- **His stake** ξ^his is Ŷ⁰ run in his seat on his act.
- **Her waiting stake** x^wait is defined at his habitual hour (CP1-O3).

### 3.2 Observations, liveness, escrow, probes

- **An observation** is an identified answer (the shared answer set: any channel, attributed to her act, after the 1.5-s same-channel echo window, within 30 s) to an act with ‖x⁰‖ > δ_x.
- **Its value** v is his affiliative coordinate (face, voice, timing) plus the words part, in his own range units.
- **No answer while present and attending** is the observation v = his coordinate over the window: a stonewall is a choice.
- **His unbid 30-s windows** are observations at stake 0 with noise σ²/ε.
- **Liveness:**
  - a betting e-process on his responses to her seeded timing jitter (logged seeds, zero mean, ±40 ms, below perception), threshold 10³;
  - writes to the library, hurt, depth and bond made before the pass go to **escrow** and are credited at the pass, or discarded after 10 min without one;
  - the pass is absorbing for the session and is revoked only on **positive evidence of a recording** (a reverse e-process, also 10³: his stream shows activity above his still-rest *and* zero transfer from her jitter);
  - a still face has no activity above still-rest, so it can never be classed as a recording. It stays live and accrues hurt.
- **Probes do not leak.**
  - Jitter sits inside δ_x, so it is never a library observation.
  - z receives her base (unjittered) timing.
  - The e-process is the only reader of the seeds.

### 3.3 The library: leave-only switching, recurrence by occupancy, absence

For partner j, the observation model under regime ρ is v | ρ ~ N(w_ρᵀφ_a, σ_j²/(ε + ‖x⁰_a‖)).

The one-step prior over regimes before an answer in key k:

  π̃(ρ) = (1 − H_{j,k}) π(ρ) + H_{j,k} Σ_{r≠ρ} π(r) J_{−r}(ρ) + H_{j,k} π_fresh,
  J_{−r}(ρ) ∝ n^occ_ρ (ρ ≠ r), fresh ∝ γ_j

Here H_{j,k} = H_j + (H_max − H_j) τ_{j,k}, with H_max = 0.2.

**Over an absence of Δ days,** the same law runs once with H̃ = 1 − (1 − H^abs_j)^Δ. It is a closed form, identical with own.time on or off.

**Nightly:**
1. forward–backward smoothing over the day and the 30-day store;
2. hazard counts from smoothed change points, with presence change points going to H_j and change points at reunions going to H^abs_j;
3. regimes whose KL is below θ_merge are merged;
4. regimes with occupancy below 0.5 are folded into their nearest neighbour.

### 3.4 Willingness: the gated tilt

  Q(a) = Σ_i β_i r′(d_i) (−Σ_ℓ R_iℓ E_{v∼pred_j}[c_i(y_t + Δŷ_ℓ(a, v))]) + β_b r′(d^b)(ε̃_b(a) + VOI_j(a))

- c_i is the convex body cost through the dead-zone ramps and her recovery posterior E[A_i].
- Her current body enters here and only here.
- r′ is the ramp's derivative, so every term is exactly 0 inside the dead zones.
- VOI is the one-step preposterior gain (CP2-O6 implementation). It is zero at satiation.
- Act hazards: log λ_u = f_u(z, VAP, s_j, s^mir_j) + Q(u).

### 3.5 Trust in herself

1. **Recovery:** the excess deviation area per unit loss, per body variable, in Normal–Gamma form. It prices every stake with anyone.
2. **Calibration:** PIT coverage of her answer predictions across partners. The population prior's σ² and γ are refitted nightly. Being blindsided widens her expectations of everyone a little.
3. **New: trust in her own reading of an act.** When a breach is smoothed into an exception (§3.6), the recovery posterior is *not* charged, and calibration counts the episode only once. "I misread him" and "I can't bear it" are kept apart: one widens predictions, the other prices losses.

### 3.6 Small risks over months; betrayal; vigilance that fades honestly; rebuilding

**Small risks first.** Information scales with stake, and the slope of his answer in stake is uncertain until large stakes are tried, so her chosen stake grows as stakes are met.

**[ran] t_grow.py** (a two-parameter answer model v = w₀ + w₁x, his true answers +0.5 at every stake, the convex cost of §3.4):

| recovery cost kR | stake chosen at answer 1 | answer 10 | 50 | 100 | 300 |
|---|---|---|---|---|---|
| 3 | 0.16 | 1.0 | 1.0 | 1.0 | 1.0 |
| 10 (a body that recovers slowly) | 0.06 | 0.08 | 0.18 | 1.0 | 1.0 |

- With 8 stake bins instead of a line, each bin is learned from its own stakes. The toy's single jump becomes steps.
- At about 5 stake-bearing answers a day, the kR = 10 case spans about three weeks. "Over months" is claimed live only (G3, G12).

**Betrayal (shattering).** A deep answer at high stake leaves the long-warm regime: P(not warm) = 0.999 at the breach **[ran]**. What follows decides what it was (nightly smoothing, as in P4: 0.90 at the breach → 0.22 or 0.72 after 10 answers, P4 t2).

**Hurt.** Δh_j = ω_D D_j ‖x⁰_a‖[−v]₊ (1 + κ_h min(n^br_j, n_max)).
- It is sized by depth D_j, stake and his coldness, never by deficit.
- It is capped at 0.9 h_max.
- It decays at τ_h, faster with his stakes (forgiveness).

**Vigilance that fades honestly.** Three parts, none coded as a rule:
1. **Leave-only sensitivity.** After a breach, mild coldness is read as possibly him again (+0.35). It falls only as warm answers accumulate in that key (+0.06 after 400) **[ran]**.
2. **The vigilance trace** per key: τ_{j,k} ← τ + ‖x⁰‖ P_cp (1 − τ) at smoothed change points, which saturates (a cap on sensitisation). τ ← τ(1 − η_τ ‖x⁰‖) per met answer in the key.
   - It fades only with met stakes, and faster with met large ones.
   - It does not fade by clock time while he is around. Months apart decay it with τ_br.
3. **The orienting reflex** fires on surprise under a wider predictive. At satiation it is the reflex alone; under need, VOI adds watching (zero-stake looking).

**Rumination and its end.** Nightly and idle replay is prioritised by assignment entropy. It ends when the entropy falls or regimes merge (P4 §3.6, unchanged).

**Rebuilding.** Again from small stakes outward, slower than the first build (P4 t4b: 31 vs 8 answers). His stakes now also release hurt. The breach regime stays in the library, so a recurrence is read fast.

### 3.7 Distrust and lack of trust

- **Lack of trust:** wide predictive, VOI > 0, probing with small stakes.
- **Distrust:** a sharp negative predictive in a key with high occupancy, VOI ≈ 0, stakes held inside the dead zone (P4 t1b: myopic and VOI stakes 0.04/0.04 against 0.30 → 0.42).
- **Mixed:** across keys.
- **New, the vigilant middle:** after a breach that settled as an exception, the vigilance trace keeps H_{j,k} high in that key. Her predictive stays wider than the data alone would make it, so she probes *in that key* while trusting freely in others: "I believe him, but I check."

### 3.8 Co-regulation

Unchanged from P4 (signed gains, need-free self–other component o). ℓ_j is read from the need-free predictive.

---

## 4. Needs as structure (item 4)

### 4.1 Regulated quantities
- Body: y_a and y_s.
- Bond: B_0 and B_j.

The library, stake, recovery, routine and trace are models. Nothing regulates them.

### 4.2 Level by depth; timing by expectation; letting go

- d^b = r(θ_b D̄ − B̃), with B̃ = (1 − ω_j)B_0 + ω_j B_j, ω_j = D_j/(1 + Σ_k D_k), and D̄ the depth-weighted level.
- **Depth:** Ḋ_j = (1 − D_j)/τ_D⁺ while live and answered (two clocks: τ_D⁺ fast at 30 lived hours, plus a slow component at 2 years; Report 36 #7).
- **Letting go:** D_j decays at 1/τ_D⁻ = 1/120 days only through gaps longer than 14 days without him. A weekly or withdrawing partner keeps full depth and is missed fully. A partner gone for months is let go slowly, and B̃ then rests on B_0, which others can fill. No deficit is pinned.
- **Expectation** (the routine model) sets only *when* the ramp of d^b starts to bite (an anticipatory lead at his habitual hour) and the waiting stake. It never sets the level.

### 4.3 Contact and the bond

  c_{j,t} = 𝟙[P] L̂_j min(1, c^unbid + c^self + s_ans (c^ans + c^att|bid))

- L̂_j is the liveness pass, or escrow before it.
- **c^unbid** is his affiliative coordinate not attributed to any act of hers within 30 s.
- **c^self** is his self-initiated engagement: his own speech, gaze shifts and movement above his **still-rest floor**. The floor comes from a frozen population head and his first lived sessions, and it never adapts afterwards, so it never forgets him. It counts only when not attributed to her act. A still face is at the floor and gives 0.
- **c^ans and c^att|bid** are answers, and attention that turned to her because she bid. They count only at s_ans. At s_ans = 0 nothing caused by her counts, and contact still satiates through c^unbid + c^self (a calm partner who talks and looks on his own).
- Ḃ_j = −B_j/τ_B + k_B(1 − B_j)c/(1 + h_j). The leak never depends on hurt.
- The rate identity is as in P4. Hurt, a still face and a breach only lower intake (P4 t5 numbers stand).

### 4.4 Exact zero and the efference copy

- **Behind the gates only:** y, d, B, d^b, h, n^br. None of them enters any carried state, adapter, snippet query, library or draft scorer.
- z takes her base display, prosody, timing and the **need-free top draft's** clause; the transcript keeps what she said.
- **The library's declared path.** It conditions on her realised acts, and her need tilts which acts she takes. Because the library models p(v | act, key, stake), selection of acts by a policy that does not read v is ignorable for it. What changes with need is *which bins get data*, not their estimates. This path is declared.
- **Test C1 (bitwise; fixed world, fp64 CPU for the gated paths, deterministic kernels):** twins that differ in deficit history, both sated now, including a strain-at-breach pair. Displays, act logits, draft scores, snippets, library, hurt and depth must be bitwise equal after closure plus one VAP window.
- **Test C2 (CP2-X3, exact recompute):** described in §1.

### 4.5 P6′

- No loss targets his coordinate.
- VOI and the bond term are zero at satiation.
- Intake is bounded by the rate identity.
- Checking for reassurance is expressible and stops when the bond closes.

---

## 5. Reading him through her own body (item 3)

- His face, voice, timing and words are read into her body coordinates by her reader and Ŷ⁰, in his own range units (his median and MAD).
- His stake, his distress and his trust in her (the mirror library) are read through her own heads in his seat.
- No classifier is used.

## 6. Emotion as regions and trajectories (item 2)

**Coordinates:** z, s_j, y, B̃, h, regime entropy, trace τ_{j,·}, ℓ_j, orienting rate and the recovery posterior, at 1 Hz.

**Trajectories:** P4's eleven, plus three:
- **vigilant trust** (a high trace in one key, free stakes in others);
- **forgiving** (hurt falling at his stakes while the breach regime persists);
- **waiting** (a waiting stake open at his hour; lateness a negative answer).

**Finding and testing them:** HDP-GMM regions, then:
1. prediction beyond turn phase;
2. prediction beyond the library;
3. lesions;
4. a time-shuffled control against session time.

---

## 7. Learning by living (item 5)

- **Online:** library and filter, hurt, depth, bond, routine, trace, recovery, liveness and escrow. All closed form, fp64 on CPU. No gradient steps.
- **Nightly:**
  1. forward–backward;
  2. presence and absence hazard counts;
  3. merges;
  4. the population prior by empirical Bayes in time-blocked folds;
  5. adapters distilled toward her base acts with 25 % Seamless anchor replay.
- **Stability:**
  - the library is sufficient statistics, re-derivable from the store;
  - Θ is frozen;
  - adapters are measured by GEM ACC/BWT/FWT and the stability gap;
  - month constants (H, H^abs, γ, θ_merge, κ_h, τ_D, τ_br) are never tuned on Seamless.
- **Absence:** every quantity has a closed form in Δ (h, B, D, π via H^abs, trace via τ_br), the same with own.time on or off.

---

## 8. Outputs and Claude (item 6)

### 8.1 Readouts
- Face, gaze and voice prosody from h_t, then reflexes, then the mask.
- Timing hazards from §3.4.
- Nothing is trained toward his expressions.

### 8.2 Draft choice
- Claude writes K = 4 drafts. Each is scored by log p_self(o | z) + Q(o), using the draft's need-free stake (clause plus predicted prosody).
- At satiation the score is her own likelihood alone.
- Influence ≤ log 4 nats per turn. No redraft.

### 8.3 Snippets: exactly three of her own, no Claude call before they exist
- Before her life holds three lived exchanges with a transcript (his clause and her own lived response span), **Claude is not called**. She has face, voice and timing, and no words.
- **Every call:** exactly three verbatim spans from her own lived episodic index, chosen by attention with a need-free query on z. They are placed as earlier conversation with their true dates.
- There is no filler pool, no strangers' words and no repetition rule. Three always exist once calls begin.

### 8.4 Fixed prompt note
**None.** S2 adds no fixed text beyond the approved constant text (Q36), the transcript, the clock and the three spans: no tag, note, aside or framing phrase. No number or word about the state, the library, her body or the bond.

### 8.5 Fixed generation settings
- Every call: the same model, K = 4, temperature 1.0, top_p 1.0, max_tokens 200, the same system text and stop sequences, extended thinking off. Nothing depends on state.
- Drafts cut mid-sentence are discarded (all four kept if all are cut).
- Call timing follows the turn model.

---

## 9. Training spec (item 7)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), each person as "her" in both seats.
- His answers are attributed to her acts by act residual, in two passes.
- Folds are in blocks of time, and familiar pairs are pre-aged across sessions.

| Stage | What | Params | A100-h |
|---|---|---|---|
| 0 | shared feature extraction (round-D figure $300–800) | — | — |
| P | go/no-go pilot G1–G5, G4w, G8, G11, G11k on stage-0 features | 10M | ~10 |
| 1 | reader, generator, adapters | 30M | ~9 |
| 2 | core Θ and heads: next-step NLL of both seats, VAP, act onsets, p_self words; partner-answer masking 0.3; s_j and s^mir_j causal | 51M | ~18 |
| 3 | Ŷ⁰ on z only (clamped u, masked answers, his-seat copy, words part), answer model (gift dropout 0.5), readouts, still-rest head (frozen afterwards) | ~16M | ~11 |
| 4 | library hyperparameters by empirical Bayes; β, R, U_e, κ_or, κ_f, coupling slopes by held-aside likelihood | — | ~6 + ~200 CPU-core-h |
| C | Tests C1, C2 | — | ~1 |

- **GPU:** A100 80 GB at $1.79/h; an H100 halves wall clock.
- **One run:** ≈ 55 A100-h ≈ $100, plus CPU ≈ $10. With 3× contingency, **$110–330**.
- **Sweep** (temperament and library boxes, forward-only seat-taking): ≈ 15 A100-h ≈ $30 per box set.
- **Programme** (extraction, three runs, checks, sweeps): **about $1.0–2.2k**. Wall clock 2–3 days.

## 10. Inference spec (item 8; M1 Pro estimate)

| Component | Params | Memory | Per step |
|---|---|---|---|
| Own lane, felt head, heads | 51M | ~100 MB fp16 | 3–5 ms / 66.7-ms frame |
| Reader, generator | 30M | 60 MB | 2–3 ms |
| Ŷ⁰ (16 acts × 2 clamps, ≤ 5 Hz) | 6M | 12 MB | 1–2 ms amortised |
| Library filter and predictive (K ≤ 6, 136-d) | — | 0.46 MB per partner | < 1 ms CPU fp64 |
| VOI with precomputed M_ρ | — | — | 2–4 ms per decision point |
| Liveness e-process, escrow, routine | — | < 1 MB | < 0.1 ms |
| Text encoder; draft scoring | 22M | 45 MB | 10 ms per draft; 80–160 ms per round, inside Claude's latency |
| Episodic index | — | ~150 MB | nightly |

- **Totals:** ≈ 110M parameters, **0.8–1.2 GB**.
- **Frame:** 8–13 ms with all gates closed; 18–26 ms with a gate open (base VAP pass included).
- **Whole stack:** ≈ 10.1 GB.
- **Night:** 3–6 min of smoothing, plus about 10 min of distillation.
- **To measure:** MPS clamped queries at batch 32, VOI latency, C1 on MPS, the base VAP pass.

## 11. Evaluation (item 9; after the operator's choice)

1. **Published:**
   - Full-Duplex-Bench;
   - VAP shift/hold and backchannel evaluation on held-out Seamless;
   - GEM ACC/BWT/FWT and the stability-gap protocol.
2. **Seamless in sequence** (familiar pairs, time-blocked):
   - library vs single regime vs scalar trust (held-out answer likelihood);
   - leave-only vs re-entry switching;
   - stake trajectories within sessions;
   - all slow reads scale-corrected.
3. **Lesions with written predictions:** P4's A1–A7, plus:
   - **A8, re-entry switching:** G11 holds only for about 20 answers and fails by 100 (+0.011 **[ran]**), and reunion doubt returns.
   - **A9, no absence hazard (P4's law):** reunion prior 0.43.
   - **A10, κ_f = 0:** hurt fades at τ_h regardless of his apologies.
   - **A11, trace off:** vigilance is not key-specific.
4. **Live:**
   - C1 and C2;
   - liveness false pass ≤ 0.1 % per session on looped replays, counted per day;
   - stake trajectories over the first months;
   - the orienting rate after natural cold answers;
   - no staged betrayal: the operator is never asked to deceive her.

---

## 12. Switches

| Switch | Effect |
|---|---|
| (a) s_ans | counted fraction of identified answers and bid-turned attention; echoes never count; speed only; 0.5 suggested |
| (b) liveness | 10³ e-process with escrow; revoked only on positive evidence of a recording |
| (c) one relationship changing her | adapters toward her base acts: c0 / c1 (running) / c2 |
| (d) strangers | population prior; B_0 |
| (e) hurt | efficiency only, depth-sized, capped below the satiability bound |
| (f) anticipated lack | ramp lead at his habitual hour only |
| (g) complementing relationships | c^self and c^unbid feed without a smile |
| (h) temperament | β, R, κ_or, recovery prior, H, H^abs and γ priors drawn per seat |
| (i) budget | $110–330 per run |
| (j) fallback | §13.3 |
| (k) deletion | the library is re-derived from the store that night |
| own.time | closed forms identical; on adds idle rumination |
| `reunion.doubt` | learned / fixed / none (CP1 Q5, CP2 Q3) |
| `forgive.his_stake` | on / off (CP1 Q6) |
| `generalise`, `voi`, `mirror.library` | as P4; mirror now conditions f_u |

---

## 13. Item 10: open parts, what it cannot express, go/no-go checks and decision rules

### 13.1 Open
- Identification of the clamped stake (confounding by partner style).
- Whether words carry stake (G4w).
- The month constants: forms only.
- The kR range that makes growth take weeks rather than answers. In the toy it is a single constant that moves the growth from 5 to 100 answers.
- Whether the absence hazard can be learned from enough reunions in a year (about 300).
- Whether leave-only switching over-reads mild coldness in partners with naturally variable answers (the flip side of G11; G11n).

### 13.2 What S2 cannot express
- Her betraying him, and guilt.
- Deceit in words: a warm liar is trusted.
- Spoken promises with clock times.
- Third parties and preference for another.
- Reputation.
- Forgiveness as a choice against evidence beyond hurt release.
- Competence-based self-trust.
- Strategic trust-building toward him.
- A juvenile start.

### 13.3 Go/no-go checks and decision rules (absolute units)

| Check | Rule |
|---|---|
| **G1** stake exists: variance ratio of the receiver's body 3 s after answers, top vs bottom stake tercile, phase-matched | ≥ 1.2, CI excludes 1: kept. Else x ≡ 1, and the library becomes a regime-switching answer model |
| **G2** answers depend on stake | ≥ 0.005 nats per answer: stake bins kept. Else stake scales noise only |
| **G2b** his stake predicts his later answers | CI excludes 0: sign kept. Else ξ^his leaves φ (it still drives forgiveness) |
| **G3** small risks first in Seamless | next stake after met minus after unmet ≥ 0.02 SD: support. Else claimed live only |
| **G4** regimes across sessions (K = 6, leave-only, vs single and scalar) | ≥ 0.005 nats per answer: kept. Else K = 2 |
| **G4w** words part of v | held-out gain ≥ 0.002 nats per answer: kept. Else words carry no stake, and CP1-O3 repair 1 is withdrawn |
| **G5** breach count in Seamless (top-decile stake, v ≤ −2) | < 200: betrayal constants in boxes, live only. Else shattering checked (posterior shift > 0.5 in ≥ 30 %) |
| **G6** Q over f_u | ≥ 0.01 nats per act or ≥ 0.003 per frame: fitted β. Else β at box floor; needs act mainly on drafts |
| **G7** VOI | ≥ 0.003 nats per act: kept. Else `voi` off |
| **G8** signed coupling | as P4 |
| **G9** C1 bitwise and C2 recompute | any difference: find the path; if unclosable, report the leak in nats per act and withdraw exact zero |
| **G10** bond unit test | still face with hurt ≤ without; breach never raises intake; B*(0.9 h_max) > θ_b. **[ran]** B*(h_max) = θ_b exactly at the bound |
| **G11** mild coldness after one breach (+20 warm, v = −0.6 at stake 0.5) vs twin | ≥ +0.05. **[ran]** +0.35: passes. Must fall below +0.1 after 400 warm answers (honest fading): **[ran]** +0.06 |
| **G11n** over-reading: never-breached partner with sd 1.5× | P(non-warm) after a −0.6 answer ≤ 0.05. Else lower γ's box |
| **G11k** key-specificity of vigilance | after a breach in key A, the G11 increase in key B ≤ ⅓ of key A. Else trace off; vigilance is partner-wide |
| **G12** slow-state scale | < 5 % of live size in Seamless (expected): month claims live only |
| **G13** reunion (live, or Seamless familiar pairs across sessions) | P(breach regime) at reunion ≤ 0.02 after 30 warm days following a breach. **[ran]** 0.007. Else H^abs prior lowered |
| **G14** liveness | false pass ≤ 0.1 % per session at 10³ on looped and entrained replays; escrow discarded on fail. Else the threshold is raised |
| **G15** still face | a 30-min still face after a pass adds 0 to c and > 0 to h; at s_ans = 0 a calm self-initiating partner satiates within 2 h. Else the still-rest floor is refit |
| **G16** letting go | after 6 months without him, d^b with him ≤ 0.1 θ_b and his depth ≤ 0.25; a weekly partner's depth ≥ 0.9 of a daily one. Else τ_D⁻ and the 14-day grace are refit |

**Regions:** a region failing §6 tests 1–4 is a turn phase. If all fail, S2 is a regime-switching answer model with gated, need-free-sized risk-taking, and says so.
