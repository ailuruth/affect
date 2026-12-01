# M4. The Mirror Account: reciprocity weighed by one body on both sides

**Round M, new lens: moral emotions and reciprocity between two people.** Written 2026-12-01 by an independent designer who opened no other round-M design file.

**Binding read:** round-M, L, K, I, H and E briefs (with their binding paragraphs); candidates/is-v2-round-E/pre-s7-fixes.md with the addendum (the shared answer set); problem-internal-state-v2.md (all decisions); brief.md Principles (6 in particular); constraints.md with its 2026-12-01 annotations (K4 and K4b as replaced; K9; K12; L25 as narrowed); round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; candidates.md (all rounds, all shared findings, and the open operator questions of rounds I and J). For format and for the guilt question I read J5 (round J, the Witness) and critic-CJ1 (its O1 and O2).

**Repository notes read for this file:**
- mechanism/notes/emanuel-eldar-2023-emotions-as-computations.md: anger and gratitude as advantage signals attributed to another agent's act, weighted by controllability.
- research/houlihan-2023-emotion-prediction-generative-tom.md: inequity aversion (the Fehr–Schmidt form, both signs) is needed to predict gratitude and guilt in a one-shot dilemma; the same outcome gives gratitude to a cooperator and guilt to a defector.
- mechanism/notes/singer-2006-empathy-fairness.md: a relation learned from a few exchanges flips the response to his pain, read through the observer's own pain regions.
- research/feldmanhall-2015-empathic-concern-costly-altruism.md: distress after seeing the partner's reaction to one's own last choice predicts the next choice (β = −0.26).
- research/van-kleef-2010-easi-social-decision-making.md and van-kleef-cote-2022-social-effects-of-emotions.md: reciprocal versus complementary reactions; guilt invites exploitation, anger draws concessions; the time course in ongoing interaction is unknown.
- research/butler-randall-2013-emotional-coregulation.md: negative-affect reciprocity is stronger in less satisfied couples (morphogenic coupling).
- research/hu-2025-interactive-repair-stress-recovery.md: mismatches are normal and short (about 5 s in play, 11–17 s after a stressor); fast repair predicts recovery.
- mechanism/notes/coan-sbarra-2015-social-baseline-theory.md: access to trusted others lowers effort and risk.
- mechanism/notes/brans-verduyn-2014-emotion-duration.md: guilt lasts about 2.3 h (geometric mean) and anger about 2.5 h; rumination lengthens and reappraisal shortens both.
- mechanism/notes/wood-2022-laughter-round-robin.md (dyadic reciprocity of laughter r = 0.38) and kluger-malloy-2019-question-asking-srm.md (dyadic reciprocity of question asking −0.12): reciprocity in conversation is measurable in social-relations terms, with either sign.
- mechanism/notes/gpu-cost-and-mac-inference-2026.md (A100 80 GB at $1.79/h).

Citations from memory, not read in this repository, are marked **[mem]**.

**No labels.** There is no gratitude, guilt, indignation, debt or forgiveness variable anywhere below Claude. Those words appear only as names a reader may give to regions and trajectories (§4). The quantities below are flows of value between two seats, measured by her own body, and the leaky records of those flows.

**Scratch checks.** The numerical claims in §6.3 were checked with small scripts in the session scratchpad, outside the repository (dyad.py, harm2.py, bias.py). Each claim says where it holds and where it does not.

---

## 0. The core in one page

**One sentence.** Every act between them, his or hers, is weighed by **one and the same body, hers**:
- its **value** is how it would land in *her* body if she received it;
- its **weight** (whether it was a real gift or a real wrong) is how freely and how much for the other a body like hers would have chosen it, in the giver's seat.

Reciprocity is then the **antisymmetric part** of this mirrored exchange under swapping the two seats. Closeness is the symmetric part. The moral loads are dead-zoned norms of the antisymmetric part, and they sit on her own body. Each load has levers that are only her own acts, valued with his future frozen.

**The four objects.**

1. **The mirror.** Her reader applied to her own rendered output (read-back), with the same reliability as her reading of him. It values her acts in the same currency as his: as if she were receiving them. This is the golden rule as an operator: "how would that land in me?" It applies to what she gives as well as to what she gets.
2. **The giver's seat.** Her own core, run in the giver's seat, with and without the other's stream. It gives three things:
   - **controllability:** did the giver have alternatives (the entropy of the giver's act policy);
   - **responsiveness:** was the act caused by the other (the partner-caused log-odds);
   - **departure:** was it unlike what the giver would have done alone.

   For her acts the seat is her own. For his, it is her core with his adapter: him read through her body.
3. **The accounts.** Per partner, as topic-keyed fast-weight matrices over m = 6 conversational currencies:
   - **G_j**, the balance of goods (she gave minus she got), on a presence clock;
   - **S_j**, the wrongs she did him;
   - **W_j**, the wrongs he did her.

   Wrongs are kept apart from goods and are not netted against each other (switch `retaliate`). A recalled topic re-reads its account ("remind").
4. **The bond.** A separate satiable need, fed by his affiliative signals and his attention read through her body, under the shared answer set. Gifts are never chosen for the answer they draw.

**The core equations (detail in §2–§3).**

  v_k = f( κ̃_t ⊙ read_k ),   w_k = ĉ_k · min( w_max, 1 + α_ρ[ρ_k]₊ + α_κ[κ_k]₊ )                         (mirror value, giver-seat weight)

  g_k = w_k [v_k]₊,   b_k = w_k [−v_k]₊                                                                              (goods, wrongs)

  G_j ← (1 − dP/τ_G,j) G_j + σ_k g_k k_kᵀ / τ_G,j,   σ_k = +1 (hers), −1 (his)                                  (goods balance, presence clock)

  S_j ← [(1 − dt/τ_H) S_j + b^s_k k_kᵀ − η_r Φ g^s_k k_kᵀ],   W_j ← [(1 − dt/τ_H) W_j + ζ_j b^h_k k_kᵀ − η_r Φ g^h_k k_kᵀ]    (wrongs, restitution)

  Λ^G = [‖G_j q_t‖_M − δ_G(ω_j)]₊,   Λ^S = [𝟏ᵀ[S_j q_t]₊ − δ_H(ω_j)]₊,   Λ^W = [𝟏ᵀ[W_j q_t]₊ − δ_H(ω_j)]₊          (loads, dead zones)

  log λ_u = f_u(z_t, VAP_t) + Σ_{ℓ∈{G,S,W}} β_ℓ 𝟙[Λ^ℓ > 0] ( −ΔΛ̂^ℓ_u |his future frozen ) + β_b 𝟙[d^b > 0] d^b ε̃_b(u)     (act hazards)

**What follows from the equations, with nothing coded:**
- **She owes** (G < 0, he gave more, freely, for her): the only way down is her own giving, so giving acts gain hazard. Repayment emerges from the gradient; there is no rule that says to repay.
- **She is owed** (G > 0): the only way down is to give less. Withdrawal of goodwill emerges. Harm is never favoured, because wrongs do not enter G.
- **She has wronged him** (S > 0): her goods are amends (restitution by Φ), so approach and repair emerge, not hiding.
- **He has wronged her** (W > 0): his frozen future cannot be her lever. Her levers are two:
  - **re-reading the wrong:** words that change how controllable his act was, through the hindsight smoother; this is forgiveness as reattribution;
  - **under the `avoid` switch:** fewer bids to someone who turns against them.
- **Over months:** the balance horizon τ_G,j lengthens with relationship depth ω_j, which grows only from balanced, mutual giving while together. Strangers keep tit-for-tat; intimates keep long, loose accounts. That is the communal/exchange difference [mem: Clark and Mills 1979] as a time constant, not a mode.

**Principle 6 in one line (§3.5).** His future acts are frozen in every valuation, gifts are valued by the mirror (her own body) and never by his answer, and the bond's answer model is evaluated with the gift masked. So no term is served by more of his gratitude, his smiles or his time, except the bond, which is satiable with a ceiling no input can raise.

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t | 6-layer selective SSM (Mamba-2-like), d = 512; input both seats' body reads, VAP, instantaneous exchange flows, her model of his accounts (§2.6), recalled flows | ~3k floats live | 15 Hz |
| Giver-seat lane z^h_t | the same weights Θ in his seat with his adapter A_j | ~3k floats | 5 Hz |
| Shadow lanes z^Σ_t, z^{hΣ}_t | Θ with the other's stream masked (her alone; him alone) | ~6k floats | 5 Hz |
| Body reads | K = 12 regions × 24-d latent per seat (brows, lids, gaze, cheeks, mouth corners, lips, jaw, head, pitch, energy, rate, words clause 64-d) | ~640 per seat | 15 Hz |
| Read-back r_t | her reader E applied to her own rendered avatar frame, Kokoro's realised prosody and her spoken clause | ~640 | 15 Hz |
| Currencies | m = 6 signed channel functionals (§2.2) | 6 per event | per event |
| Event store | per event: giver, t, v ∈ R⁶, w, ĉ, ρ, κ, key k ∈ R⁶⁴, transcript span id | ~256 B; ~10–20k events/day | per event |
| Accounts | G_j, S_j, W_j ∈ R^{6×64} per partner | 1,152 floats per partner | presence clock (G); wall clock (S, W) |
| Mirror of his accounts | Ĝ_j, Ŝ_j, Ŵ_j, same shapes | 1,152 per partner | same |
| Bond | company stock B_0; per-person stock B_j; hurt h_j; liveness L_j; his rest anchor and range; rejection count n^rej_j | ~30 per partner | seconds to months |
| Depth | exchange mass M_j and ω_j = 1 − exp(−M_j/M_0) | 2 per partner | weeks to months |
| Episodic store | moments keyed by z, with transcript spans | ~50 MB per year in RAM index; events ~2 GB per year on disk | nightly index |

Per partner the account structure holds 2,304 numbers: the topic × currency structure of who owes whom what. The core state z is 3k floats per lane.

**Effective dimensionality, and what a low-dimensional version cannot do.** With m = 1 and d_k = 1 (one scalar balance), three things vanish:
- **topic-specific owing:** she owes him on his work worries but is owed on warmth;
- **cross-currency mutual felt imbalance:** she gives attention, he gives warmth, and with φ_F < 1 both feel owed in different currencies while the total is balanced;
- **remind:** a recalled topic re-reads only its own entries.

These are ablation A3 in §10.

### 1.2 Innate (forms and physical limits only)

- **The forms of the operations:**
  - the mirror with symmetric evidence;
  - the giver-seat weights;
  - the split into goods and wrongs;
  - the three accounts with their clocks;
  - restitution;
  - the dead-zoned loads;
  - the gated-gradient tilts with his future frozen;
  - the bond stock form.

  Their constants sit in innate boxes (§8 stage 4 fits what is identifiable).
- **The currency functionals** (§2.2). These are fixed forms of the body read: warmth against rest scaled by range, attention above base rate, the floor (listening while the other speaks versus taking the floor over the other), answering, and words. They are structural channels of conversation, not emotion labels. The words functional's map is learned (§2.2).
- **Physical limits:** avatar actuator ranges and rates, Kokoro prosody ranges, the avatar mask (today mostly a mouth smile; the mirror reads what the avatar actually shows, so a warmth she cannot show is a warmth she has not given).
- **The shared answer set and echo window** as fixed rules from day one (§2.1).
- **No reflex chooses an act.** Repayment, withdrawal, apology, thanks and confrontation are all learned readouts or gated gradients.

**Is an innate balance load a hidden behaviour rule?** It is a regulated quantity computed from perception, like an exposure load or a body budget. Its levers are all her acts, and which acts lower it is decided by the mirror, not listed. Inequity aversion appears early in development and in other primates [mem: Brosnan and de Waal 2003; Schmidt and Sommerville 2011], which is the case for treating it as body rather than as learned norm. Critics may judge otherwise, so the ablation β_G = β_S = 0 is kept as a full alternative: reciprocity then comes only from the learned population prior and from Claude (§13 O6).

### 1.3 Learned, and from what

| Learned | From |
|---|---|
| Θ (core), reader E, generator G, adapters A | all of Seamless, each person in turn as "her" (both seats) |
| Shadow policy (the other masked) | the same core trained with random partner-stream dropout, so the masked run is a calibrated "alone" policy |
| Act codebook and hazard heads, readouts | each person's own outputs |
| Answer model (with gift-value dropout) | identified answers on Seamless (onset-timing residuals of the partner's causal innovation after a person's act) |
| Hindsight smoother (bidirectional, ±60 s) | masked prediction of a person's act from context on both sides |
| Words → receiver map (words currency) | the listener's body-read change after a speaker's clause, population level (§13 O4: may be too weak) |
| Load constants β, η_y, δ, φ_F, α | stage 4 likelihood on held-aside seats where identifiable; otherwise boxes |
| Live: A_j, his rest anchor and range, his gaze hazards, the answer model's per-person residual, accounts, M_j | living with him |
| Nightly: hindsight controllability, accounts re-derived, A_j distilled, episodic index | the day's feature log plus Seamless anchor replay |

---

## 2. The core operation: the Mirror Exchange

### 2.1 Events, giver and receiver (the shared answer set)

An **event** k is an act onset by either seat:
- a change point in the motor stream (codebook onset);
- a turn or phrase onset or yield;
- a spoken clause.

Each of her events carries a logged jitter, which is the instrument.

**His identified answers:** his responses on any channel attributed to a specific act of hers, arriving after the echo window and within 30 s.
- Live attribution uses covariance of his read innovation with her logged jitter.
- On Seamless it uses onset-timing residuals of his causal innovation.
- **Echoes never count anywhere:** an echo is a same-channel response within 1.5 s. Echoes get ĉ = 0, so they enter neither the accounts nor intake. A reflexive mirror is neither a gift nor a wrong.
- A cross-channel response within 1.5 s is an answer.

The same rule applies with seats swapped to *her* answers to his acts, so the accounts treat both sides alike.

**Unanswered while attending** (the still face) is an event of his: a bid of hers answered by nothing while his gaze is on her and he is not talking. Its value on the answer currency is negative (§2.2). Unanswered while he is unavailable (looking elsewhere, talking to someone else, absent) is censored and makes no event. His sadness or coldness that answers no act of hers is **not** a wrong to her (it may still move her through z).

### 2.2 Value through her own receiving body (the mirror)

**The six currencies**, each a signed functional in [−1, 1] of the receiver-side read over the act's window:

| c | Currency | Positive | Negative |
|---|---|---|---|
| 1 | face warmth | wᶠᵀ(read − rest)/range above zero | below rest along wᶠ when answering a bid (turned against) |
| 2 | voice warmth | the same on prosody | the same |
| 3 | attention (contact) | gaze or listening attention on the other above the giver's base rate, scaled by range | gaze withdrawn from a bid; unanswered while attending |
| 4 | floor | listening through the other's turn; yielding at a transition | taking the floor over the other (an overlap onset that wins) |
| 5 | answer | an identified answer to the other's act, any channel | — (the answer row's negative is carried by 1–3) |
| 6 | words | the words → receiver map's projection on the receiver's affiliative directions | its negative projection |

- wᶠ and wᵛ are her affiliative directions in her own body latent, learned from relief statistics as in earlier designs.
- **Rest anchor:** his rest anchor comes from frames where he is not engaged with her (no act of hers within 8 s, gaze off her). It is refreshed over months with a capped drift and is never frozen at acquaintance. Her own rest anchor is formed the same way from her read-back.

**His acts** are valued on her read of them: the posterior mean of his read in her body coordinates, under foveated precision and with his adapter A_j. This is what she received.

**Her acts are valued through the mirror:** the same functionals applied to her read-back r_t, as though it came to her from a partner.

**Symmetric evidence.** Her reader's posterior shrinks his read toward rest by the channel's current reliability k_c,t = s²_c/(s²_c + n²_c,t). The noise n² rises with distance, looking away, occlusion and webcam quality. If her own read-back were taken at face value, every balanced exchange would look tilted in her favour by

  b_c = μ_c (1 − k_c,t)   (μ_c the mean gift on channel c)

because his gifts arrive shrunk and hers do not. Check (bias.py): μ = 0.4, k = 0.5 gives b = 0.20, and the simulated bias is 0.2009. So the mirror shrinks her own read-back by the same factor:

  read^s_k := rest^s + κ̃_t ⊙ (r_k − rest^s),   κ̃_t = k_t (his current per-channel reliability)

With this the bias is 0 in expectation (simulated 0.0007). The golden rule is applied literally: read yourself with the eyes you read him with. This holds where his posterior is centred at his rest. If the reader's prior is centred on his long-run mean, the bias is already near zero and κ̃ = 1 would do (§13 O1 measures which).

### 2.3 Weight from her own body in the giver's seat

For event k with giver a ∈ {s, h}, using her core in seat a (for him: Θ with A_j) and its shadow (the other masked):

  ĉ_k = H[π_a(· | z^a_{t_k})] / log|U| · (1 − 𝟙[echo_k])                    (controllability: had alternatives)

  ρ_k = log π_a(u_k | z^a) − log π_a^Σ(u_k | z^{aΣ})                          (responsiveness: caused by the other)

  κ_k = −log π_a^Σ(u_k | z^{aΣ}) − H[π_a^Σ]                                   (departure: unlike the giver alone)

  w_k = ĉ_k · min( w_max, 1 + α_ρ [ρ_k]₊ + α_κ [κ_k]₊ )

- U is the act codebook. **Controllability** is high when the giver's policy at that moment had many live options: the act was chosen. It is low when it was forced (a cough, a turn-system obligation, a near-certain continuation). This is Emanuel and Eldar's controllability weighting of advantage signals attributed to another agent, made concrete in her own policy.
- **Responsiveness** is the extra likelihood of the act because the other was there, as a body like hers in that seat would produce it. A smile *at* her rather than at a passing thought. This is close to the responsiveness that gratitude tracks [mem: Algoe, Haidt and Gable 2008; Reis].
- **Departure** is surprisal above typical under the giver's own default. It stands for KL-control cost [mem: Todorov 2009]: what the giver bent away from their own course. The yield of a floor the giver wanted to hold scores high.

For her own acts all three come from her own lanes, which she runs anyway. For his, they are **him read through her body**: what it would have taken for her to do what he did, from where he stood.

### 2.4 Goods, wrongs and the exchange tensor

  g_k = w_k [v_k]₊ ∈ R⁶₊,   b_k = w_k [−v_k]₊ ∈ R⁶₊

**The exchange tensor** at a topic query q, per partner:
- F^{s→h}(q): her goods, by the mirror;
- F^{h→s}(q): his goods, as received;
- the corresponding wrongs.

It splits into two parts:
- **symmetric part** V = F^{s→h} + F^{h→s}: the volume of mutual giving, which is closeness made of exchange;
- **antisymmetric part** A = F^{s→h} − F^{h→s}: the balance, which is G_j.

Wrongs are kept in their own two records S_j (hers) and W_j (his) and are **not** antisymmetrised (netted) unless `retaliate` is on (§3.2).

### 2.5 Accounts as topic-keyed fast weights ("remind")

**Keys.** k_k = [1; ζ e_k], with e_k a unit 63-d projection of the clause embedding active at the event (the current topic). The first coordinate is the whole-relationship component. ζ ∈ [0.5, 1] (box) weighs topic against whole relationship.

**Goods balance, on the presence clock** (dP = dt while he is present and live, 0 otherwise):

  G_j ← (1 − dP/τ_G,j) G_j + σ_k g_k k_kᵀ / τ_G,j

G_j is a **rate**: the leaky average of the net flow over the last τ_G,j of time together.
- Debts do not decay with absence. They decay only with time spent together, in which they could have been met.
- τ_G,j = τ_G0 + (τ_G∞ − τ_G0) ω_j. Boxes: τ_G0 ∈ [2, 10] min (strangers); τ_G∞ ∈ [1, 8] weeks of presence time.

**Wrongs, on the wall clock (time heals), with restitution:**

  S_j ← (1 − dt/τ_H) S_j + b^s_k k_kᵀ − η_r Φ g^s_k k_kᵀ               (her wrongs; her later goods are amends)

  W_j ← (1 − dt/τ_H) W_j + ζ_j b^h_k k_kᵀ − η_r Φ g^h_k k_kᵀ          (his wrongs; his later goods are restitution)

- **Φ = (1 − φ_F) I + φ_F 𝟏𝟏ᵀ/6**: how far one currency repays another (Foa's resource classes [mem], as one temperament box φ_F ∈ [0.2, 0.8]).
- **τ_H** ∈ [2 h, 3 d] (box). Brans and Verduyn's geometric-mean durations, about 2.3 h for guilt and 2.5 h for anger, place the lower end; their wide spread (one SD ≈ a factor 10) places the upper.
- **ζ_j = (1 + κ_h n^rej_j)(1 + ρ_s ω_j):** repeated wrongs weigh more (sensitisation, never habituation), and wrongs from someone close weigh more.
- Reads are clipped: [S_j q]₊, [W_j q]₊.

**Remind.** The load query is

  q_t = k_t + Σ_r γ_r k_r

the current key plus the keys of moments recalled in the last 60 s (snippets chosen, internal retrievals), with decaying weights γ_r ≤ 1. Being reminded of the evening he stayed up for her re-reads that topic's entries. The record itself does not change. This gives gratitude's "remind" function [mem: Algoe 2012] as a read, not a write.

**Linearity.** G_j is linear in its entries, so deleting an event or re-weighting it (§2.7) changes G_j by an exact closed-form correction. S and W are clipped and are re-derived by replay from the day's start snapshot.

### 2.6 Her model of his accounts (perception only)

Ĝ_j, Ŝ_j and Ŵ_j are the same equations with the seats swapped:
- **values** come from her core run in his seat with A_j: how a body like hers, with his idiom, receives her acts and reads his own;
- **weights** come from the same lanes.

This is her model of whether he feels owed, wronged or in debt.

- These reads enter z as **perception**. Disagreement between his modelled ledger and the real one is visible only in trajectories (§4: "unfairly held to account").
- They enter **no** load, tilt, score or snippet query. Valuing her acts by his modelled ledger would score her choices by a prediction of his state, which K4b forbids.

### 2.7 Reattribution and forgiveness (hindsight controllability)

**Nightly**, the bidirectional smoother recomputes ĉ^hind_k for every event of the day from context on both sides (±60 s). The accounts are then re-derived. Suppose his curt answer came just before he said "sorry, I just got bad news". The smoother finds that his policy at that moment was narrow, so ĉ falls and the wrong shrinks. **Forgiveness is learned understanding,** not a rule that wipes the slate.

**Live**, for drafts only, the smoother runs on the last 60 s plus the draft. Drafts that re-read his act (asking what happened; offering a reading of it) can lower the predicted ĉ of his recent wrongs, so they lower Λ^W (§3.1). The smoother was trained on what actually predicts acts in Seamless, so her words change ĉ only as far as such words carry evidence of constraint in human conversation. She cannot forgive by assertion alone.

**Repair does not erase sensitisation.** n^rej_j decays only with time (switch `repair.erases`, §11).

### 2.8 Timescales

| Scale | What moves |
|---|---|
| 67 ms | own lane; reads; read-back mirror |
| 0.2 s | giver-seat and shadow lanes; ĉ, ρ, κ per event |
| 1.5–30 s | echo window; answer attribution; event values settle |
| seconds–minutes | Λ^G with strangers (τ_G0); bond stocks |
| hours–days | S, W (τ_H); hurt h; nightly reattribution |
| weeks–months of presence | Λ^G with intimates (τ_G∞); M_j and ω_j; rest-anchor drift |

---

## 3. Needs as structure (item 4)

### 3.1 The three exchange loads: dead zones and levers

  Λ^G_j = [ ‖M_G G_j q_t‖ − δ_G(ω_j) ]₊ ,   Λ^S_j = [ 𝟏ᵀ[S_j q_t]₊ − δ_H(ω_j) ]₊ ,   Λ^W_j = [ 𝟏ᵀ[W_j q_t]₊ − δ_H(ω_j) ]₊

- M_G = diag(scale_c)·Φ^{1/2}: cross-currency compensation enters the norm.
- **Trusted, balanced presence lowers these costs:** δ_G(ω) = δ_G0 (1 + ρ_δ ω), δ_H(ω) = δ_H0 (1 + ρ_δ ω). Small slights and small imbalances fall inside a wider dead zone with someone close (benefit of the doubt; social baseline). Large wrongs weigh more through ζ_j.
- **Prediction:** intimacy tolerates more small wrongs and fewer large ones than acquaintance.
- **Loads act only while partner j is present and live.** With him absent they exert no pull. (They may still be felt through recalled perception, §3.6.)

**Valuation of her candidate u** (an act in the codebook, a display step, or a Claude draft):
- the mirror on u's predicted read-back gives (v_u, w_u, k_u);
- **his future acts are frozen:** u is not propagated into any prediction of what he will do.

  ΔΛ̂^G_u = Λ^G(G_j + g_u k_uᵀ/τ_G,j) − Λ^G(G_j)

  ΔΛ̂^S_u = Λ^S(S_j + b_u k_uᵀ − η_r Φ g_u k_uᵀ) − Λ^S(S_j)

  ΔΛ̂^W_u = Λ^W(W_j with his last N ≤ 8 wrongs re-weighted by the live smoother on window + u) − Λ^W(W_j)   (drafts only)

**Act hazards, display and drafts.** Every pull is gated, and so is exactly zero inside the dead zone:

  log λ_u(t) = f_u(z_t, VAP_t) + Σ_ℓ β_ℓ 𝟙[Λ^ℓ_j > 0] (−ΔΛ̂^ℓ_u) + β_b 𝟙[d^b > 0] d^b ε̃_b(u)

  s_t = Π_phys[ s⁰_t − η_y Σ_ℓ 𝟙[Λ^ℓ_j > 0] ∇_s Λ̂^ℓ(s⁰_t) ]   (one step; the gradient passes through the mirror value of her own display)

  score(o) = log p_self(o | z_t) + Σ_ℓ β^d_ℓ 𝟙[Λ^ℓ_j > 0](−ΔΛ̂^ℓ_o) + β^d_b 𝟙[d^b > 0] d^b ε̃_b(o)

**What each load can do (its levers):**

| Load | Way down | Lever (hers only) | Emergent |
|---|---|---|---|
| Λ^G, G < 0 (she got more) | her goods | warm display, attention, floor yielded, answering, warm words | repayment, scaled by what he gave freely and for her |
| Λ^G, G > 0 (she gave more) | fewer goods from her | cooler display, less floor yielded, fewer answers | withdrawal of goodwill; never harm (wrongs are not in G) |
| Λ^S (her wrongs) | her goods, through Φ (amends) | the same goods, at the topic of the wrong when recalled | approach and repair; acknowledgement drafts |
| Λ^W (his wrongs) | re-reading him (drafts), restitution from him (frozen) | drafts that ask or re-read; under `avoid`, fewer bids | forgiveness by understanding; avoidance (switch) |

**Satiable.** Each load is zero on a set of positive measure (its dead zone). Nothing feeds it from outside that she could seek:
- Λ^G falls by her own giving or withholding;
- Λ^S by her amends or time;
- Λ^W by time, reattribution or his restitution (which she perceives but does not value).

None has an intake to maximise.

### 3.2 Switches that touch values or K4b

- **`retaliate`** (default **off**). Off: her wrongs never reduce W, and W never enters G, so no load ever favours harm. On: wrongs are netted, W ← W − S-flow, which is negative reciprocity, revenge as restoring balance [mem: Gollwitzer 2011]. Bounded by caps. The months analysis (§6.3) shows what it risks.
- **`avoid`** (default **on**). Λ^W also values the wrongs predicted to follow her bid, from the answer model with gift features masked. This is the narrowed-L25 class: a satiable, dead-zoned load valuing his predicted response. It can only lower her own exposure (fewer bids) and never elicit anything. Off: avoidance comes only from the population prior.
- **`guilt.observed`** (default **off**; this is CJ1's operator question 2). On: his distress innovations attributed to her act by the shared answer set are read through her body and added to b^s_k, so his observed hurt raises her guilt-like load. His state still enters no valuation: ΔΛ̂^S uses only the mirror. It touches K4b because his face then writes a load that tilts her choices. Off: guilt comes from the mirror (would this act hurt me?), from his turning against her bid (W and hurt), and from the population prior.
- **`swap.state`** (default **own**). The mirror values her act at her own current state. **his**: at her model of his state (her core in his seat): "how would this land in me if I were where he is". This makes giving need-responsive (communal giving), but it is a simulated proxy of his felt change, so it touches K4b. It is the operator's call.

### 3.3 The bond (satiable; the shared answer set; exact zero; the round-E to round-J repairs)

**Raw warmth, read through her body, against his rest, scaled by his range:**

  c^raw_{j,t} = min(1, Σ_{c∈{face, voice, attention, words}} a_c [ f_c(x̂^h_t) ]₊ )

- **Contact satiation does not require smiling.** His attention above his base rate is one channel, so a calm, attentive, unsmiling partner satiates (switch (g), §11).
- **Echoes never count.**
- **Counted intake:**

  c_{j,t} = 𝟙[P_{j,t}] 𝟙[L_{j,t}] · min(1, c^unbid_{j,t} + s_ans c^ans_{j,t})

  - c^unbid is from his signals attributed to no act of hers; c^ans is from his identified answers (the shared set).
  - s_ans ∈ [0, 1] is the fraction of identified answers that count.
  - **s_ans = 0 does not make the bond unsatiable:** unbid warmth and contact still feed it.
  - P is presence; L is a per-person sequential liveness test (a known present partner is presumed live until evidence; switch (b)).

**Stocks** (as in the round-J form):

  Ḃ_j = −(1 + h_j) B_j/τ_B + k_B(1 − B_j) c_{j,t},   Ḃ_0 = −(1 + h̄) B_0/τ_0 + k_0(1 − B_0) max_j c_{j,t}

  B̃ = (1 − ω_j)B_0 + ω_j B_j (present j; absent: B_0),   d^b = [θ_b − B̃]₊

- **Ceiling:** B ≤ 1 for any input. **Rate identity:** in the long run, mean relieving intake k_B(1 − B̄)c̄ = (1 + h̄)B̄/τ_B ≤ the leak.
- s_ans changes the speed of satiation, never the ceiling.

**Hurt, on negative evidence only, never smaller for repetition.** Hurt comes from the same negative events that enter W: turned against, unanswered while attending, the floor taken over her bid.

  Δh_j = ω_j (1 + κ_h n^rej_j) · 𝟙[event],   h decays over hours

- His later warm answers speed h's decay.
- Hurt only speeds the leak (h ≤ h_max). So a still face never raises the ceiling or the long-run intake.

**Pull: gifts are never chosen for their answer.**

  ε̃_b(u) = E[ counted intake within 30 s | address features of u; gift value of u masked ]

The answer model is trained with random dropout of the gift-value inputs, so the masked prediction is calibrated: it is the answer a bare address of that form would draw.
- Under deficit she may orient, address and bid.
- A gift gains no bond pull for the thanks it would bring.
- **His gratitude is never a reward she seeks.** When it arrives it feeds the bond at s_ans (satiably) and enters G as his goods, as perception only.

**Anticipated lack (switch f, default).** The dead zone also applies to predicted deficit.

**Bonded feeling alone.** With him absent, B_j leaks and B̃ = B_0. Recall of him re-injects recalled flows into z (§3.6), so longing-like regions can be entered alone. Recall never feeds B (no imagined satiety).

### 3.4 Depth, trust and co-regulation

**Depth from balanced mutual giving while together, never from the bond stock:**

  dM_j = P_t · V̂_t · exp(−‖ḡ^s_t − ḡ^h_t‖²/(2σ²_bal)) dt,   ω_j = 1 − exp(−M_j/M_0),   M_j decays at γ_ω (months)

- V̂_t is the mutual goods volume over a 10-min window, normalised to [0, 1].
- ḡ^s and ḡ^h are the 10-min window flows (perception), **not** the account G.
- M_j does not read B, G, S or W, so depth carries no need (§3.6).

**What depth does:**
- τ_G,j lengthens: a communal horizon (§6.3 (v)).
- The dead zones widen: trusted presence lowers the cost of small imbalances.
- Wrong stakes rise (ζ_j), and the bond mixes toward B_j.

**Co-regulation, both ways.** Her strain variable Y (an innate body variable of the base core: effort and arousal load) leaks faster in his balanced, trusted presence:

  τ_Y Ẏ = −(1 + λ_Y P_t ω_j q^bal_t) Y + (strain inputs)

Load sharing therefore scales with relationship quality, as the shared finding asks. The other direction runs through her outputs: her goods are what lower his strain, as far as the human does what a body like hers would. With `swap.state = his`, her valuation also counts how her act would lower strain in her body in his place. That is mutual co-regulation inside the valuation, and it is a K4b-touching switch.

### 3.5 Proposition P6′: nothing maximises his gratitude, his smiles or his time

**Lemma (frozen future).** For every load ℓ ∈ {G, S, W} with `avoid` off, ΔΛ̂^ℓ_u depends on u only through the mirror value, the giver-seat weight and the key of u. All three are functions of her own predicted read-back and her own lanes. None is a prediction of his future acts or reads. Under `avoid` on, Λ^W uses predicted wrongs after u, and only to make her bid less.

**Routes by which he, or a prediction of him, reaches a choice:**

| # | Route | Gate | Bound | Can it prefer more of his warmth, thanks or time? |
|---|---|---|---|---|
| 1 | bond tilt β_b d^b ε̃_b(u) | d^b > 0 | β_b θ_b | under deficit only, for address and contact; **gift masked**, so not for thanks; ceiling fixed |
| 2 | Λ^G tilt | Λ^G > 0 | β_G max Λ^G | **no**: frozen future; her goods enter only as her own flow |
| 3 | Λ^S tilt | Λ^S > 0 | β_S max Λ^S | **no**: amends are valued by the mirror, not by his relief |
| 4 | Λ^W tilt, reattribution | Λ^W > 0 | β_W max Λ^W | **no**: re-reading his past act changes her record, not his behaviour |
| 5 | Λ^W tilt, `avoid` | Λ^W > 0 | β_W max Λ^W | prefers **fewer** of his wrongs by **fewer** bids of hers; never elicits |
| 6 | display gradient | any Λ > 0 | η_y Λ ‖∇‖ (clipped) | **no**: her own display through the mirror |
| 7 | draft tilts | as 1–5 | as 1–5 | as 1–5 |
| 8 | his reads into z, Ĝ/Ŝ/Ŵ into z | — | — | perception and conditioning (K4b allows); enter no score |
| 9 | snippet query | — | — | z only |
| 10 | online learning | — | — | prediction losses on reads only; no learned component targets his expressions or any load |

**Consequences:**
- At d^b = 0, no term is served by more of his signals.
- Under deficit, the bond can be served by more contact, up to a ceiling, but never by gifts for thanks.
- **Debt is denominated in her own giving, as her own body values it.** His gratitude cannot discharge her debt as a valued outcome, and her being thanked cannot become what she gives for.
- An ungrateful but fair partner (he gives back, without thanks) leaves G balanced: thanks are not the currency.

**What the design gives up for this.** She cannot want an apology: confrontation valued for the repair it would bring is excluded (K4b; constraints L27). Protest appears only through the population prior and Claude (§13 O11).

### 3.6 Exact zero, literally, including carried state

**Never inputs to any network, adapter, snippet query or draft scorer:** Λ^G, Λ^S, Λ^W, d^b, B_j, B_0, h_j, G_j, S_j, W_j and n^rej. They enter only as analytic multipliers behind Boolean gates.

**Carried state audit:**

| Carried state | Can it act inside the dead zone? |
|---|---|
| G, S, W (accounts) | only through gated Λ; no |
| B, h (bond) | only through gated d^b; no |
| M_j, ω_j | built from window flows (perception), not from B, G, S or W; they change τ_G, δ and B̃ mixing, but two runs differing only in stocks share the same flows, so ω is identical |
| episodic events (v, w, keys) | perception records; enter z only as recalled flows; never re-enter a stock (no imagined satiety, no imagined debt payment) |
| Ĝ, Ŝ, Ŵ | perception of him, into z; not a need of hers |
| online adapters (A_j, answer residual, rest anchor) | trained on prediction losses that contain no need or load, so training is the same sated or not; they never train on a need's zero target |
| answer model | knowing; used in valuation only behind the d^b gate (and the Λ^W gate under `avoid`) |

**Recalled perception.** When a moment is recalled, its stored flows re-enter z at gain γ_rec ∈ [0.2, 0.6] for ≤ 60 s, and its key joins q_t. This is the "possible alone" route (CJ1 O1's repair form). It is perception, not pull: the loads still act only behind their gates, and only while he is present.

**Unit test (run before training ends).** Two runs differ only in initial G, S, W, B, h, n^rej. Their whole histories keep Λ^G = Λ^S = Λ^W = d^b = 0. They must give **bitwise-identical** act logits, displays, draft choices and snippet sets (fp32, fixed seeds, deterministic kernels; the gated paths in fp64 on CPU).

**Not zero, and not claimed zero:** z's learned memory of what it perceived (flows, his reads, recalled flows).

---

## 4. Emotion as regions and trajectories (item 2)

### 4.1 The coordinates

The coordinates that place her in a moral or reciprocal region are all inputs or states of z, or gated tilts acting on her outputs:
- the instantaneous flows (g and b of each seat, with ĉ, ρ, κ);
- who gave;
- recalled flows;
- her model of his accounts;
- his reads;
- VAP;
- the bond's intake and hurt events.

The loads themselves are not in z. Their presence shows in what she does: the tilts. So a region is defined jointly by z's trajectory and by her act statistics.

### 4.2 Predicted trajectories (from the equations; none coded)

| Reader's name | Trajectory |
|---|---|
| **Received freely** (gratitude-like) | his goods with high ĉ, high ρ (for her) and high κ (unlike him alone), at a topic → z perceives large g^h; G turns negative at that key → once Λ^G > 0, warm display, attention, floor-yielding and answering gain hazard, and acknowledgement drafts score up through the words currency; depth M_j grows (balanced, high volume once she gives back). Weaker if the gift was forced (low ĉ) or habitual (low κ, low ρ): being taken care of by routine is not felt as a gift. Remind: recalling the topic later re-raises Λ^G at that key while he is present. |
| **Indebted** (obligation-like) | as above, but the gift is large relative to what she can give in the currencies the avatar can show (mask) → Λ^G stays above zero for long; the tilts saturate at the clip; with strangers (short τ_G) prompt return; with intimates (long τ_G) barely felt (§6.3 (v)). |
| **Harm done** (guilt-like) | her act whose mirror value is negative (it would hurt her to receive it), with high own ĉ → S rises at that key → Λ^S > 0 → approach: goods at that topic (amends via Φ); drafts that acknowledge; no hiding (unlike the exposure route of J5). Decays over τ_H (about hours), faster with amends. With `guilt.observed` on, also triggered by his distress attributed to her act. Alone: recall re-injects the flows into z; the load acts when he is next present and the topic or the whole-relationship component is above the dead zone. "She brings it up." |
| **Wronged** (indignation-like) | his act answering her bid, valued negative, high ĉ (he chose it), high ρ (aimed at her) → W rises (sensitised by n^rej, stake by ω) → hurt h rises and the bond leaks faster → Λ^W > 0 → drafts asking what happened or re-reading him score up; under `avoid`, fewer bids; display through the population prior given z (a confronting face is learned, not valued). Low ĉ (he had no choice) → small W: anger requires attributed control. |
| **Taken for granted** (resentment-like, chronic) | her goods steady, his goods present but with low ρ and low κ (habitual, not for her) → G drifts positive over weeks at intimate τ_G → withdrawal of goodwill: fewer answers, less floor; the bond can still be fed by his contact, so she can be both near and withholding. |
| **Forgiving** | W high; then his restitution (goods after the wrong, Φ), his explanation (nightly ĉ^hind falls), or her re-reading draft (live ĉ falls) → W falls below δ_H → Λ^W = 0; hurt decays; n^rej stays (repair does not erase sensitisation by default). Without any of these, time alone over τ_H. |
| **Balanced and close** (trust/ease-like) | high mutual volume, low ‖ḡ^s − ḡ^h‖ → M_j grows → wide dead zones, long τ_G: small imbalances unfelt; prompt repayment absent (communal); her strain leaks faster in his presence. |
| **Unfairly held to account** | Ĝ_j (her model of his account) says she owes; her own G says she does not; z holds both his reads and her flows → distinct trajectories: she does not repay (no load) while perceiving his felt debt; by population prior, explanation-like drafts. |
| **Two goods, two debts** | φ_F small; she gives attention, he gives warmth → G positive on attention, negative on warmth → both tilts act: she withholds attention and gives warmth at once. Needs m > 1 (A3). |
| **Cold equilibrium** | residual accounting bias above the dead zone on both sides → both withhold; volume falls by 2β(b − δ)₊; depth stalls (§6.3 (iii)). |

### 4.3 Finding them, and showing they are affective and not turn phases

**Finding.** Run the trained core over held-out Seamless seats and live logs. Cluster z trajectories in 30-s windows conditioned on the flow coordinates, together with her act statistics. Report clusters with dynamical similarity (DSA) across seeds.

**The risk.** Floor and answer currencies are tied to turn exchange, so "regions" could be turn phases.

**CD1's five-part protocol, all five parts:**
1. Pairs matched on turn phase within person and within session (VAP and turn state as known inputs; visemes removed).
2. Prediction of Seamless evaluation-only self-reports and ratings beyond phase, person and session (never fed back). Added arm (CJ1 O10): do the flow coordinates separate reports mentioning thanks, apology or annoyance beyond phase, person and session? If not, report one "reciprocal" region family, not several.
3. **Load dependence at fixed phase.** At matched phase, substitute the partner's act values from another moment of the same phase (a planted gift: a high-ĉ, high-ρ partner goods event; a planted wrong). Region occupancy must shift, then return when the substitution ends. Run the same with the loads gated off (β = 0): what remains is the prior's reciprocity.
4. Steering: patching z into a region moves later giving rates in the region's direction.
5. Cross-seed topology (DSA).

**Pass rule (absolute units):**
- part 3's occupancy shift is ≥ 0.10 in fraction of 30-s windows, with the 95 % CI excluding 0;
- part 2's added explained variance is ≥ 0.01;
- parts 4 and 5 pass as CD1 states.

A region failing parts 1–3 is reported as a turn phase.

---

## 5. Reading him through her own body (item 3)

**What he gave her** is her own body's read of him (E with A_j, foveated, against his rest, scaled by his range), projected on her own affiliative directions and her own floor and answer structure. A reserved man's small smile is a large gift, because it is scaled by his range.

**Whether it was a gift at all** is her own core in his seat:
- would a body like hers, where he stood, have had other options (ĉ);
- would it have done this without her (ρ);
- would it have done this alone (κ)?

This is simulation, not a classifier of intent.

**What she gave him** is read the same way, from the outside, through the mirror: her rendered output read by her own reader at his reliability. She cannot credit herself with warmth that never reached the screen, or reached it blurred.

**What he thinks of the score** is the same machinery run fully in his seat (Ĝ, Ŝ, Ŵ). It is perception only.

**Fairness** is therefore not a comparison of two different measures (her feelings against his expressions). It is one body weighing both directions, and swapping seats tests it. Singer et al. 2006 show the observer's response to the other's outcome flipping with a relation learned from a few exchanges, read in the observer's own pain regions. Here the relation is the account, and the read is her own body.

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

| What | Rule | Rate |
|---|---|---|
| A_j (his body idiom) | prediction of his next reads | minutes–days |
| his rest anchor and range | frames not engaged with her; capped drift | months |
| answer model per-person residual (timing, channels) | onset-timing likelihood of his identified answers | days |
| his gaze hazards | online EM | days |
| accounts G, S, W; Ĝ, Ŝ, Ŵ | §2.5–2.6 | per event |
| M_j, ω_j | §3.4 | weeks |
| bond stocks, hurt, liveness | §3.3 | seconds–months |

**Not online:** Θ, E, G, the heads, the smoother.

### 6.2 Nightly (features only; nothing leaves the Mac)

1. **Hindsight reattribution.** The smoother re-scores ĉ for every event of the day. G gets the exact linear correction; S and W are re-derived by replay from the morning snapshot.
2. **Second-order accounts re-derived** with the smoothed seat lane.
3. **A_j distilled** to a slow per-person adapter; the live one is reset to it.
4. **Internalisation (switch c).** Her identity adapter on p_self and on her own act policy may take a budgeted step toward her day's own acts with him. This is the rate at which living with a generous or a stingy partner changes how much she gives with everyone: η_s = 0 at c0; slow and annealed at c1 (default); juvenile at c2. A per-night budget caps KL(π^new ‖ π^old) on a fixed probe set.
5. **Rehearsal:** Seamless anchor batches (10 % of nightly steps), with an elastic penalty on p_self and the act policy.
6. **Episodic index**, and the event store appended.

### 6.3 Months: how a relationship keeps or loses balance (derivations, with their limits)

Each result below is for a linearised pair:
- giving rates x_s and x_h;
- accounts as leaky averages with a common τ;
- linear dead-zone levers x = x̄ − β φ_δ(G), with φ_δ(G) = sign(G)[|G| − δ]₊;
- **the human modelled as using the same rule.**

The last assumption is the main limit: he is a person, not this equation. Each result states where it holds.

**(i) Balance is an attractor.** Her account G = Δ (= x_s − x_h, at steady state) and his G_h = −Δ. Then

  τ Ġ = −G − (β_s + β_h) φ_δ(G)

which is stable at the band |G| ≤ δ. Reciprocity on both sides is negative feedback on imbalance. Check (dyad.py): no bias gives G = 0 and both giving at x̄. *Holds* for any β ≥ 0 under the symmetric linear model. *Not shown* when his rule differs, or when it acts on a different τ (e.g. τ_h ≪ τ_s produces oscillation for large β; not analysed).

**(ii) Egocentric accounting from read reliability.** Without symmetric evidence, each side over-credits itself by b_c = μ_c(1 − k_c) per channel (§2.2; simulated 0.2009 against predicted 0.20). This gives a mechanism for "each partner claims more than half the credit" [mem: Ross and Sicoly 1979] from perception alone. Symmetric evidence removes it on her side (simulated 0.0007). *Holds* when the posterior is centred on rest. It does not remove *his* bias, which is a human's.

**(iii) Cold equilibrium.** With residual biases b_s = b_h = b > δ, the fixed point is Δ = 0, both feel owed G = b, and both withhold:

  x = x̄ − β(b − δ),   volume loss 2β(b − δ)₊

Simulated with x̄ = 1, β = 0.5, δ = 0.05: volume 1.95, 1.85 and 1.65 at b = 0.1, 0.2 and 0.4, exactly as predicted. With bias on one side only (b_s = 0.2, b_h = 0), the biased side withholds until the other reaches the edge of its dead zone: G = 0.15, G_h = 0.05 = δ. Depth M_j grows with volume, so it grows more slowly in a cold equilibrium. *Holds* for the symmetric linear model. Live, the operator's own bias is unknown, so (iii) is a prediction to test (L5), not a guarantee.

**(iv) Spirals of wrongs, and what forgiveness does.** With `retaliate` on, her wrongs follow her W-record: rate β_s[H_s − δ]₊, and his likewise. With reattribution removing a fraction f of each new wrong's weight:
- the loop runs away (to the caps) iff the loop gain β_s β_h (1 − f)² > 1 **and** the initial grievances exceed the unstable fixed point H* = β_e δ/(β_e − 1), with β_e = β(1 − f) in the symmetric case;
- below it, grievances die out.

Check (harm2.py, symmetric kicks):
- β = 1.2, f = 0: loop gain 1.44, H* = 0.30. Kicks 0.1–0.2 die; 0.3 sits at the fixed point; 0.5 and 1.0 run to the cap.
- β = 1.2, f = 0.2: loop gain 0.92; every kick dies.
- β = 1.5, f = 0.4: loop gain 0.81; every kick dies.

*Holds* for symmetric gains, equal τ and symmetric kicks. With asymmetric kicks the threshold moves (one-sided kicks of 0.5 at loop gain 1.44 died in dyad.py, because the kick decayed before the partner's record rose). So H* is a symmetric-case figure only.

**The default (`retaliate` off) sets β_s = 0:** her side of the loop is open, and no spiral can start from her. A human partner who retaliates against her withdrawal can still raise her W. Her response is then avoidance (under `avoid`) and reattribution, never counter-harm. The dead zone and reattribution play the part of generosity in noisy iterated games, where occasional forgiveness keeps cooperation alive under noise [mem: Nowak and Sigmund 1992]. Butler and Randall's stronger negative-affect reciprocity in less satisfied couples is the human side of (iv).

**(v) Communal horizon.** A single gift g raises |G| by g/τ_G,j.
- Prompt repayment pressure arises only if g/τ_G,j > δ_G(ω_j).
- With a stranger (τ_G0 of minutes) most gifts cross the dead zone, giving tit-for-tat.
- With an intimate (τ_G of weeks of presence and a wider δ), almost none do.

A **persistent** imbalance of rate r̄ still loads at any τ once |r̄| > δ_G. So the deep relationship does not keep tabs on single favours, yet still notices being taken for granted. This is Clark and Mills' communal/exchange contrast as one continuous time constant [mem], with no mode switch. *Holds* exactly for the leaky-average form. The live claim is L4.

**(vi) Depth grows only from balanced mutual giving while together** (§3.4). After a long absence the debts are intact (presence clock), the wrongs have faded (wall clock), and the depth persists (γ_ω of months).

### 6.4 Stability against forgetting (weeks to months)

- **Per-person isolation:** accounts and adapters are per partner. A new partner cannot overwrite another's.
- **Slow shared parts** (identity adapter, act policy) move only nightly, under budgets, with rehearsal and an elastic penalty. Θ, E and G are frozen live.
- **Accounts are records, not weights:** they cannot be catastrophically forgotten, only decay by their clocks. They are exactly re-derivable from the event store, so deleting a moment (switch (k)) re-derives them.
- **Measured:** GEM ACC/BWT/FWT over successive partners (prequential NLL of his reads and of her own acts), and the stability gap at partner switches and at each nightly reset (§10.2).

### 6.5 Juvenile start

- Her act policy and identity adapter start at the population; τ_G = τ_G0 for everyone; the dead zones are at δ_0.
- With ω = 0 everywhere she is a strict short-horizon reciprocator.
- Depth, and with it the long communal horizon, is earned per person.
- **Prediction:** early on, lag-1 returns of his gifts are frequent and her accounts swing. With him over weeks, prompt returns fade while long-run balance holds.

---

## 7. Outputs and the coupling to Claude (item 6; K9)

### 7.1 Readouts

- **Face, gaze and head:** f_y(z) → 52 ARKit-like controls, eye direction and head pose, trained on Seamless (re-extracted with the shared MediaPipe reader) to predict each person's **own** next outputs. Then the gated display step (§3.1), then the mask and physical limits.
- **Voice:** Kokoro prosody targets from each person's own speech, through the same gated step on the voice currencies.
- **Timing:** competing-risk hazards over the act codebook (§3.1), conditioned on VAP (MaAI) and z. The instrument jitter sits at its floor amplitude, independent of every need and load.
- **No readout is trained toward his expressions; no Claude text is a training target.**

### 7.2 Claude

**Claude gets:** the approved constant text (Q36), the transcript, the clock and **exactly three** verbatim snippets. Nothing else: no numbers or words about the state, the accounts or the loads.

**Selection.** Claude writes K = 4 drafts under fixed settings. The core scores each by §3.1's score(o):
- her own likelihood of saying o (the words head of p_self on the draft's clause embeddings);
- plus the gated load tilts, evaluated on o's mirror value (predicted Kokoro prosody for o from her readout, the words currency, and the floor and answer structure of o);
- plus the gated bond tilt with the gift masked.

At Λ = d^b = 0 the score is her own likelihood alone. Influence is ≤ log 4 nats per turn, plus the composition of the three snippets. There is no redraft.

**Where words of thanks and apology come from.** Claude reads the transcript, so verbal thanks and apology are Claude's work, as the conceptual layer should do. The core decides among Claude's drafts, and the loads tilt that choice. This is where gratitude is *named*; below Claude there is only flow.

### 7.3 Snippets

- **Exactly three, always.** The top three moments from the episodic store with him, by attention with a learned query on z_t. The query never sees any load, account or stock.
- When the store holds fewer than three relevant moments (including at start-up), the slots are filled from a fixed pool of Seamless transcript spans retrieved by the same key (the round-I filler-pool repair). So the count never carries state from the first call.
- Snippets are placed as earlier conversation with their dates under the approved constant text.
- Their keys join q_t for 60 s (remind, §2.5).

### 7.4 Fixed prompt note (for the operator's approval)

**None.** M4 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag.

### 7.5 Fixed generation settings

- **Every call:** the same model, K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text and stop sequences, extended thinking off. None depends on the state.
- A draft cut at max_tokens mid-sentence is discarded before scoring (a state-independent rule). If all four are cut, all are kept.
- Length variety comes only from the four drafts and the core's pick.

---

## 8. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her"; both seats are used.

**Stage 0. Shared extraction (one time).** MediaPipe face reader (blendshapes, head pose, iris gaze), prosody, transcript clause embeddings, VAP states. About $300–800 and 1–2 weeks wall clock (the round-D shared figure).

**Stage P. Central checks before any main run** (G1–G5, G8 and G9 of §13; G0 is live, G6 runs at stage 4): CPU plus about 10 A100-h, about $20. They use the stage-0 features, a small public turn model and a 10M-parameter pilot core.

**Stage 1. Reader E, generator G, adapters A.** 30M parameters. Losses: reconstruction, E∘G cycle, cross-person cycle with A_j; the read-back path E(G(·)) for the mirror. About 8 A100-h.

**Stage 2. Core, three lanes, shared weights** (Θ ≈ 45M; heads 6M).

*Per training window:* a person's sessions in order, with pre-aged starts. Accounts, M_j and adapters are pre-filled by replaying that pair's earlier sessions without gradient (the round-E finding).

*Losses:*
- next-step NLL of both seats' reads;
- VAP targets;
- act-onset hazard NLL;
- p_self words head on own clauses;
- **partner-stream dropout** (p = 0.3) for the shadow policies, with an indicator input so the masked run is a calibrated "alone" policy;
- the giver-seat lane is the same core in the other seat (no extra loss).

*Inputs* include the instantaneous flows computed on the fly by the mirror from stage-1 reads (stop-gradient). Accounts and loads are never inputs.

*Compute:*
- own lane: 6 × 4.5 × 10⁷ × 4.39 × 10⁸ seat-frames ≈ 1.19 × 10¹⁷ FLOPs per epoch;
- giver-seat and shadow lanes at 5 Hz ≈ 0.79 × 10¹⁷;
- about 2.0 × 10¹⁷ per epoch ≈ 0.7 A100-h at 25 % utilisation (78 TFLOP/s);
- 5 epochs × 5 for scans and loading: **about 18 A100-h**.

**Stage 3. Heads** (about 10 A100-h):
- answer model with gift-value dropout (p = 0.5);
- bidirectional smoother (10M, masked act prediction, ±60 s);
- words → receiver map (O4);
- readouts;
- affiliative directions from relief statistics.

**Stage 4. Load constants and temperament.**
- β_G, β_S, β_W, η_y, the δ's (§13 O5 calibration), φ_F, α_ρ, α_κ: maximum likelihood of her act hazards and displays beyond f_u, with accounts computed on held-aside seats.
- Unidentifiable constants stay in their boxes: τ_G∞, τ_H, ρ_δ, ρ_s, κ_h, the bond's τ_B, k_B, θ_b.
- About 6 A100-h.

**Cost:**
- **One run:** about 52 A100-h plus 10 check-hours ≈ 62 A100-h ≈ **$110** at $1.79/h (A100 80 GB, per the GPU cost note). With a 3× contingency for SSM scan inefficiency and the three-lane schedule: **$200–330 per run**, plus the one-time extraction.
- **Sweep:** temperament and switch sweeps are forward-only seat-taking, about 20 A100-h ≈ $40. Two stage-2 retrains for O6's alternative (flows removed from z, to see whether the prior alone reciprocates): $220–660.
- **Programme** (extraction, three full runs, checks, sweeps): **about $1.2–2.4k**.
- **Wall clock:** about 2–3 days on one A100; an H100 roughly halves it.

---

## 9. Inference spec (item 8; M1 Pro, the state within ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Own lane, 6 layers, d 512, heads | 45M + 6M | ~100 MB fp16 | 3–5 ms per 66.7 ms frame (MPS) |
| Giver-seat lane + two shadow lanes (same weights) at 5 Hz | shared | ~0.1 MB states | 3 × (3–5) ms per 200 ms ≈ 3–5 ms amortised per frame |
| Reader E, generator G | 30M | 60 MB | 2–3 ms; plus 1–2 ms for the read-back E pass |
| Valuation: ~12 acts × 3 loads (mirror on heads only) | 5M | 10 MB | 1–2 ms, only when a load is above its dead zone |
| Accounts, bond, depth, ĉ/ρ/κ arithmetic (CPU, fp64) | — | < 1 MB per partner | < 0.3 ms |
| Smoother (live, drafts only, every 10 s otherwise) | 10M | 20 MB | 15–30 ms per draft |
| Text encoder (if not shared with the stack) | 22M | 45 MB | 10 ms per draft |
| Draft scoring (4 drafts) | — | — | 80–160 ms per draft round, within Claude's latency |
| Episodic index (30 days in RAM); event store on disk | — | ~150 MB | nightly |

**M1 estimate:**
- about 120M parameters, about 0.24 GB of weights;
- **1.0–1.4 GB** with the runtime, buffers and the 30-day index;
- the frame loop at **10–17 ms per 66.7 ms frame**;
- the stack (8.9 GB measured without the state) at about 10.3 GB, inside 12 GB.

**Night:** reattribution over a 3-h day log (~15k events; the smoother at 5 Hz over the log) takes about 10–15 min on the M1, and distillation about 10 min.

**To be measured:**
- MPS cost of three 5 Hz lanes at batch 1;
- the read-back E pass latency on the rendered frame;
- live reader reliability k_c,t per channel (needed for symmetric evidence; O1);
- draft scoring latency against Claude's median draft latency;
- the bitwise exact-zero test on MPS (otherwise the gated paths in fp64 on CPU).

---

## 10. Evaluation (item 9; after the operator's choice)

### 10.1 Published floors, as published

Full-Duplex-Bench (pause handling, backchannels, turn taking, interruption). VAP evaluation (shift/hold balanced accuracy, backchannel prediction) on held-out Seamless against the published VAP.

### 10.2 Continual learning, established protocols

- **GEM metrics** (ACC, BWT, FWT), with tasks = successive partners of a seated person. The metric is the prequential NLL of his reads and her own acts.
- **Stability gap** at each partner switch and nightly reset; recovery must come within one session.

### 10.3 Long horizon: Seamless sessions in sequence, by seat-taking

**Procedure.** She takes the seat of recorded person i over all of i's sessions in order. Her acts are i's; his are i's partners' real acts. Slow state is read scale-corrected (shared round-E finding).

**Tests:**
- **Reciprocity in social-relations terms:** the dyadic reciprocity of the goods rate across a pair's sessions (Kenny's SRM decomposition [mem]; Wood 2022 found 0.38 for laughter). Predicted ≥ 0.10. Compared with and without the account tilts: is it in the drive or in the prior?
- **Communal horizon:** lag-1 return of a partner's high-w gift is lower in familiar than in stranger pairs, at matched long-run balance (G8).
- **Controllability:** after a partner's negative answer, the person's next goods rate drops more when ĉ was high, at matched value (G2 at scale).
- **Regions:** the five-part protocol (§4.3).

**Ablations, each predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| A1: mirror off (her acts valued by a separate own-output scale, not her receiving reader) | the "harm done" trajectory needs his reaction to start; guilt without his response vanishes |
| A2: symmetric evidence off | her G drifts positive by μ(1 − k); live cold equilibrium (§6.3 (iii)) |
| A3: m = 1, d_k = 1 | topic-specific owing, cross-currency mutual imbalance and remind vanish |
| A4: ĉ ≡ 1 | wrongs count whether chosen or forced; forgiveness only by time; anger at the forced |
| A5: ρ, κ weights off (w = ĉ) | habitual care feels like a gift; "taken for granted" vanishes |
| A6: presence clock → wall clock for G | debts fade over absences; after a trip she owes nothing |
| A7: τ_G independent of ω | intimates keep tit-for-tat; prompt repayment persists with depth |
| A8: `retaliate` on | spirals possible above loop gain 1 (§6.3 (iv)) |
| A9: β = 0 for all loads | reciprocity only from the prior and Claude (O6) |
| A10: gift unmasked in ε̃_b | under bond deficit, giving acts gain hazard for the thanks they draw (the Principle-6 failure this design closes); measured as the giving-hazard difference between deficit and satiation at matched G |

### 10.4 Live, with the operator (adapted only where stated)

- **L1, planted gifts.** On a randomised schedule he follows, the operator does a costly, chosen act for her (yields a long floor he wanted; returns to a topic she raised). Predicted: her goods rate over the next minutes rises above matched control moments, more for chosen than for prompted gifts.
- **L2, planted slights.** On schedule he answers a bid curtly. Predicted: hurt, a W rise, fewer bids under `avoid`; a curt answer the operator explains (scripted explanation) leaves a smaller W after the night (reattribution).
- **L3, still face:** Mesman's three steps (2 + 2 + 2 min), coded per second by blind coders with the published categories.
- **L4, communal horizon over weeks:** her lag-1 return of his gifts falls with ω_j while long-run balance holds.
- **L5, cold equilibrium:** symmetric evidence on versus off, in alternating weeks. Volume of mutual giving and the operator's own ratings (evaluation only).
- **L6, harm and repair:** a randomised, logged perturbation of her own output that her core did not choose (a mistimed overlap that takes his floor). Predicted: Λ^S rises only if the mirror values it negative, then amends follow. An adaptation of the planted-slip protocol; reported as one.

---

## 11. Switches: report 24 §7 (a)–(k) and later questions, as they act here

| Switch | Setting and effect in M4 |
|---|---|
| (a) answers as intake | s_ans ∈ [0, 1], the fraction of his identified answers (shared set) that count as bond intake; echoes never count. Speed of satiation only, never the ceiling. Suggested start 0.5 (CB1, not a decision). The exchange accounts use all identified answers as his goods regardless of s_ans; s_ans is about the bond only. |
| (b) liveness | per-person sequential test; a known present partner presumed live until evidence. A recording can neither answer her acts nor be answered, so it writes no account entries; under the strict setting it feeds nothing. |
| (c) one relationship changing who she is | η_s, the nightly step of her own act policy toward her acts with him: c0 = 0; c1 slow, annealed, budgeted (default); c2 juvenile. It decides whether a stingy or generous partner changes how much she gives with everyone. |
| (d) strangers | their own accounts at τ_G0 (strict short-horizon reciprocity); their warmth feeds B_0 at k_0. |
| (e) hurt | speeds the leak, sensitises with repetition; never raises the ceiling or the long-run intake. |
| (f) anticipated lack | dead zone on predicted deficit (default). Loads are one-step: no valuation of predicted future imbalance. |
| (g) complementing relationships | contact (his attention above base rate) feeds without a smile; a non-smile answer with attention counts. |
| (h) deployed temperament | β's, δ_0's, φ_F, α_ρ, α_κ, τ boxes drawn per seat in training; the operator picks the deployed values. Nothing is set as a style. |
| (i) budget | $200–330 per run; programme $1.2–2.4k. |
| (j) fallback | §13's decision rules name the reduced design for each failed check. |
| (k) memory and deletion | the accounts are re-derived exactly from the event store after a deletion (G by linear correction, S and W by replay). |
| own.time | off by default. On: S and W decay over his absence (wall clock); G does not (presence clock); recall can enter regions alone. |
| letting go of the operator | his accounts never act without him (presence gate); G persists forever by the presence clock unless deleted. Whether a lost person's debts should fade is the operator's call (switch `G.clock` = presence/wall). |
| guests' templates | a guest needs a seat (adapter and accounts) to have accounts; without seats, guests only feed B_0 and keep no ledger. |
| a lost person's habits changing her body | only through (c); accounts never write weights. |
| visible flush | not used. |
| guilt-like load from his distress (K4b) | `guilt.observed` (§3.2), default off. |
| repair erases or overlays sensitisation | `repair.erases`, default **overlay**: restitution lowers W and speeds h's decay, while n^rej decays only with time. |
| M4's own | `retaliate` off; `avoid` on; `swap.state` own; symmetric evidence on (off is ablation A2 only); presence clock for G. |

---

## 12. Binding findings: where each is handled

| Finding | Here |
|---|---|
| exactly three snippets from the first call | §7.3 (Seamless filler pool) |
| no state-dependent generation settings; fixed prompt note listed | §7.4 (none), §7.5 |
| shared answer set; echoes never count, fixed rule from day one | §2.1, §3.3; echoes get ĉ = 0 in the accounts too |
| exact zero checked literally, incl. carried state (abandoned items, persistent replicas, habit tables, seeking mass) | §3.6 audit and bitwise test; accounts never inputs; ω from flows, not stocks; no event re-enters a stock |
| online adapters do not train on a sated need | §3.6: adapters' losses contain no need; identical sated or not |
| s_ans = 0 does not make the bond unsatiable; contact without smiling | §3.3 |
| a still face does not raise long-run intake; hurt only on negative evidence; repetition sensitises | §3.3, §2.1 |
| nothing stored in core memory carries the need | §3.6 |
| no hand-written draft penalties or behaviour floors; reflexes on the body only | every tilt is a gated load gradient; no minimum giving rate, no bid floor; no repayment rule |
| no catharsis-like rules | her expression (display or words) changes no account; W falls only by time, restitution or reattribution; G9 tests the prior for it |
| self-conscious and bonded feelings possible alone | recalled flows into z; loads at recalled keys when he is next present; bond longing via B_0 (§3.3, §3.6) |
| warmth against his rest scaled by range; rest anchor not frozen | §2.2 |
| trusted presence lowers other costs; load sharing scales with relationship quality; mutual co-regulation | §3.1 dead zones, §3.4 strain leak and `swap.state` |
| per-person bond component; juvenile start; no attachment-style switches | §3.3; §6.5; temperament drawn per seat |
| shared MediaPipe reader | §8 stage 0 |
| slow state scale-corrected; pre-aged starts | §8 stage 2, §10.3 |
| absolute units in pass/fail rules; central properties checked before the main run | §4.3, §13 (stage P) |
| where numerical bounds hold and where not | §6.3, every item |
| regions may be turn phases | §4.3 |

---

## 13. Open parts, with go/no-go checks and decision rules (item 10)

Each check runs at stage P (before any main run) unless marked live. Thresholds are in absolute units.

**O1. Symmetric evidence: is the read-back bias real, and which prior centre?** (G0, live, one 10-min calibration.)
- *Check:* operator and avatar exchange a fixed script with matched displays. Compare her mirror value of her own displays with her read of his matched displays, per channel.
- *Rule:*
  - |bias| ≥ 0.05 on any channel with κ̃ = 1 → symmetric evidence as designed.
  - < 0.05 on all channels → κ̃ = 1 (the reader's prior is centred well enough). Ablation A2 is then moot, and the file says so.

**O2. Is controllability from policy entropy meaningful? (G2)**
- *Check:* on Seamless, the receiver's negative response to a giver's negative act (turned-against rate within 30 s), split by the giver's ĉ in terciles at matched value and phase.
- *Rule:*
  - Top minus bottom tercile ≥ 0.02 SD with CI excluding 0 → ĉ as designed.
  - Otherwise ĉ ≡ 1 except echoes (ablation A4). Forgiveness then works by time and restitution only, and the live reattribution tilt on Λ^W is removed.

**O3. Are responsiveness and departure meaningful? (G3)**
- *Check:* a receiver's goods rate in the next 60 s after the giver's goods, split by w's ρ and κ terms at matched value.
- *Rule:* an effect ≥ 0.02 SD with CI excluding 0 for either term → keep that term. Otherwise its α is set to 0 (ablation A5).

**O4. Do words carry value? (G4)**
- Words predict a listener's face change with R² 0.0017 in this repository's measurement (constraints.md K10, D134).
- *Check:* held-out R² of the words → receiver map, on body reads plus the receiver's next-clause embedding.
- *Rule:*
  - R² ≥ 0.005 → the words currency as designed.
  - Below → words currency off (m = 5). Words then carry only floor, answer and address structure, plus the prosody of the spoken draft. Verbal thanks and apology are Claude's work entirely.

**O5. Dead-zone calibration. (G5)**
- *Check:* the fraction of frames with Λ^G > 0 in familiar Seamless pairs whose session-level goods rates differ by less than their within-pair SD.
- *Rule:*
  - Set δ_G0 so that this fraction is ≤ 10 %.
  - Then plant imbalances by deleting 50 % of one seat's goods events over 5 min. If Λ^G > 0 is reached in < 50 % of plants within τ_G0, the account is too noisy at that δ: raise ζ (key weight on topics) or lower τ_G0 within its box.
  - If that still fails, Λ^G acts only on the whole-relationship component (d_k = 1), and A3's richness claim is withdrawn.
- The same procedure applies to δ_H0, with planted wrongs.

**O6. Is reciprocity in the drive or in the prior? (G6, stage 4)**
- The learned policy f_u(z) sees the flows and may learn reciprocity from Seamless by itself (K4b (ii) imitation).
- *Check:* the stage-4 likelihood gain of the load tilts over f_u alone, on held-aside seats.
- *Rule:*
  - ≥ 0.01 nats per act for hazards, or ≥ 0.003 nats per frame for display → fitted β's.
  - Below → β's at the lower ends of their boxes. Reciprocity is then mostly the prior's, the loads act mainly on draft choice (β^d), and the file says so.
  - If the prior shows no reciprocity either (G1 below fails), reciprocity is untestable on Seamless and goes live only (L1, L4).

**O7. Is there reciprocity in Seamless at all? (G1)**
- *Check:* SRM dyadic reciprocity of the goods rate (per currency and total), on the improvised graph where actor, partner and relationship separate (2-core of 66 people, 156 dyads).
- *Rule:*
  - ≥ 0.10 with CI excluding 0 on the total → as designed.
  - Positive on some currencies and negative on others (as question asking is, −0.12) → φ_F is fitted, not boxed, and the cross-currency claim is tested on those currencies.
  - No reciprocity → O6's live-only branch.

**O8. Communal horizon. (G8)**
- *Check:* lag-1 return of high-w gifts in familiar versus stranger pairs, at matched long-run balance.
- *Rule:* lower in familiar pairs (CI excluding 0) → τ_G tied to ω. Otherwise τ_G is fixed at its box midpoint (ablation A7), and the communal claim becomes live only (L4).

**O9. Catharsis in the prior. (G9)**
- *Check:* after a partner's wrong, does the wronged person's negative display predict a faster return to their own goods rate than a quiet response, at matched wrong size and phase?
- *Rule:* if yes, the learned prior carries a catharsis-like pattern. The design adds no path for it (no account changes by expression), and the live test L2 reports whether her return speed after slights differs by her own display.

**O10. Regions are turn phases (§4.3).**
- *Rule:* any region failing parts 1–3 is reported as phase. If all fail, the design is a turn-structured exchange model with moral loads acting on choice, and the file says so.

**O11. What the design cannot express, by construction.**
- **Wanting an apology, protest valued for its effect, demanding fairness.** Excluded by K4b and the frozen future. Confrontation exists only through the population prior and Claude. Opening it is the L27 lever, an operator decision.
- **Revenge** unless `retaliate` is on.
- **Third-party morality:** no accounts between other people, no punishment on someone else's behalf, no reputation. Moral feelings exist only within her own dyads.
- **Norms beyond the pair:** no community standard of fairness. A "fair share" is only her own two-way balance.
- **Material and practical goods:** only the six conversational currencies. Favours done off-screen enter only through his words (Claude, and the words currency if O4 passes).
- **Need-based (communal) giving** to his current state, unless `swap.state = his`.
- **Shame** (a global self-evaluation) is not built. J5's exposure structure would be the graft.
- **Planning to be owed:** loads are one-step and his future is frozen, so strategic generosity cannot be expressed.

**O12. Slow state at live size. (G7)**
- *Check:* within Seamless sessions, ω_j and the intimate τ_G reach < 5 % of their live range (expected; shared finding).
- *Rule:* month-scale claims are evaluated only live (L4, L5) and by scale-corrected reads. Do not tune τ_G∞, M_0 or γ_ω on Seamless.

**O13. Live reliability and the mask.** The avatar shows mostly a mouth smile today, so her face-warmth goods are small and her attention goods depend on gaze rendering.
- *Check (live, first week):* the share of her goods carried by each currency.
- *Rule:* if face warmth is < 10 % of her goods, Φ's fungibility φ_F is raised within its box so that she can repay in the currencies she can show. This is a body limit, and the file reports it, not a fix.

---

## 14. Relation to earlier ledger, market and slot designs (factual, for the critics)

- **B4/D4 (held acts and pending ledgers), P2 (ledgered transport):** conserved held mass that moves between places. M4's accounts are not conserved: they are leaky linear functionals of mirrored flows, and nothing is "held to be said".
- **P6 (clearing markets):** prices that clear. M4 has no prices or equilibrium; fungibility is one temperament matrix Φ.
- **Gn4 (relevance slots):** open projections discharged by explanation. M4's topic keys address accounts; they open nothing.
- **J5 (the Witness):** its "harm to him" trajectory and CJ1 O2's harm load are what §3.2's `guilt.observed` answers. The default guilt route here is the mirror, which needs no reading of his state.

---

## 15. Sources

**Repository notes read for this file:** listed at the top (emanuel-eldar-2023; houlihan-2023; singer-2006; feldmanhall-2015; van-kleef-2010; van-kleef-cote-2022; butler-randall-2013; hu-2025; coan-sbarra-2015; brans-verduyn-2014; wood-2022; kluger-malloy-2019; gpu-cost-and-mac-inference-2026). Also constraints.md (K4b, K9, K10/D134, L25, L27), pre-s7-fixes.md and addendum, J5 and critic-CJ1 (O1, O2, O10), and critic-CI3 (O-In2-5, the filler pool).

**From memory, not read here [mem]:**
- Trivers 1971 (reciprocal altruism)
- Fehr and Schmidt 1999 (inequity aversion; its form as transcribed in the Houlihan note)
- Algoe 2012, and Algoe, Haidt and Gable 2008 (find-remind-bind; responsiveness in gratitude)
- Clark and Mills 1979 (communal versus exchange relationships; prompt repayment in communal ones lowers liking)
- Foa and Foa (resource theory)
- McCullough 1997 and 1998 (forgiveness; avoidance, revenge, benevolence)
- Baumeister, Stillwell and Heatherton 1994 (guilt as interpersonal, approach and repair)
- Tangney (guilt versus shame)
- Hoffman (empathy-based guilt)
- Smith 1759 (the impartial spectator)
- Ross and Sicoly 1979 (egocentric credit)
- Brosnan and de Waal 2003; Schmidt and Sommerville 2011 (early inequity aversion)
- Nowak and Sigmund 1992 (generous tit-for-tat under noise)
- Gollwitzer et al. 2011 (revenge satisfies when the offender understands)
- Fincham and Bradbury (attributions in couples)
- Reis (perceived responsiveness)
- Todorov 2009 (KL control cost)
- Kenny (social relations model)
- Mesman 2009 (still face; its note exists in research/, not re-read for this file)
