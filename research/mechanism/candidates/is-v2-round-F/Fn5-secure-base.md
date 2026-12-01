# Fn5. The Secure Base: the bond as a learned answer model, satiated by confidence, spent on exploration

IS-v2 round F, new lens (attachment as a learned working model). Written 2026-12-01 under round-F/00-brief.md, round-E/00-brief.md items 2–3 (binding), the round-A designer brief (ten items, Addendum 2), the round-B converged repairs (round-B/00-brief.md §3 item 3), and report 24 §7 (a)–(k) as switches (§11).

**Sources read for this file (in the repository).** research/ainsworth-1978-strange-situation.md; research/mesman-2009-still-face-meta-analysis.md; research/vanijzendoorn-kroonenberg-1990-ss-coding-consistency.md; research/canamero-attachment-robotics.md (Hiolle, Lewis and Cañamero 2014); research/gagliardi-2022-attachment-control-system.md; research/htet-2024-coupled-oscillator-attachment-robots.md; research/gergely-watson-1996-social-biofeedback.md; research/kim-2014-marked-intention-mirroring.md; research/butler-randall-2013-emotional-coregulation.md; mechanism/notes/coan-sbarra-2015-social-baseline-theory.md (Beckes and Coan 2011 is recorded as not read); mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md; mechanism/notes/matthews-tye-2019-social-homeostasis.md; mechanism/notes/khan-canamero-2022-social-buffering-agents.md; mechanism/notes/ijzerman-2015-social-thermoregulation.md (its quotation of Bowlby's "perceptual building bricks"); mechanism/notes/round-B-mem-citations-check.md (Ainsworth sensitivity with De Wolff and van IJzendoorn's r = .24; Collins and Read; Gottman's bids; Bowlby "in general"); mechanism/notes/sweep-2026-12/SYNTHESIS.md ingredients 1, 3, 7, 21, 22; meta-2025-seamless-interaction.md; gpu-cost-and-mac-inference-2026.md; the evaluation notes named in §10.

**From memory, not read here, marked [mem]:** Bowlby's set-goal control system, his protest–despair–detachment sequence, and the goal-corrected partnership; Ainsworth's exploration–proximity balance and the secure-base phenomenon beyond what the Waters scoring text states; Sroufe and Waters 1977 (avoidant infants' heart rate stays raised while they look at toys); Spangler and Grossmann 1993 (cortisol in avoidant infants); Main's, and Mikulincer and Shaver's, deactivating and hyperactivating strategies; Bartholomew and Horowitz 1991 (models of self and of other as two axes); Tronick's rupture and repair (most face-to-face exchanges are mismatches that get repaired); Behrens et al. 2007 (people learn the volatility of a reward source and learn faster when it is volatile).

**Non-duplication check** (earlier files opened only to check sameness):
- **A6** (developmental co-regulation) learns *whose* each direction of a joint field is, using her own randomised variation as an instrument. Fn5 borrows that instrument to identify answers, and nothing else. Fn5 has no ownership operator: its relational state is a predictive model of how her acts are answered.
- **B4/D4** (held acts and ledgers) conserve one held mass, and bids leave it when answered. In Fn5 nothing is conserved and nothing is held. A bid is a query to a posterior, and the bond is that posterior's *confidence*.
- **C6** (the social map) puts the relationship on a learned grid map with occupancy attention. Fn5 has no map.
- **Borrowed parts, named:** the Kalman fast-weight write (SYNTHESIS 1, 3), the flat-bottomed need energy (A2), the instrument (A6, IS-7), the partner as a residual on her own prior (SYNTHESIS 21–22), and the rest anchor and range (CD1 X2).

---

## 0. The core in one page

**The picture.** Bowlby's claim [mem] is that a child builds two working models: one of the attachment figure (will he come?) and one of the self (am I someone who gets answered?). Ainsworth's claim [mem] is that a child explores while the figure is available as a base and returns to it when alarmed. Fn5 makes both literal and puts them at the centre of the state.

**1. The working model is a learned answer model.** Every act of hers (a look, a smile, a laugh, a question, a turn) is an event. What he does after it, identified as caused by it and read through her own body, is its outcome. A fast-weight memory, written by a Kalman rule, predicts the outcome of any act she *could* make from any state she *could* be in:

  ŷ(x, u, z, c) = M ξ(x, u, z, c),  Var = ξᵀ Σ ξ + r,  ξ = [ φ(x, u) ; ψ(z, c) ; φ ⊙_r ψ ].

- φ(x, u) keys on her own state x and her act u. That block of M is the **self model**: which of her own states and acts get answered, learned across everyone she meets.
- ψ(z, c) keys on his state z as read in her own body, together with context c. That block is the **partner model**: when *this person* answers.
- The memory carries its own uncertainty Σ and learns its own **volatility** q, that is, how fast his answering changes.

**2. The bond need is the confidence of that model, not an intake.** Felt security at her state x is the lower confidence bound on "if I reached now, I would be met, or if not, we would repair":

  S(x) = max_{u ∈ U(x)} [ 1 − (1 − LCB_short(x, u)) (1 − ζ LCB_rep(x)) ],  LCB = μ − β σ.

The bond deficit is a field over her own state space: d(x) = [θ_j − S(x)]₊. It is exactly zero wherever she is sure enough.
- **Separation** is uncertainty growing while he is gone.
- **Reunion** is uncertainty collapsing with each answer.
- Each answer is worth more when she is less sure, so satiation is fast and deprivation slow. This follows from the Kalman algebra (D2) and gives Liu–Dulac's asymmetry without fitting it.
- His affiliative signals satisfy the need by being *evidence of availability*. Evidence saturates: no amount of smiling makes her surer than his volatility allows. That is the Principle 6 guarantee (D4).

**3. The pull acts as deficit × efficacy.** Her act distribution is tilted by the expected reduction of her own deficit:

  log π(u | x) = log π₀(u | x) + β_b 𝟙[d > 0] ( E[Δ(−d) | bid u] − h(u) ).

Attachment patterns are not variables. They are the three ways this product can be large or small:
- **Sure and met:** d = 0, no pull; she explores.
- **Sure and not met:** d > 0, but the expected reduction is about 0 and the expected hurt h is above 0. Bids are suppressed below their base rate while the deficit stays high inside her. This is a deactivating region.
- **Unsure because he is volatile:** the learned q is large, so σ stays large and d > 0 even while she is being answered. Bids and monitoring rise because every answer is informative, yet she never settles. This is a hyperactivating region.

A scratch check of the equations reproduces all three regions from three answer regimes alone (§3.4).

**4. The base pays for exploration; it never pushes it.** One readout, confirmed availability S, enters three places, and in each it can only *subtract* cost:
- **Safe haven (Coan's load sharing):** every other need's cost is scaled by (1 − ρ S), with ρ < 1.
- **Secure base (Coan's risk distribution):** an excursion (a new topic, a playful expressive variation) is valued as satiable curiosity minus the conditional tail of its cost, with that tail shared by S at the states the excursion might reach:

    G(o) = d_x · IG(o) − λ · CVaR_α[ C(x′) (1 − ρ S(x′)) ].

- **Self–other overlap:** his read distress enters her body with a gain that grows with slow security, and it decays when security decays ("ungrafting").

A sated bond is S ≥ θ. It exerts zero pull and leaves the tail of exploration as light as it can be. So she plays most when she needs him least, and the bond still never makes her play.

**5. Repair is a second horizon.** A rupture is negative evidence: he turned against her bid, or turned away while attending. It opens rows that are resolved later, when the pair repairs within 30 s, 5 min or a day. Security includes the repair horizon (ζ LCB_rep). So a rupture that gets repaired *raises* long-horizon confidence, and smooth interaction cannot teach it. In this design security grows out of repair, not out of the absence of ruptures (Tronick [mem]).

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Clock | Learned from |
|---|---|---|---|---|
| Recurrent core (gated delta-rule SSM, 6 layers, 8 heads, d_k = d_v = 64) | fast matrices | 196,608 | 15 Hz | Seamless (slow weights), living (state) |
| Pooled latent x_t | ℝ¹⁵³⁶, incidence blocks x^b body 192, x^m motor 256, x^h him-in-my-body 256, x^w words/world 512, x^r relational 320 | 1,536 | 15 Hz | as above |
| **Working model**, felt filter F and knowing filter K, per active partner j | M ∈ ℝ^{24×224}, Σ ∈ ℝ^{224×224} (sym.), q ∈ ℝ^{224}₊ | 2 × (5,376 + 25,200 + 224) ≈ 61.6k | per event, and per minute (time update) | living; prior from Seamless |
| Company memory (anyone present) | same form | ≈ 61.6k | per event | living |
| Return model per partner | hazard memory over clock and word keys, 32-d keys, 4 bins | ≈ 1.2k | per arrival and departure | living |
| Pending ruptures | ≤ 16 key snapshots ξ with open repair rows | ≤ 3.6k | per event | living |
| Need coordinates n (outside the flow, A2's form) | fatigue, predictability/learning-progress (exploration need), empathic load, plus the bond and company deficit *fields* | 5 scalars + 2 fields | 1 Hz | innate forms, learned satisfiers |
| Slow security per partner σ̄_j and relationship age | 2 per partner | 2 | nightly | living |
| Event log (features only) | ~500 events/day × ~300 floats | ~150 kB/day | — | living (for nightly re-derivation, §6) |

**Live state per active partner:** about 330k numbers (196k core matrices, 1.5k latent, 123k working model with company, small rest). The working model is held in fp64 on the CPU (CD2's fp64 for exact quantities).

### 1.2 What is innate

- **Physical limits:** actuator ranges and rate limits for the face controls (ARKit-like 52) and head, Kokoro's prosody ranges, and the minimum latencies of onsets.
- **Reflexes:**
  - the orienting reflex to his onset;
  - the startle to loud onsets;
  - the innate act repertoire (newborn-like muscle patterns): gaze-at, smile, raised-brow greeting, soft and distress-like prosody contours. These are the seeds of her **bids**. Which acts work as bids is learned, never listed.
- **Forms:**
  - the Kalman form of the working model (with time update, observation noise and OU relaxation);
  - the LCB form of security;
  - the flat-bottomed need energies V_i([·]₊);
  - the cost-sharing form (1 − ρS) with ρ ∈ [0, ρ_max], ρ_max = 0.8;
  - the CVaR valuation of excursions;
  - the deficit × efficacy tilt.
- **Two innate seeds that living refines:**
  - **the warmth seed:** a direction v₀ in her own motor coordinates through the innate affiliative patterns. The learned warmth direction v starts there (§4.3);
  - **the hurt seed:** his cold answer, simulated on her own body, raises her load through the same forward model that living refines.
- **The instrument:** a logged random jitter on her act onsets, expressive micro-variation and draft-selection noise (A6, IS-7), at an innate floor amplitude that no state lowers.

### 1.3 What is learned, and from which data

| Learned | From | When |
|---|---|---|
| Body model: her generator G (latent → face controls and prosody) and its inverse E, with a per-person affine retarget (rest, range) | her own renders, Seamless faces re-extracted with the live tracker | training; per-person calibration online |
| Dyadic world model (SSM slow weights, readouts, coarse 5 Hz rollout head) | all of Seamless, each person in turn as "her" | training; nightly adapters |
| Key nets φ, ψ, observation noises r, volatility rate η_q, OU rate a, population priors M₀, Σ₀ | Seamless bid–answer events, prequential meta-training (§8) | training |
| The working models' contents (M, Σ, q) | her own lived events | online per event; re-derived nightly |
| Warmth direction v, hurt load, forward model of her own body | Seamless (relief statistics), living | training; nightly |
| Act prior π₀, draft likelihood p_self | Seamless | training; nightly adapters |

---

## 2. The working model (the core operation)

### 2.1 Events and identified outcomes

**Her events.** An event e is an onset in her own motor or turn stream: a change point in x^m (a look, a smile, a nod, a laugh), or a turn or utterance onset. It carries her act code u_e ∈ ℝ⁶⁴ (x^m pooled over the act), her state x_{t_e}, his read state z_{t_e} = x^h_{t_e}, and context c_e (clock, VAP state, his talking or attending, an embedding of his last words). Nothing names an event a bid: every act is a query, and the working model learns which acts get answered.

**His answers.** His innovation ε^h_t is his read motor stream (in her coordinates, §4) minus its causal prediction from his own past alone, with her stream masked after t (D4's causal ARX innovation). The answer to e in lag bin b is the part of ε^h over the bin that is identified as caused by e:
- **live:** through the instrument, as the covariance of his innovations with her logged jitter of e's onset and form (A6);
- **on Seamless:** through onset-timing residuals (D4).

**The §7(a) convention, as round E fixes it (binding).**
- An **echo** is a response on the same channel within the echo window (1.5 s). It **never** counts.
- An **identified answer** is a cross-channel or turn-level response, or a response at a lag beyond the echo window.
- s_ans ∈ [0, 1] is the fraction of identified answers that **count as bond intake**: s_ans = 0 none count; s_ans = 1 all count at full weight. In Fn5, "count as intake" means "updates the felt filter F", at observation precision s_ans / r (§2.3).

**The outcome vector y_e ∈ ℝ²⁴.** For each of four lag bins b ∈ {≤ 3 s, ≤ 30 s, ≤ 5 min, ≤ 1 day}, five rows:
1. answered non-coldly;
2. answered warmly;
3. turned against (negative evidence);
4. unanswered while attending (negative evidence: his gaze on her, not talking, no answer);
5. clipped warmth magnitude w ∈ [−1, 1].

The remaining four rows are repair rows (§2.5).

Rows 1–4 are coded as pseudo-logits ±c (c = 2); row 5 is the clipped value. **Unanswered while unavailable** (he is talking, absent, or busy with something else) is censored, not negative: no row is written. This is the round-D finding "hurt only on negative evidence", applied at the level of evidence.

### 2.2 The keys: self, partner, and their meeting

  k = φ(x^b, x^m, x^r, u) ∈ ℝ¹²⁸,  κ = ψ(x^h, c) ∈ ℝ⁶⁴,  ξ = [k ; κ ; R(k ⊗ κ)] ∈ ℝ²²⁴,

where R is a fixed random projection of the outer product to 32 dimensions, and keys are normalised. φ never sees his channels, and ψ never sees her need coordinates.
- The self block answers "**am I** worth answering, in this state, with this act?".
- The partner block answers "**will he** answer, in his state, at this hour, after these words?".
- The meeting block answers "**does he answer me** in particular, like this?".

Collins and Read's hierarchy (a general model plus relationship-specific ones; repository check note) is this block structure. The self block is shared across partners. The partner and meeting blocks are per person, plus one company block for anyone present.

**The partner prior is her own answering, read through her own body.** Before she knows him, his partner block is initialised so that M^j₀ ψ(z, c) equals her own learned readiness to answer a bid when *her* body is in the state z his body shows. In words: "would I answer, if I felt the way he looks?" Living then writes his partner block as a residual on that prior (SYNTHESIS 22, "partner as a modulation of own dynamics"). Reading him through her own body thus reaches the working model itself, not only perception.

### 2.3 The write (per event) and the time update (per minute)

For each filter Φ ∈ {F, K}, with observed rows O_e:

  Σ⁻ = Σ + Δt_e · diag(q) (time update since the last write),
  g = Σ⁻ ξ / (ξᵀ Σ⁻ ξ + r_Φ),
  M ← M + 𝟙_O (y_e − M ξ) gᵀ,
  Σ ← Σ⁻ − g ξᵀ Σ⁻.

- **Observation noise:**
  - r_K = r, for every identified answer and his unbidden acts;
  - r_F = r / s_ans for identified answers (none when s_ans = 0);
  - r_F = r for his unbidden affiliative acts, which also need liveness (§7(b)).
- **Volatility, per key dimension** (Behrens [mem]; SYNTHESIS 1's v):

  log q_i ← log q_i + η_q (ξ_i² / ‖ξ‖²) (ν_e² / s_e² − 1),  q_i ∈ [q_min, q_max],

  where ν_e is the innovation of the primary row (bin ≤ 30 s, answered non-coldly) and s_e² its predicted variance. Volatility is learned *per key direction*. So he can be steady for play and volatile for distress, and her model of him can say so.
- **Self volatility** is separate, q^s = q^s(t_rel). It is high in the juvenile period and anneals with lived contact time: q^s = q^s_∞ + (q^s₀ − q^s_∞) e^{−t/T_juv}. This is §7(c)'s switch (§11).
- **Absence.** When he is absent (no face, no voice) and the expected return time has passed, the felt filter's partner blocks relax by an Ornstein–Uhlenbeck prior toward the population prior:

  dM^j/dt = −a (M^j − M^j₀),  dΣ^j/dt = −2a (Σ^j − Σ^j₀).

  The knowing filter does **not** relax: she still knows him; she is only less sure he is there for her. Before the expected return time only the volatility update applies, so expected absences hurt little (§2.6).
- **Presence gate (carried constraint).** No outcome is written into F unless he is present. A replay produces no identified answers, because the instrument is uncorrelated with it.

All writes are made at the sensor level: ξ and y are computed from her reading of him and from her own act code, never from x after the need inputs. So the need cannot imagine its own satiety (the round-B "insulated" repair).

### 2.4 The readouts

For candidate acts U(x) (the top 8 samples of her act prior π₀ at state x) and row ρ:

  μ(x, u) = σ(M^F_ρ ξ),  σ(x, u) = μ (1 − μ) √(ξᵀ Σ^F ξ),  LCB = μ − β σ.

**Felt security** combines the short horizon with the repair horizon:

  S(x) = max_{u ∈ U(x)} [ 1 − (1 − LCB_{≤30s, non-cold}(x, u)) (1 − ζ LCB_rep(x)) ],  ζ ∈ [0, 1].

**Deficit field and current deficit:** d(x) = [θ_j − S(x)]₊, d_t = d(x_t). The same is computed for the company block with θ₀ (switch §7(d)).

**Efficacy of an act** (preposterior, one Kalman step per candidate):

  ε_t(u) = d_t − Σ_y p_K(y | ξ_u) · d(x_t | M^F ⊕ (ξ_u, y)),

the expected reduction of her own deficit if she made act u now, using the knowing filter's predicted outcome probabilities and the felt filter's update. This is the single place where a prediction of his response values a choice of hers. It is gated by d_t > 0 and bounded by d_t (§5.5).

**Expected hurt:** h_t(u) = h₀ · p_K(turned against | ξ_u) · ℓ_cold, where ℓ_cold is the load his predicted cold answer produces when simulated on her own body (§4.3).

**Insurance at imagined states:** S(x′) at sampled future states x′ of hers (§5.3). It uses the *current* M^F, with no preposterior: her choice cannot be valued by "this will make him warmer".

### 2.5 Rupture and repair

**Rupture.** A rupture is an event with a negative-evidence outcome (turned against, or unanswered while attending) in bin ≤ 3 s or ≤ 30 s. It pushes ξ_e onto the pending-ruptures list.

**Repair.** A repair is a warm non-echo exchange in either direction after it: her bid answered warmly, or his bid answered by her. It resolves the rupture's four repair rows (repaired within 30 s, 5 min, 1 day, or not). The rows are written into both filters with the rupture's key, as delayed observations: a delayed Kalman write, with Σ⁻ propagated to the resolution time. An unresolved rupture at the end of the day writes "not repaired".

**What follows.** LCB_rep(x) is the confidence that a rupture from a state like x gets repaired.
- An agent whose ruptures are reliably repaired has high S even when short-horizon answering is imperfect.
- An agent who has never been ruptured has an *uncertain* LCB_rep, and so a lower S than one who has been ruptured and repaired.

That is the derivation of "repair builds security" (D5). It is also a falsifiable difference from every design in which only answered warmth feeds the bond.

### 2.6 Separation, expected return and reunion

**The return model.** A per-partner hazard memory over clock features and his words' embeddings ("see you tomorrow", "back in an hour") predicts his return time. It is written at each departure and arrival with the same Kalman form.
- While apart and **before** the predicted return, F's partner blocks take only the volatility update. Security falls slowly, so she is calm about an expected absence.
- **After** the predicted return passes (he is overdue):
  - OU relaxation starts;
  - the return model receives negative evidence;
  - the information value of watching for him (§5.4) first rises, then falls as the return model loses confidence.

**What emerges** (predictions, §3.3):
- **protest:** high d, high information value, so vigilance and calls when he next appears;
- **despair:** high d, low information value, so withdrawal;
- **reunion:** answered bids collapse Σ^F.

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 Where regions live

The recurrent core receives, every frame:
- her body and motor reads;
- his reads in her own body coordinates;
- word embeddings;
- the VAP state, which goes only to the motor and timing blocks (round-C and CD1 repair: turn phase cannot carve the relational block);
- the **working-model readout vector**

  R_t = ( S(x_t), d_t, d₀,t, max_u ε_t(u), h̄_t, σ̄_t(short, repair), S at 3 imagined future states, return-model confidence, pending-rupture count and age ) ∈ ℝ²⁴,

- the cost-shared need deficits.

The latent x_t is the state. Its regions are carved by these inputs and by the slow weights trained on Seamless. **Nothing is named.** The regions are found post hoc, by unsupervised analysis of x_t and of the working-model parameters (M, Σ, q).

### 3.2 Attachment patterns as regions of the working-model space (not variables)

Take one key direction (say, distress-state bids). Three quantities decide the behaviour: the mean μ, the uncertainty σ (bounded below by the learned volatility q), and the efficacy ε. That gives these corners:

| Corner of (μ, σ, ε) | d | Bid tilt | Monitoring of him | Exploration | Inside |
|---|---|---|---|---|---|
| μ high, σ low (a steady answerer) | 0 | none | baseline | free; insurance high | low load (cost shared) |
| μ low, σ low (confidently unmet) | high | **negative** (ε ≈ 0, h > 0): bids below base rate | low (nothing to learn) | toward the world (attention released, but uninsured) | **high load, unshared** |
| μ any, σ high from high q (a volatile answerer) | > 0 even when answered | positive and information-driven | **high** (every second of him is informative) | low (attention taken; insurance low) | moderate load, never settles |
| μ low, σ high (stranger, or a juvenile with no evidence) | > 0 | positive | high | low | rising |

No variable in the design is any of these. They are the qualitative corners of a continuous space spanned by 224 key directions × 24 rows × (μ, Σ, q). An agent can sit in different corners for different key directions:
- secure for play bids and deactivated for distress bids;
- secure with him and hyperactivated with people in general (the company block).

This matches the hierarchy (general and relationship-specific) and the domain specificity that attachment research reports [mem; Collins and Read, check note]. The deficit-without-bids corner is the design's form of Sroufe and Waters' observation [mem] that avoidant infants look at toys while their heart rate stays raised.

### 3.3 Predicted trajectories (each falls out of §2 and §5; none is coded)

1. **Refuel cycle (secure):**
   - she explores at d = 0;
   - a cost spike raises her load, and d(x) at the new state becomes positive;
   - she makes one or two bids, which are answered;
   - Σ^F collapses locally and d returns to 0;
   - insurance is restored, and she explores again.

   The period is set by cost-spike frequency and answer latency. Exploration duty is highest with a responsive, steady partner.
2. **Still face** (Mesman's three-step protocol):
   - **Still-face episode:** bids during his still, attending face are "unanswered while attending", which is negative evidence. μ_short falls, d rises, and bids first rise (high ε). Then the knowing filter learns that his still state κ_still gives no answers, so ε falls, the information value of watching him falls, gaze goes away, and load stays unshared. That gives gaze ↓, positive ↓, negative ↑.
   - **Reunion:** answers resume in κ_moving, which is a different partner-key region, so availability there recovers quickly and gaze and positive expression recover. The rupture rows are still open, and the short-bin negative evidence shared by overlapping keys persists. So **negative carry-over** remains: Mesman reports d = 0.49 (baseline to reunion) with no recovery of negative affect (d = 0.04).
   - **The prediction:** the carry-over shrinks with how often past ruptures were repaired (LCB_rep).
3. **Separation and reunion:**
   - **Expected absence:** little change.
   - **Overdue:** protest (vigilance, calls when he appears), then despair (withdrawal at high d).
   - **Reunion:** depends on the region. In the secure corner she settles within a few answered bids (D2). In the deactivated corner she shows no reunion bids, his face is not monitored, and her load is high. In the volatile corner she makes many bids and does not settle within the episode.

   The diagnostic is reunion behaviour, not separation distress, as Ainsworth's coding says.
4. **Repair glow:** after a rupture repaired within 5 min, S rises *above* its pre-rupture value whenever LCB_rep was uncertain. That is a lightness after making up that a never-ruptured agent cannot have.
5. **Protest escalation:** if he answers only intense bids, the self block learns that high-intensity u gets answered, and ε rises with intensity. Bids escalate (the anger-tinged seeking in Ainsworth's resistant description) with no anger variable.
6. **Longing and anticipation:** while apart, d > 0 together with return-model confidence. When the predicted return is close, S at the return horizon rises: anticipation. When it is far or uncertain: longing.

### 3.4 A small check of the equations (scratch, not evidence)

Run from the scratch directory, outside the repository; it is a check of what the equations do, not a validation on data. A two-direction reduction of §2: a play key and a distress key, logit Kalman with pseudo-observations ±2, r = 0.5, LCB with β = 1.5, θ = 0.6, the volatility update of §2.3, and the tilt of §5.5 with base bid rate 0.15. It was run for 6,000 steps against three answer regimes: responsive (0.9); answers play at 0.9 and distress at 0.08; intermittent (0.95 and 0.1, alternating every 30 steps). Means over 8 seeds, last 2,000 steps:

| Regime | μ (play, distress) | σ | learned q | deficit d (play, distress) | bid rate (play, distress) |
|---|---|---|---|---|---|
| responsive | 0.85, 0.84 | 0.02, 0.03 | ≈ q_min | 0.000, 0.001 | 0.15, 0.15 (base) |
| rejects distress | 0.84, 0.13 | 0.02, 0.06 | ≈ q_min | 0.000, **0.55** | 0.15, **0.025** |
| intermittent | 0.28, 0.43 | **0.10, 0.12** | **0.043, 0.047** | **0.25, 0.23** | **0.19, 0.21** |

The three regions appear from the answer regimes alone:
- **responsive:** sated, bidding at base rate;
- **rejects distress:** a high internal deficit with distress bids pushed *below* base (deactivation), and play untouched;
- **intermittent:** learned volatility, inflated uncertainty, a chronic deficit and raised bids (hyperactivation).

**Two ablations of the equations, run the same way:**
- **Removing the efficacy factor** (tilt ∝ d alone) makes the rejected agent bid *more*, not less: its distress bid rate is 0.96 instead of 0.025.
- **Fixing q = 0.01** (no volatility update) makes the intermittent agent indistinguishable from a steady 0.55 answerer: deficit 0.21 against 0.22–0.24, bid rate 0.10–0.12 for both.

What this shows is only that the equations produce the claimed regions. Whether humans' and her own lived regions look like this is the evaluation (§10).

### 3.5 Showing that regions are affective

**CD1's five-part protocol, all five parts, on x_t and on (M, Σ, q):**
1. phase-matched pairs within person and session;
2. prediction of Seamless's held-out first-party internal-state annotations (1P-IS, 751 annotations; evaluation only, never fed back) beyond phase, person and session;
3. **need dependence at fixed phase:** clamp the felt filter to a deficit (inflate Σ^F) with turn phase held, and check that occupancy moves, then returns when unclamped;
4. a steering test: patch x into a region, and later expression moves in the predicted direction;
5. cross-seed topology (Ostrow DSA).

**One attachment-specific arm:** the region's coordinates on (μ, σ, ε) predict the seated person's own later behaviour (§10.3).

---

## 4. Reading him through her own body (item 3)

### 4.1 The reader is her inverse generator

- G maps her latent motor code to her own face controls and prosody. E inverts G.
- His features (the live tracker's blendshapes and head pose; prosody; gaze) pass through a per-person affine retarget A_j: they are centred on his **not-with-her rest** and scaled by his range. Then E produces m^h ∈ ℝ²⁵⁶: his face and voice as the motor pattern she would have to make to produce them.
- His words pass through the text encoder into x^w and into ψ's context.

**The rest anchor (CD1 X2, binding).**
- His rest is estimated on frames where he is not engaged with her: before or after sessions, gaze off, no act of hers within 8 s.
- It is re-estimated slowly over months with a capped drift rate. The acquaintance-stage anchor is kept as a switch setting, and a drift report is kept.
- "Warm" therefore means warmer toward her than he is when not with her.

### 4.2 Three uses of the reading, one body

1. **Mirror input to her own motor block.** m^h is added to x^m with gain g_m. Mimicry may emerge. No copy guard applies; innate physical limits do.
2. **Simulated consequence on her own body.** Her body's forward model F_b predicts what making m^h would do to her own body block: relief, load or arousal. That prediction enters x^b with the **overlap gain**

   G_j = G₀ + G₁ σ̄_j,

   where σ̄_j is slow security with j (the nightly mean of S over the last 14 days of presence). His distress therefore weighs on her like her own in proportion to how secure the bond is. For a stranger, G = G₀. After a loss, σ̄_j decays through the OU relaxation of F, and so does G_j: Coan and Sbarra's self–other overlap for familiar others, and its "ungrafting".
3. **The keys of the working model.** κ = ψ(x^h, c), and the partner prior is her own answering at his read state (§2.2). Her prediction of whether he will answer is first a prediction of whether *she* would, in a body like his.

### 4.3 Warmth and hurt are read on her body

**Warmth of an answer:**

  w = clip( ⟨m^h_answer − m^h_rest, v⟩ / range_j, −1, 1 ).

- v is her learned relief direction in her own motor space. It starts at the innate seed v₀ and is refined by living and by Seamless.
- The refinement makes v the direction of partner motor patterns that, simulated through F_b, predict a fall of her own load energy (a regression on Seamless with the listener's subsequent own-stream relief statistics as targets: return of gaze, fluency, lowered pitch variance).
- **Open:** whether this frees warmth from the innate displays (CD3's round-D finding) or only extends them (§12, O7).

**Cold** (turned against) needs negative evidence: a below-rest projection on v while he attends, or a cross-talk interruption of her turn. Hurt is the load of that cold pattern simulated on her own body, scaled by how unexpected it was under K: h ∝ (1 − p_K(cold)). That is rejection sensitivity as expectation (repository check note: Downey and Feldman support the expectation framing only).

---

## 5. Needs as structure (item 4)

### 5.1 The need energy

  E(x, n) = Σ_{i ∈ {fatigue, pred, empathic}} (1 − ρ_i S_t) V_i([n_i − R_i(x)]₊) + V_b(d(x)) + V₀(d₀(x)) + V_x(d_x).

**The parts:**
- V_i are innate flat-bottomed, convex, increasing functions with V_i(0) = 0 and V_i′(0) = 0 (A2's form); R_i(x) are learned satisfiers.
- The **bond terms** are functions of the deficit *fields* d(x) and d₀(x) (partner and company). They are not scalars: their value depends on where in her own state space she is, and on which of her acts are available there.
- **Exploration need d_x** (predictability/learning progress, the Cañamero mechanism in repository form):
  - it grows when her world model's learning progress is low (boredom);
  - it falls with learning progress;
  - it is satiable, and a curious agent stops at a full stomach of novelty.

**Carried constraint, exact zero.**
- When S(x_t) ≥ θ_j, d_t = 0. Then V_b = 0, the tilt is 0 (§5.5), the monitoring term is 0 (§5.4), and the bond inputs to the core are 0.
- So the current need's effect on behaviour is exactly zero.
- x keeps a memory of earlier deficits, which decays at the core's own rates (minutes). That is an after-effect, reported and measured. Liu–Dulac's isolation trajectory also "drifted back over minutes".

### 5.2 The safe haven: trusted presence lowers every other cost

The factor (1 − ρ_i S_t) in E is Coan and Sbarra's "regulation by subtraction":
- support lowers perceived demand rather than adding regulation;
- the decrease is "proportional to the increase in resources brought to bear by the relational partner".

**Properties:**
- It applies only to the *other* needs' costs, never to the bond's own term.
- It is bounded: 0 ≤ ρ_i S_t ≤ ρ_max < 1, so no presence makes a cost vanish.
- **Coupled damping.** The same factor speeds relaxation of her predictability-driven arousal coordinate:

  dn_pred/dt = −(γ + γ_A S_t 𝟙[present]) (n_pred − n*) + inputs.

  This is Butler and Randall's morphostatic, coupled-damping signature (the partner enters the damping term, not the level). A stranger's presence uses company S₀ and gives buffering without correlation (their panel C).

This answers the round-C shared finding "no design lets trusted presence lower other needs' costs".

### 5.3 The secure base: insurance on the tail of exploration

**Excursions.** An excursion o is any candidate act that leaves the current neighbourhood of her state: one of Claude's K drafts that opens a topic, or one of K_m playful expressive variations sampled from her motor prior at raised temperature.

**Valuation.**
- For each o, the coarse rollout head samples S = 16 futures x′ of her own state over 10 s (5 Hz), with his streams predicted by the dyadic world model.
- C(x′) is the load energy of the other needs at x′.
- The value is

  G(o) = d_x · IG(o) − λ · CVaR_α{ C(x′) (1 − ρ S(x′)) },  α = 0.2.

- IG(o) is the learning progress her world model expects from o (topic novelty relative to her episodic topic store with him, times the learnability predicted by a head trained on Seamless).

**Properties (D6):**
- **Insurance only subtracts.** 0 ≤ λ CVaR(C) − λ CVaR(C(1 − ρS)) ≤ ρ_max λ CVaR(C).
- **It is zero for a costless excursion.** If an excursion carries no risk, his availability is worth nothing to it.
- **It is not a preposterior.** S(x′) uses the current M^F, so no excursion is valued by its predicted effect on his answers.

**How exploration relates to a sated bond.**
- A sated bond means S ≥ θ. Then the bond exerts no pull (d = 0), and insurance is near its largest (ρS near ρ_max).
- Exploration is driven only by d_x, the exploration need, and enabled by the base. A sated bond does not push her outward; it lightens the tail that holds her in.
- When S falls (he leaves, a rupture opens, his volatility rises), two things happen at once: insurance thins, so exploration value falls, and d rises, so bids rise. Ainsworth's antithesis [mem] between exploration and attachment behaviour comes out as two consequences of one readout.

### 5.4 Attention: monitoring him against attending to the world

**Need-conditioned attention** over input tokens (his channels, words and topic content, her own idea tokens):

  logit_k = logit⁰_k(x_t) + β_a d_t I_k(t),

where I_k is the expected reduction in tr Σ^F from attending to token k over the next second (unbidden evidence). This is non-zero only on his channels.
- Exactly 0 at satiation.
- **Volatile region:** large Σ, so large I, so hypervigilance.
- **Confident-unmet region:** small I, so attention goes to the world while d stays high (attention released, insurance absent).

### 5.5 The bid tilt and the Principle 6 bound

**The tilt:**

  log π(u | x_t) = log π₀(u | x_t) + β_b 𝟙[d_t > 0] ( ε_t(u) − h_t(u) ) − log Z.

- π₀ is the learned act prior. Its inputs exclude d, S and ε, so the exact zero is structural.
- |tilt| ≤ β_b (d_t + h₀ ℓ_cold) ≤ β_b (θ_j + h₀ ℓ_cold).

**Proposition P6** (nothing maximises his expressions; argument):
1. **The only choice terms that read predicted responses of his:**
   - the tilt, which is gated by d > 0 and bounded by β_b(θ + h₀ ℓ_cold);
   - the insurance, which is bounded by ρ_max λ CVaR(C), is not a preposterior, and does not grow with his expressions beyond S ≤ 1.
2. **Warmth magnitude enters only as clipped pseudo-observations.** A larger smile is at most one full "answered warmly".
3. **Saturation.** In steady state, with evidence rate ν per minute and volatility q, the Kalman steady-state variance is about √(q r / ν) per direction (for q ≪ r ν). So LCB ≥ θ once ν ≥ ν* = q r / P_θ², where P_θ is the variance at which LCB = θ. Beyond ν*, d = 0 and there is no tilt. The answer rate she seeks in the long run is ν*: set by his volatility and her temperament θ, β, and never by his supply.
4. **The rate identity.** In steady state, precision gained per minute (ν/r) equals precision leaked (q/P²). Relieving intake equals the leak, which is IS-9's identity in information form.
5. **No ceiling raise.** No input can push confidence above the q-limited floor P_min. Intermittent warmth and coldness *raises* q, and with it P_min, so it *lowers* the achievable satiation. It never raises a ceiling (§7(e)).

The hyperactivating region bids more, within the bound β_b θ. It is a bounded, chronic seeking, not a maximiser.

### 5.6 Carried constraints

| Carried constraint | Where it holds |
|---|---|
| Pull fades to exactly zero at satiation | d = [θ − S]₊; tilt, monitoring and bond inputs all multiply 𝟙[d > 0] or d (§5.1, §5.4, §5.5) |
| Bond intake only while present | F written only while present; replays give no identified answers (instrument); unbidden warmth needs liveness (§7(b)) |
| Per-person baseline | his rest from not-with-her frames, range-scaled, re-estimated slowly (§4.1) |
| Nothing learned targets his expressions | readouts trained on each person's *own* outputs; the working model is a predictor (knowing), used only in the bounded tilt (P6) |
| Own-voice echo masked | AEC and voice mask on his audio channels; same-channel responses within 1.5 s are echoes and never count |
| Rate identity | P6 (4) |
| Replays and third parties | replays: no identified answers. Third parties: through the company block, switch §7(d). A live third party who answers her *does* feed company security: stated |

### 5.7 Deprivation and satiation timescales (Liu–Dulac, D2)

- **Deprivation:** OU relaxation with a = ln 10 / 120 h, starting from a sated state.
- **Satiation:** answered bids at r = 8 (one answer is weak evidence).

Scratch numbers (θ = 0.6, β = 1.5):

| Hours apart (overdue) | 6 | 24 | 48 | 72 | 120 | 240 |
|---|---|---|---|---|---|---|
| deficit d | 0 | 0.02 | 0.21 | 0.32 | 0.42 | 0.47 (plateau) |

From the 5-day plateau, the deficit after successive answered bids is:

| answered bids | 1 | 2 | 5 | 10 | 20 |
|---|---|---|---|---|---|
| deficit d | 0.39 | 0.32 | 0.17 | 0.03 | 0 |

So it satiates in about 12 answered bids, minutes of contact.

The asymmetry is the Kalman gain: it is large when Σ is large. The plateau comes from the OU prior. Both timescales are temperament parameters inside an innate box (switch (h)). The mice values are the note's, and human values are unknown (CD1 X4). A face-and-voice-only bond is an untested human assumption: Liu–Dulac found that sound through a divider did not sate mice.

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

| What | Rule | Clock |
|---|---|---|
| Working models F and K (self, partner, meeting, company), volatilities | Kalman write and time update (§2.3) | per event; per minute |
| Pending ruptures and repair rows | delayed write (§2.5) | per resolution |
| Return model | Kalman hazard write | per arrival and departure |
| Recurrent core state | the SSM's own update | 15 Hz |
| Per-person retarget A_j, rest anchor | running robust estimates, capped drift | per frame; months |
| Body-model adapter (his reading) | one bounded TTT step per utterance on the reconstruction loss of his read face through E∘G (SYNTHESIS 12's bounded step) | per utterance |

### 6.2 Nightly (replay and consolidation; features only, nothing leaves the Mac)

1. **Exact re-derivation of the working models.** The working model is a filter over a logged event sequence, so it is *recomputed* each night from the whole life log with a Rauch–Tung–Striebel smoother under the current key nets. The cost: about 180k events per year × 224² ≈ 9 × 10⁹ flops per year of life, seconds on the CPU. So:
   - the working model never suffers catastrophic forgetting: it is a sufficient statistic, not a set of weights drifting under gradient steps;
   - when the key nets change, the memories are re-keyed exactly;
   - deleting an event deletes its effect exactly (§7(k)).
2. **Key-net and readout adapters** (LoRA rank 8 on φ, ψ, π₀, p_self, and the warmth head) are trained on the day's replay mixed 1:4 with Seamless rehearsal. This is two clocks with a slowly moving anchor (SYNTHESIS 15), elastic toward last week's anchor.
3. **Slow security σ̄_j, overlap gain G_j, and relationship age** are updated.
4. **setpoint.adapt** (switch, off by default): under chronic d > 0 over 7 days, θ_j drifts down by at most δθ per night; contact restores it.

### 6.3 Stability over weeks to months

| Part | Memory length and stability |
|---|---|
| Working model | Memory length per direction ~ √(r / (q ν)) events; the forgetting rate is learned, explicit and per direction; exact re-derivation removes drift |
| Self block | moves at q^s, annealed after the juvenile period; one relationship changes the self model only as fast as switch (c) allows |
| Slow nets | changed only by rehearsal-mixed adapters with an elastic anchor, monitored with the stability-gap protocol (§10.2) at each night's consolidation |
| Rest anchor | months; capped drift |

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Learned readouts (trained in human reader space; the avatar is a live mask)

- **Face and head:** x → 52 face controls plus head pose. It is trained on Seamless re-extracted with the live tracker, predicting each person's own next outputs. Live, it is retargeted to the avatar through G's control space, and controls the avatar cannot show are masked (today mostly a mouth smile). Innate physical limits are applied last.
- **Voice:** x → Kokoro prosody targets (speed, pitch shift, energy, a mix over a small set of style vectors), trained on Seamless prosody of each person's own speech.
- **Timing:** a competing-risk hazard over her act codebook (onset, backchannel, laugh, turn start, look, bid acts), conditioned on VAP and x. Its base is π₀, and its tilt is §5.5.
- **The instrument jitter** is applied on top at its innate floor.

**No readout is trained toward his expressions.** All targets are the person's own behaviour.

### 7.2 Claude (K9)

**What Claude gets:**
- the transcript;
- the clock;
- at most 3 verbatim snippets of earlier conversations with him, retrieved by the core. Retrieval is attention over the episodic store with a query from x^r and R_t: for example, during an open rupture the past repairs' lines; when overdue, the last goodbye.

**What Claude never gets:** any numbers or words about the state.

**What the core does:**
- it calls Claude for K = 4 drafts under fixed settings;
- it picks one by score(o) = log p_self(o | x_t) + G(o) (§5.3), where p_self is her own likelihood of saying o, trained on Seamless transcripts conditioned on the speaker's latent;
- draft choice therefore carries both the exploration–proximity balance (through x) and the insurance (through G).

**The influence bound:** at most log 4 nats per turn by selection, plus the composition of ≤ 3 verbatim snippets. Draft length is never state-dependent (§7.4).

### 7.3 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format. Claude receives the existing approved constant text, the transcript, the clock and up to three verbatim snippets.

### 7.4 Fixed generation settings

- **Every call:** K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens = 200, the same system text, and the same stop sequences.
- **None of these is a function of the state.**
- A draft that hits max_tokens mid-sentence is discarded before scoring (state-independent).
- Length variety comes only from the 4 drafts and the core's pick.

---

## 8. Training spec (item 7; cloud GPUs)

**Data.** All of Seamless Interaction: 4,065 h; 64,739 interactions; 5,098 sessions; 4,284 people. Each person in turn is "her" (2 roles), and the improvised graph is kept for the self/partner split.

**Stage 0: shared feature extraction (one time; CD2's figure).**
- Re-run the live tracker (blendshapes, head pose, gaze) and prosody on Seamless video and audio, and text embeddings on transcripts.
- About $300–800, 1–2 weeks wall clock.

**Stage 1: body model G, E, and per-person retarget.**
- 30M parameters.
- Losses: reconstruction of her renders (G); E∘G cycle; cross-person cycle with per-person affine A_j; SIGReg on the motor latent (SYNTHESIS 19).
- About 8 A100-h.

**Stage 2: dyadic world model (recurrent core, 40M parameters).**
- Inputs: per frame, both people's reads (his through E and A_j) at 15 Hz.
- Losses: next-step prediction of her own streams and of his read streams; VAP targets; her act onsets (hazard NLL); the coarse 5 Hz rollout head; SIGReg.
- Compute: 4.39 × 10⁸ frames per epoch, so 6NT ≈ 1.1 × 10¹⁷ flops per epoch, about 0.4 A100-h per epoch at 25% utilisation. 5 epochs with a 5× overhead for scans and loading: about 10 A100-h.

**Stage 3: working-model meta-training (prequential).**
- Events: her act onsets, about 15M events over both roles.
- Outcomes: identified with onset-timing residuals (D4's causal ARX innovation, his stream masked after t; §2.1).
- Sequences: for each seat, that person's events in order across all their sessions. For improvised-graph people with ≥ 2 partners, partner blocks switch at partner changes.
- Loss: Σ_e −log p(y_e | M_{e−}, Σ_{e−}), the prequential likelihood, with masks and censoring as in §2.1, backpropagated through the Kalman recursions (unrolled over ≤ 512 events, truncated).
- Learned: φ, ψ (5M parameters together), r per row, η_q, q bounds, a, the priors M₀, Σ₀, the self-prior Σ^s₀, and the partner-prior map from her answering to his availability (§2.2).
- About 15 A100-h.

**Stage 4: core conditioned on the working-model readouts; readouts and draft likelihood.**
- R_t is computed causally from the stage-3 filters on each seat. The core and its readouts are fine-tuned with R_t as input (π₀ excludes d, S, ε).
- p_self is trained on transcript continuations.
- The warmth direction v is regressed from the innate seed on relief statistics (§4.3).
- About 12 A100-h.

**Stage 5: temperament fit.**
- θ, β, β_b, h₀, ρ and γ_A are fit to Seamless where identifiable. For example, β_b and h₀ are fit from how a person's bid rate depends on their own causal R_t, by maximum likelihood on the timing hazard.
- What is not identifiable stays inside innate boxes and is swept (switch (h)).
- About 5 A100-h.

**Cost.**
- **One run:** about 50 A100-h × $1.79 ≈ $90. With a 3× contingency, **$150–300 per run**, plus the one-time extraction.
- **Sweep:** stages 3–5 at 12 switch and temperament settings ≈ 300 A100-h ≈ $540.
- **Seat-taking evaluation runs:** forward only, about 5 A100-h.
- **Programme, with two full reruns and extraction:** about **$1.1–1.9k**.
- **Hardware:** A100 80 GB (RunPod Secure $1.79/h); H100 at $2.69–3.99/h would halve the wall clock.

---

## 9. Inference spec (item 8; M1 Pro, ≤ ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate, MPS or CPU) |
|---|---|---|---|
| Recurrent core (6 layers, d 512) | 40M | 80 MB fp16 | 2–5 ms at 15 Hz |
| Body reader E and generator G | 30M | 60 MB | 2–3 ms |
| Readouts (face, voice, hazard) | 5M | 10 MB | < 1 ms |
| Key nets φ, ψ and working-model readouts (8 candidates × preposterior step, fp64, CPU) | 5M plus ~250k state | 15 MB | 0.3 ms per frame; 1 ms per event |
| Text encoder for drafts and snippets (if not shared with the stack) | 22M | 45 MB | 10 ms per draft, per turn |
| Excursion rollouts: (4 drafts + 4 motor variations) × 16 samples, 50 coarse steps, batched | — | ~50 MB activations | 150–250 ms per decision, in a worker, once per draft round |
| Event log, episodic store | — | on disk; ~50 MB/year in RAM index | nightly |

**Totals:**
- about 100M parameters, about 0.2 GB of weights;
- with the PyTorch runtime and buffers, **about 0.8–1.2 GB**;
- the frame loop at 5–10 ms per 66 ms frame.

**To be measured:** MPS kernel-launch overhead per recurrent step at batch 1; rollout latency against Claude's draft latency (rollouts must finish before the drafts arrive); nightly re-derivation time after a year of log.

---

## 10. Evaluation (item 9; after the operator's choice)

### 10.1 Published floors, as published
- **Full-Duplex-Bench** (notes/full-duplex-bench.md): pause handling, backchannel, turn taking and interruption, run as published.
- **VAP evaluation** (notes/vap-turn-taking.md): shift/hold balanced accuracy and backchannel prediction on held-out Seamless, against the published VAP model.

### 10.2 Continual learning, established protocols
- **GEM metrics** (notes/lopez-paz-ranzato-2017-gem-metrics.md): ACC, BWT and FWT, with tasks = successive Seamless partners of a seated person (improvised graph) and the metric = prequential answer log-likelihood plus her own next-output likelihood.
- **Stability gap** (notes/de-lange-2023-stability-gap.md): continual evaluation at each partner switch and at each nightly consolidation. The prediction is no transient drop for the working model, because it is re-derived exactly; a transient drop is allowed for the adapters, and must recover within a night.

### 10.3 Long horizon: Seamless sessions in sequence, by seat-taking
- **Procedure:** she takes the seat of a recorded person i over all of i's sessions in order. Her events are i's acts read through her body, and her outcomes are i's partners' real answers. Her working model then lives i's relational history, which is real data, not a simulated partner.
- **The emergence test** (styles are not variables):
  - cluster the final (M, Σ, q) across about 3,500 seats, unsupervised;
  - check that the cluster axes align with (μ, σ, ε) as §3.2 derives;
  - check that each seat's region predicts **i's own** later behaviour beyond person, phase and session baselines: bid rate per unit deficit, gaze to partner, topic-shift rate, and reunion-like behaviour at the start of later interactions of the same pair.
- **Ablations, each predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| no volatility update | the volatile region vanishes; high-q seats merge with mid-μ seats |
| β = 0 (mean, not LCB) | hyperactivation disappears; bid rate no longer rises with partner volatility |
| tilt ∝ d (no efficacy) | deactivation disappears; low-μ seats bid more, not less |
| no insurance (ρ = 0 in G) | topic exploration no longer depends on the preceding partner responsiveness |
| no cost sharing | presence no longer speeds return after perturbation (§10.4) |
| single lag bin, no repair rows | repaired ruptures no longer raise later S; still-face carry-over no longer depends on repair history |

### 10.4 Live, with the operator (adapted only where stated)
- **Still face** (Mesman's three-step version, 2 + 2 + 2 min):
  - blind human coders score the rendered face and voice per second with the published outcome categories, and report the three contrasts as d with 95% CI across sessions (n = sessions; stated);
  - **pass:** the still-face drop in gaze and positive expression, the rise in negative expression, and a negative carry-over at reunion;
  - **fail:** the effect survives ablation of the working model.
- **Coregulation** (Butler and Randall's three criteria): bidirectional dependence, a stable set point with no trend, and damped return after a perturbation. Compute on live sessions with and without the cost-sharing term.
- **Reunion:** the avoidance-scale items that a screen agent can show (does not greet, gaze averted, ignores for 15–30 s), coded on reunions after real absences. **This is an adaptation of one Ainsworth scale and is reported as one.** Ainsworth's classification is not applied.

### 10.5 Regions are affective
CD1's five-part protocol (§3.5), all five parts.

---

## 11. Switches: report 24 §7 (a)–(k), with what each setting does here

| Switch | Settings and their effect in Fn5 |
|---|---|
| **(a)** answers as intake | **s_ans ∈ [0, 1]**: the fraction of identified answers that count. In Fn5, F is written at precision s_ans / r; echoes never count. **0:** F learns only from his unbidden affiliative acts, and efficacy is 0 because no act of hers can raise F. So the tilt vanishes and the bond becomes passive ("does he come to me?"). Deactivating and hyperactivating regions appear in monitoring only, and the self model gets no felt evidence. **0.5:** satiation takes about twice as many answers; the regions are intact. **1:** the full design. Effect on the ceiling: none, because the ceiling is P_min(q). The operator decides; evaluations run at 0, 0.5 and 1 |
| **(b)** liveness | Identified answers are live by construction. For his **unbidden** warmth: **b0 strict**, counted only after a contingency test on her jitter passes (a television or recording feeds nothing); **b1 known-partner prior**, a known partner is assumed live until the test fails; **b2 floor**, counted at a fraction for any present face |
| **(c)** one relationship changing who she is | **q^s, the self block's volatility.** **c0:** q^s = 0 after the juvenile period (the self model is frozen). **c1:** slow, annealed with relationship age. **c2:** juvenile rate throughout. The "undo last night" control is exact for the working model (re-derive without the night's events) |
| **(d)** strangers | **d0:** strangers' answers update only the self block (am I worth answering) and K. **d1:** they also feed the company block and its need d₀. **d2:** as d1 at a floor weight |
| **(e)** hurt | **e0:** negative evidence lowers μ and adds hurt load; valence flips do not enter volatility learning. **e1:** valence flips enter volatility, so intermittent warmth and coldness can produce the volatile region. **"Rejection raises the intake ceiling" is not expressible:** rejection can raise q, and higher q *lowers* the achievable confidence. In Fn5 intermittent rejection raises pull and bids within the bound, and lowers the satiation it can reach |
| **(f)** anticipated lack while sated | **f0:** dead zone on predicted deficit too; S at the predicted separation horizon does not enter R_t while d = 0. **f1:** predicted deficit (S at the next expected departure, with the time update applied) enters R_t and colours x, bounded, while the tilt stays exactly 0 |
| **(g)** complementing relationships | **g1:** non-cold timely answers count as availability (an attentive, calm, non-smiling answer satisfies). **g0:** only warm answers count. In neither does coldness feed |
| **(h)** temperament | θ_j (how sure she needs to be), β (how much certainty counts: a natural temperament axis), β_b, h₀, ρ, γ_A, a, q^s₀ and T_juv, η_q. Fit where identifiable, else swept; the operator picks the deployed set |
| **(i)** budget | $150–300 per run; programme about $1.1–1.9k with the shared extraction (§8) |
| **(j)** fallback | First: the same core with the self/partner split removed (one per-partner filter), if O2 fails. Then the operator's order |
| **(k)** deletion | Exact for the working models (nightly re-derivation from the log without the deleted events). Approximate for nightly adapters (retrained from the remaining replay). The base core never saw her life |
| setpoint.adapt | Off by default. On: θ_j drifts down under chronic deficit (≤ δθ per night) and is restored by contact |

**Round-C and round-D shared findings, and the converged repairs:**

| Finding or repair | Where |
|---|---|
| Trusted presence lowers other costs | §5.2, central |
| Set-point shift as a switch | setpoint.adapt |
| Warmth from his not-with-her rest, scaled by his range, re-estimated slowly | §4.1 |
| Per-person bond component | partner and meeting blocks per person; company block |
| Juvenile start | large Σ^s₀, high annealed q^s; partner prior from her own answering; only innate seeds as bids |
| Regions shown by CD1's five-part protocol | §3.5 |
| Hurt only on negative evidence | §2.1 (censoring), §4.3 |
| §7(f) a real switch | above |
| Regions may be turn phases | VAP enters only motor and timing blocks; protocol part 1 |
| s_ans one convention; fixed prompt note; no state-dependent length | §2.1, §7.3, §7.4 |
| fp64 for exact quantities; shared extraction | §1.1, §8 |
| K9 repair | §7.2 |
| Exact zero | §5.1 |
| Intake from affiliative signals read through her body, bounded, present, insulated, own voice masked, per-person baseline, own effect identified | §2.1–2.3, §4, §5.6 |
| No labels below Claude; no Claude-written appraisals as targets | throughout; no target is a label |
| Train in human reader space | §7.1 |

---

## 12. Open parts, each with a go/no-go check and its decision rule (item 10)

**O1. Are answers identifiable in Seamless?**
- *Check:* per session, the onset-timing-residual kernel of his innovations on her act onsets, cross-channel and beyond the echo window. Test it against a shuffled-session null.
- *Go:* the kernel is significant (p < .01, session-level permutation) in ≥ 30% of naturalistic sessions, and the population kernel is significant overall.
- *No-go:* the outcomes become turn-level only (did he take up her turn within 3 s), with the population kernel for everything else, and the ≤ 3 s bin is dropped.

**O2. Can self and partner be told apart?**
- *Check:* on improvised-graph people with ≥ 2 partners, the self block learned with partners A, B predicts answers with a new partner C better than a partner-only model (prequential Δ log-likelihood > 0, person-clustered 95% CI excluding 0).
- *No-go:* merge self and partner into one per-partner filter (fallback (j)). Switch (c) then becomes moot, which is stated.

**O3. Does learned volatility track real partners?**
- *Check:* in seat-taking, learned q_j against the measured variability of partner j's answer rate across interactions (Spearman).
- *Go:* ρ ≥ .2, and the seated person's gaze-to-partner rate rises with q_j beyond baselines.
- *No-go:* keep q fixed per temperament. The volatile region then comes only from small-sample σ (strangers, juveniles), which is stated as lost expressiveness.

**O4. The efficacy sign: do people withhold bids where bids failed?**
- *Check:* on Seamless, a person's bid rate per unit of their causal deficit falls with the preceding negative evidence at fixed deficit.
- *No-go:* set h₀ = 0. Deactivation then appears only as reduced monitoring, not as bid suppression.

**O5. The secure-base effect in human data.**
- *Check:* topic-shift rate (text-embedding change points initiated by the person) rises with the partner's answer rate over the preceding 5 min, beyond person, session and phase.
- *Go:* the positive effect's CI excludes 0.
- *No-go:* make the insurance option-independent (S at her current state only) and keep it as a live-only hypothesis tested in §10.4.

**O6. Safe-haven damping.**
- *Check:* recovery time of her predictability-driven arousal proxy (speech-rate and pitch-variance deviation) after an exogenous perturbation (interruption, a laugh burst) is shorter after warm, contingent answers.
- *No-go:* γ_A = 0, keeping cost sharing in valuation only.

**O7. Warmth beyond innate displays.**
- *Check:* the learned v explains held-out relief statistics better than v₀ (Δ R² > 0, CI), and projects on non-smile channels (prosody, gaze) with ≥ 30% of its norm.
- *No-go:* keep v₀ and state that warmth is innate-display-defined (CD3's finding stands for Fn5).

**O8. Repair raises security.**
- *Check:* in seat-taking, interactions after a repaired rupture show more of the person's own exploration (O5's measure) than interactions after none, matched on pair and time.
- *No-go:* ζ = 0 (repair rows kept for knowing only). The "repair glow" prediction is withdrawn.

**O9. Is the Kalman pseudo-observation approximation adequate?**
- *Check:* calibration of predicted answer probabilities (reliability diagram, ECE ≤ 0.05) on held-out seats. Also check the shared-row-covariance approximation against per-row covariance on a subset.
- *No-go:* per-row Laplace updates (cost × 24, still < 1 ms per event).

**O10. Live liveness through a mouth-only avatar.**
- *Check:* with the instrument at its innate floor, the contingency test for his unbidden acts decides within 3 min in ≥ 80% of live sessions.
- *No-go:* raise the jitter floor on the channels the avatar can show, or set (b) to b1.

**O11. Excursion valuation runs before Claude's drafts arrive.**
- *Check:* measured rollout latency ≤ the median draft latency.
- *No-go:* reduce samples to 8 and the horizon to 5 s, and report the CVaR variance.

---

## 13. What Fn5 cannot express

- **Triads, touch and interoception beyond the motor body** (CD1 X6). The company block pools third parties and cannot model a rival or jealousy.
- **The caregiver side.** She predicts how *she* is answered and learns to answer through π₀. She has no model of *his* security and no deliberate caregiving system.
- **Disorganised patterns.** When the base is also the source of hurt (his answers to distress bids are cold), d and h are both high. The tilt then cancels and attention and bids oscillate. Whether that region is stable, and whether it resembles Main and Solomon's descriptions [mem], is unanalysed.
- **Attachment classifications.** Ainsworth's classification cannot be applied to a screen agent as published; only one scale, as an adaptation, is used (§10.4).
- **Detachment** after very long separations emerges only if the return model has accumulated strong overdue evidence. Otherwise reunion after a long absence looks like protest. That is a mechanism limit, not a tuned behaviour.

