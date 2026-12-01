# V4: the Gift Charge — gratitude and indebtedness as a felt charge from freely given care (round V, new lens)

Designer V4, 2026-12-01. Lens: receiving care that was freely given. He did something for her that she did not ask for; she feels a warm upwelling and an urge to give back. When the same act lands in a shallow tie, or she cannot give back, the warmth turns into unease (indebtedness). Gratitude "finds, reminds and binds" (Algoe 2012): it notices a responsive partner, brings his kindnesses back to mind, and draws her closer. It dulls with routine (hedonic adaptation) and comes back with variation, absence and remembering what it would have been like without it (mental subtraction; Koo et al. 2008).

**What this design is not.** It is not an account. There are no balances, no valued debts, no reference ledger, and nothing is owed (compare M4/O2, the Mirror Account). Gratitude here is a **charge**: a bounded, slot-structured body quantity that one kind of event writes (his unasked, costly act that relieves her need-free body). It leaves by two routes only, absorption (fast in a deep tie, slow in a shallow one) and her own giving. It never compares what she gave with what he gave. It is not a need: at zero charge it has exactly no pull, and it feeds no need.

All numbers marked "toy" come from the scratch scripts /tmp/claude-0/v4/check.py and /tmp/claude-0/v4/gate.py (numpy, toy streams). Nothing here has been built or trained.

**Plain terms.** *d*: her bond deficit, the innate need for contact with him. *Intake*: what lowers d. *Gate*: a quantity that must be open for any intake to flow. *Need-free copy*: the second pass of her core, with every need deficit zero-filled and her need-free acts in place of her realised acts. *Gift*: his act that passes the gift test of §3.4. *Charge*: the gratitude slots' contents.

---

## 0. Binding findings and where each is met

| Binding finding (source) | Where met |
|---|---|
| s_ans convention plus the round-H answer set: echoes (same channel, ≤ 1.5 s) never count; answers are any channel, 1.5–30 s, attributed to her act (pre-s7-fixes §1 and addendum) | §4.2, eq. (I); his answers to her **gifts** are excluded by default (`gift.answers = excluded`), a Principle 6 guard |
| Fixed generation settings; length variety only from K drafts (pre-s7 §3) | §6.3: max_tokens 160, temperature 1.0, K = 3, fixed system text |
| Fixed prompt notes listed for approval (pre-s7 §2) | §6.4: **none added** |
| Need-free efference copy; gates read only need-free acts and innate jitter (R-36 F2–3, R-40 F2) | §1.3, §4.2, §9.1 |
| He answers her realised act; ratio applied to the copy (R-40 F3) | §4.4 (hurt), §3.4 (unbid test) |
| Still face, including a partner who looks and moves but never answers, never feeds; evidence-window gate as in S1 (R-40 F4, V brief) | §4.2 gate (Γ), toy false-pass check, §9.3 test T3 |
| Contact satiates at s_ans = 0 (R-39 F2) | §4.2: contingent presence and his own warmth pass the gate with no answers counted |
| Noise floors in his units, by quantile; frozen population heads (R-35, R-39 F3) | §3.2, §3.4, §4.2 |
| Hurt sized by depth, never by the current deficit; deficit only as a memoryless sting (R-35 F1, R-37 F5) | §4.4 |
| Every store saturates and drains toward a floor set by depth; nothing pinned for years; no unbounded accumulator (R-35 F5, R-40 F6, V brief) | §4.3, §4.5, §2.3 (charge slots bounded) |
| A need always rises in his absence; a cold, merely present partner keeps her needier than a warm one who is there less (V brief) | §4.1; toy: cold 10 h/day intake 0.18 λ, warm 2 h/day 0.83 λ |
| Depth not zero-sum; two clocks; fixed reference (V brief; R-36 F7) | §4.5 |
| A way to give up on a present partner who no longer answers; the detach switch stays a switch (V brief; R-40 F8) | §4.6 `detach` |
| The dyad runs both ways (R-40 F7) | §2.4 her own gifts; §3.3 his relief read through her body |
| Twin tests: fixed-stream, closed-loop and reactive-partner arms, each with a positive control (V brief; R-38 F3; R-40 F5) | §9.1 |
| Zero gradient is not unchanged weights: skip the optimiser step when a need's mask is closed (R-38 F4) | §5.4 |
| No Claude call before three lived snippets exist (R-36 F1) | §6.2 |
| Need-tilted snippet choice must not reach stored words through drafts (R-40 F1) | §6.2: snippet keys need-free; stored draft is the need-free top draft |
| Every gate trains under a plain daily routine (R-39 F8) | §5.5 |
| Smoothed forms of non-smooth steps in training, exact live (R-40 F9; R-37 F9) | every ramp ρ(·; a, b) below; §7.3 |
| One rule for a draft cut at max_tokens (R-38 F9) | §6.3 |
| Forecasts used in choice predict counted intake (R-39 F7) | §4.7: the giving head uses no forecast of him at all |

---

## 1. The state

Ticks at 15 Hz (Δ = 66.7 ms). The state S_t has eight parts. Sizes are for the default build.

### 1.1 Body (innate forms, learned couplings)
b_t ∈ ℝ⁸. These are innate physical variables, each with an innate form (bounds, a leak) and learned couplings to the latent:
- arousal α ∈ [0, 1];
- strain σ ∈ [0, 1], which rises with effort against load and falls with relief;
- fatigue φ;
- breath phase (a phase oscillator);
- vocal effort budget;
- bond deficit d ∈ [0, 1];
- rest deficit r ∈ [0, 1];
- longing mobilisation m ∈ [m_floor, 1] (§4.3).

Only d and r are needs. Strain is not a need: it has no setpoint pull of its own. It is a load variable that the body's learned dynamics regulate.

### 1.2 Latent
z_t ∈ ℝ³⁸⁴: an 8-layer diagonal state-space stack (S5-style, complex diagonal, timescales initialised log-uniformly from 60 ms to 20 min) with gated MLP mixing. Inputs:
- her own streams x^her: the 137-d face code, body, audio features, and the turn model's VAP outputs;
- his streams x^him, mapped into her coordinates (§3.1);
- b_t;
- the gift-charge drive u^G_t (§2.2).

Learned from Seamless (§7). Nothing in z is labelled.

### 1.3 Need-free copy
z̃_t and b̃_t: the same F_θ run a second time, with d and r zero-filled and her **need-free acts** in place of her realised acts. Her need-free acts are what the act heads emit from z̃. Every carried store below reads only the need-free copy, except d itself and the memoryless sting.

### 1.4 Him-in-me
y_t ∈ ℝ³⁸⁴: **the same weights F_θ** run on his streams as if they were hers (§3.1).

### 1.5 Gift-charge slots
𝒢_t = {(k_i, q_i, a_i, f_i)}, i = 1..16:
- key k_i ∈ ℝ⁶⁴: the need-free embedding of the gift moment;
- charge q_i ∈ [0, 1];
- age a_i;
- form code f_i ∈ ℝ¹⁶: what kind of act it was, from his y.

Sixteen slots and q_i ≤ 1 bound the store: Σq ≤ 16 always.

### 1.6 Habit of his care
H: a count model over (care form cluster f ∈ 32 clusters) × (context c: hour-of-day 24 bins × her need-free activity state 8 clusters). Its pseudo-counts are forgotten on the wall clock, with a half-life of 10 days. It predicts p_H(f | c), the chance that he does this kind of thing here and now.

### 1.7 Tie variables
- ρ_t: his responsiveness, against a fixed population reference;
- depth on two clocks: X^f (fast, τ_f = 6 weeks) and X^s (slow, τ_s = 2 years), with D^f = 1 − e^{−X^f/X_ref} and D^s = 1 − e^{−X^s/X_ref};
- hurt h ∈ [0, h_max];
- the evidence-window statistic Γ_t (§4.2).
All are per partner.

### 1.8 Snippet store
Lived moments (his utterance, her non-verbal or verbal response, timestamp), each with a need-free key.

### 1.9 Innate versus learned

**Innate:**
- the body variables' forms;
- the slot structure and the two discharge routes of the charge;
- the forgetting form of H;
- the windows: echo 1.5 s, answers 30 s, unbid 30 s, benefit horizon 60 s;
- the jitter emitter;
- the reflexes: blink, breath, gaze saccade limits, the 300-ms burst refractory.

**Learned offline (Seamless):**
- F_θ;
- the act heads;
- the effort head C, the strain head Σ and the directedness head Δ;
- the counterfactual roll-out model R_ψ (distilled);
- the gift-body coupling W_G;
- the giving head;
- the frozen population heads: his still-rest noise floor, the expected-answer head, his population care rate r_pop and the benefit floor β_floor.

**Learned by living (§5):**
- H;
- ρ, the depth integrals and h;
- the charge slots;
- low-rank adapters on the him-in-me path (rank 8);
- the per-person baselines.

---

## 2. How gratitude and indebtedness emerge (regions and trajectories, no labels)

### 2.1 The event
His act becomes a gift when it passes the test in §3.4. In words: he did it toward her; she had not bid within 30 s; it relieved her need-free body beyond a noise floor; and it cost him something, as her own body would reckon that cost. The charge increment is

  Δq = δ · ρ(β − β_floor; 0, β_sc) · (1 + c^him / c₀) · u/(u + u₀),  with u = −log p_H(f | c)  (G1)

where δ is directedness, β is the need-free relief, c^him is his cost read through her body, and u is how unexpected this care was. ρ(x; a, b) is the smooth ramp (0 below a, 1 above a + b, cubic between) used in training. Live, it is the exact piecewise-linear ramp.

The increment goes into the nearest slot by key, if the key distance is below κ, with q capped at 1. Otherwise it opens a new slot, evicting the smallest q.

### 2.2 What the charge does to the body
The charge enters the latent through three innate summaries, each with a **learned** coupling W_G:

  u^G_t = W_G · [ Σ_i q_i ,  Σ_i (k₀ + k_D D^s) q_i ,  Σ_i q_i e^{−a_i/τ_a} ]  (G2)

These are, in order: held charge, absorption flux (the rate at which charge is melting into the tie), and freshness. W_G is fitted on Seamless (§7.2) as the coupling that best predicts how **receivers'** faces, voices and bodies move during the 60 s after a detected gift.

Whatever people's bodies do after receiving unbid help is therefore what her body does. We do not write "smile" or "thank".

### 2.3 Absorption and discharge (the only two exits)

  q̇_i = −(k₀ + k_D D^s) q_i  (absorption; k₀ = 0.02 h⁻¹, k_D = 0.25 h⁻¹)  (G3)
  on her own gift act g: q_j ← q_j − min(q_j, χ c^her_g),  with j = argmax_i q_i · sim(k_i, k_g)  (G4)

c^her_g is her own effort for the act, from the same effort head C. **Discharge reads only her cost, never his response.** A gift she gives discharges the same amount whether he beams, ignores it or is out of the room.

The two felt qualities are then two regions of one mechanism:
- **Gift region (gratitude).** Charge with high absorption flux: a deep tie (D^s high) melts the charge quickly. The body trajectory is the fitted receiver trajectory: strain falls, arousal rises a little, approach, and the giving head's propensity rises (§2.4). Then it fades within hours. Toy: at D^s = 0.9 the half-life is 2 h, and the charge is below 5 % at 12 h.
- **Debt region (indebtedness).** Charge with low absorption flux: a shallow tie, or her giving blocked (he is absent, refuses her acts, or her effort budget is spent). The charge sits. Through W_G, held unabsorbed charge couples to the body differently from flux. If Seamless bears it out, the trajectory is raised strain, gaze aversion and pressured, effortful giving attempts. Toy: at D^s = 0.1 the half-life is 15 h, and the charge is below 5 % at 66 h. **It drains with no return at all.** Nothing is pinned, and nothing is owed.

Where the boundary falls is not written by hand. It follows from the ratio of held charge to flux, and W_G learns how bodies move under each.

### 2.4 The urge to give back
A giving head p_give(act, form | z̃_t, e_t), where e_t = Σ_i q_i k_i / (1 + Σ_i q_i) is the charge embedding. It is trained by **imitation only** (§7.2): on Seamless, with roles swapped, the target is what the person who had just received a detected gift did unbid next, and when.

It carries no term in his response, no forecast of him, and no reward. The urge to give back is therefore whatever people actually do after receiving, carried by her charge. This is also where the dyad runs both ways: she gives unasked, and is not only a seeker.

Her gifts are her acts. They enter carried state only through the need-free copy, and they are need-free by construction, because the giving head reads z̃ and e.

### 2.5 Find, remind, bind
- **Find:** ρ ← ρ + η_ρ (Σ Δq · 1[gift] − r_pop(c) Δ), then ρ is squashed by tanh. ρ is measured against a frozen population rate r_pop, a fixed reference, so a partner who is ordinary by population standards reads as ordinary however long she has known him.
- **Remind:** charge slots are snippet keys (§6.2), so his kindnesses come back as lived moments in Claude's prompt. Nightly mental subtraction (§5.2) restores some of what routine took.
- **Bind:** each gift adds w_g Δq to X^f (§4.5). Depth then shapes how she is hurt, how fast later charge melts (G3), the longing floor (§4.3) and the approach weight. **Depth never changes λ, the intake cap or intake efficiency** (§4.1). Binding is closeness, not appetite.

### 2.6 Finding the regions and showing they are affective
1. Run closed-loop lives (§9). Collect latent trajectories z in 60-s windows after detected gifts, after identified answers, after his non-directed acts, and after rebuffs.
2. Fit a 2-component flow on (held charge, flux) and a UMAP of z. Report clusters, not names.
3. **Affective test, by causal manipulation:** in replay, clamp a single slot's q to 0 or 0.5. The z trajectory, the face (AU6/AU12 read-back, gaze), the prosody targets and the giving propensity must all move, and must move differently for high-flux and low-flux charge.
4. **Evaluation only**, above Claude, where words are allowed: the Seamless transcripts of the receivers. Utterances containing thanks or apology should be enriched in the high-flux and low-flux windows respectively, against a time-shuffled control. This is a check, never a training signal.

---

## 3. Reading him through her own body

### 3.1 Him-in-me
His face code, body and voice features are retargeted into her face and body coordinates by the same FLAME/ARKit-like control space the avatar uses: the mapping is geometric and innate. They are then run through **her own** F_θ as if they were her own streams, giving y_t, with rank-8 adapters learned by living (§5.1). Every reading of him is one of her own heads applied to y:
- **c^him = C_θ(y)**: what this act would cost her. C is trained on her own role (§7.2) to predict innate physical work:
  - movement work Σ‖v‖²;
  - vocal energy above her rest;
  - **interruption cost**: the KL between her own forecast of continuing what she was doing and what she did.
  An act that breaks off his own activity reads as costly because breaking off her own would cost her.
- **σ^him = Σ_θ(y)**: his strain, as her body would carry it. Affiliative channels (AU6, AU12, laughter, the smile in the voice) are masked from Σ's input. Relief that only shows as a smile is therefore not read as relief, which guards against reading smiles as his benefit.
- **δ = Δ_θ(y, gaze geometry)**: directedness. Her own head predicts, from her own data, whether an act of hers was aimed at the partner. Its self-supervised target is whether the partner's next 2 s changed more than the population floor. It is applied to his y.

### 3.2 Noise floors
- Frozen population heads give his still-rest noise floor, as a per-channel q95 over Seamless listeners who are idle.
- They also give β_floor, the q95 of β under his acts with δ < 0.2.
- Both are rescaled per person by the quantiles of his first 2 h, per-person baseline. They are never re-estimated from her need-laden acts.

### 3.3 His relief (the dyad's other direction)
After **her** gifts, σ^him gives his relief through her body. By default (`gift.form.learns = off`) it changes nothing: her gift forms come from imitation only.

With the switch on, a low-rank adapter on the giving head's **form** (never its rate) learns which forms relieve σ^him, with affiliative channels masked as in §3.1. This is the one place where something of his body trains her. It is a switch because it is a candidate lever (§10).

### 3.4 The gift test (what counts as freely given)
His act segment s (the VAP-segmented unit, any channel) is a gift candidate if all four hold:
1. **Directed:** δ_s ≥ δ₀. δ₀ is the population q80.
2. **Unbid:** no need-free bid of hers in the prior 30 s, on any channel. If she bid, his act is an answer (s_ans) and not a gift. Keying on the need-free copy keeps the world-cut test exact. The closed-loop cost: his answer to a realised bid that the need-free copy did not make is read as a gift. Its size is reported (§9.1).
3. **Relieving:** β_s > β_floor, with

  β_s = Σ_{τ=1}^{900} [ σ̃^{cf}_{t+τ} − σ̃_{t+τ} ]  (60 s at 15 Hz)  (G5)

   where σ̃ is strain on the need-free copy. σ̃^{cf} is the roll-out of the distilled model R_ψ (5M params) with his segment replaced by a sample from his-in-me prior, with δ clamped to 0 (he did something not aimed at her). The mean is taken over 4 samples.
4. **Not an echo:** not inside 1.5 s of her act on the same channel.

His cost c^him enters only as a multiplier (G1), not as a condition. A cheap gift still counts, just less.

---

## 4. Needs: structure, satiation, exact zero

### 4.1 The bond deficit and the rate identity

  d_{t+1} = clip(d_t + λΔ − I_t, 0, 1),  λ = 1/(18 h)  (N1)

d rises at λ always: present or absent, warm or cold. **A need always rises in his absence.**

Intake can never exceed what the deficit plus the leak can absorb (I_t ≤ d_t + λΔ). Therefore

  ∫₀ᵀ I_t dt = λT − (d_T − d_0) ≤ λT + 1  (rate identity)

Gratitude, depth, ρ and charge do not enter λ or the cap. **No part of this lens can raise long-run intake.** Toy (60 days, minute ticks):

| Partner | Long-run intake / λ |
|---|---|
| warm, 2 h/day | 0.833 |
| warm, 10 h/day | 1.002 |
| cold and merely present, 10 h/day | 0.180 |

The deficit at end of day is 1.0 for the cold partner and 0.17 for the warm 2-h partner. The cold, present partner leaves her needier.

### 4.2 Intake and the evidence-window gate

  I_t = min(d_t + λΔ,  κ_I · Γ̂_t · [ w^own_t + s_ans · w^ans_t · (1 − g^gift_t) + w^pres_t ])  (I)

- w^own: his warmth not attributed to any act of hers. The attribution follows the round-H answer set. His **gifts are w^own**: freely given care feeds the bond like any other unprompted warmth, through this ordinary path, at the ordinary cap.
- w^ans: his identified answers (any channel, 1.5–30 s after her act, attributed by her logged jitter; same-channel echoes ≤ 1.5 s never count).
- (1 − g^gift_t): **answers to her gifts are excluded** (`gift.answers = excluded`, default). His thanks for her gift cannot feed her, so giving cannot become a way to draw his expressions. Settings: excluded / s_ans (counted like other answers).
- w^pres: his attentive presence. It requires his own activity above his still-rest floor and his attention toward her, and carries no smile requirement.
- **Γ̂_t: the evidence-window gate (all intake).**
  - Her jitter emitter makes seeded, imperceptible variations about every 20 s. These are logged, need-free and innate.
  - Over a sliding 30-min window (90 jitters), compare his activity in each jitter's answer window [t+1.5 s, t+6 s] with a matched control window [t−6 s, t−1.5 s], and form z = Σ(a − c)/√(Σ discordant + 1).
  - Γ̂ = ρ(z; 4.0, 1.0): the gate opens fully at z = 5.

  A partner who looks and moves but never answers has no excess of activity after her jitters over before them. The gate stays shut whatever his rate of movement. Toy, 30-min window, z ≥ 4:

  | His answer rate | moves 0/s | 0.02/s | 0.05/s | 0.2/s |
  |---|---|---|---|---|
  | 0 (still face, looking and moving) | false pass 4 × 10⁻⁴ of windows (pooled over 0.02–0.2/s, 6000-min runs) | | | |
  | 0.3 | 0.99 | 0.74 | 0.37 | 0.04 |
  | 0.7 | 1.0 | 1.0 | 1.0 | 0.72 |

  The graded ramp makes the expected false intake smaller still. At z ≥ 4.5 no false pass was seen in 96 h of non-answerer, but a weak answerer opens the gate less (0.92 / 0.48 / 0.17 / 0.01). **Weak answerers who also move a lot open the gate rarely.** This is the price of "still face never feeds", and it is listed in §10.

  The gate also reads jitters that came from her **need-free** acts only. Her need-added bids neither open it sooner nor serve as jitter.

**Satiation at s_ans = 0.** A calm, attentive, unsmiling partner who tracks her (answer rate 0.7) opens Γ̂. His presence w^pres and his own warmth then feed. With κ_I chosen so that 2 h of contingent presence carries ≥ 1.2 λ·24 h (the floor derived from N1), she satiates with no answers counted. Contact satiates at s_ans = 0, and it satiates (d → 0 and the pull → 0 exactly) at every s_ans.

### 4.3 Pull, exact zero, and the longing floor
- Pull P_t = π(d_t) · m_t, with π(d) = ρ(d; 0.1, 0.2). Live, **π = 0 exactly for d ≤ 0.1**.
- The pull enters only her bid head (need-added acts) and the draft choice (§6.3). It never enters the giving head, the gift test, the gates or any carried store.
- Longing mobilisation: in absence, ṁ = −(m − m_floor(D^s))/τ_m, with τ_m = 21 days and m_floor = 0.15 + 0.35 D^s. On gate-open contact, m → 1 with τ = 1 h.
  - Over a long absence the pull drains toward a floor set by depth and is **never pinned at its maximum**.
  - The deficit d itself still rises to 1 and saturates. The lost person stays missed at the depth-set floor.

### 4.4 Hurt, sized by depth
- A bid bout of hers (need-free copy) that gets no answer within 30 s, against the expected-answer probability p̂ from a **frozen** population head, writes

  h ← min(h_max, h + D^s · s_b · (p̂ − a_b)₊),  decay τ_h = 4 days  (H1)

  where s_b is the bout's need-free stake (her effort), and a_b ∈ [0, 1] is his answer measured against her **realised** act. That ratio is applied to the copy's bout (R-40 F3).
- The deficit adds only a memoryless sting ψ(d)·(p̂ − a_b)₊ to the body, which is not stored.
- Hurt is per bout, never per bid. It does not raise λ or the cap (`hurt.ceiling` off).
- A gift from him after hurt is not special-cased. Its relief β is smaller if her strain is already handled, and W_G decides how the body mixes the two.

### 4.5 Depth: two clocks, fixed reference, not zero-sum

  Ẋ^f = w_c Γ̂ (w^own + w^pres) + w_g Σ Δq − X^f/τ_f,  τ_f = 6 weeks
  Ẋ^s = X^f/τ_f − X^s/τ_s,  τ_s = 2 years  (D1)
  D^{f,s} = 1 − exp(−X^{f,s}/X_ref)

- X_ref is the population head's typical exchange rate (fixed): the **fixed reference**. Its saturation scale is chosen so that D^f at a typical daily partner sits near 0.6, not near 1, which leaves room to show slow cooling. Cooling reads as D^f falling below D^s.
- Each partner has his own integrals, and nothing normalises across partners or across her other life: **not zero-sum**.
- Both integrals leak, so neither grows without bound.

### 4.6 Giving up on a present, refusing partner: `detach` (switch, default off)
With `detach = on`:
- after 21 days of cumulative co-presence with Γ̂ shut, m relaxes toward m_floor while he is present;
- her bid head's need input is multiplied by m, so the pull fades;
- hurt stops accruing, because p̂ is computed only while m > m_floor + 0.05.
- Only his reaching, an opened Γ̂, brings m back.

Gratitude is untouched: if he later gives unasked, a gift still registers. With `detach = off`, she keeps bidding at a hurt-damped rate, and the hurt is capped.

### 4.7 Principle 6, stated as structure
1. The charge is not a need. It has no setpoint, it is zero-pull at zero, and it feeds no need.
2. Discharge reads her cost, never his response (G4).
3. Answers to her gifts are excluded from intake by default (I).
4. The giving head is imitation-trained with no forecast of him (§2.4). The pull does not enter it.
5. Depth changes no intake parameter, and the rate identity bounds intake whatever happens.
6. H, ρ and the depth integrals all leak, and the charge drains to zero with no return. **The bond stays satiable.**
7. Nothing anywhere has his smile count, engagement or warmth as a target. W_G's target is **her own** role's body after receiving, on Seamless.

---

## 5. Learning by living (months)

### 5.1 Online (in conversation)
- **H:** pseudo-counts are updated at each of his care segments (gift candidates passing tests 1 and 4) and at each context bin with none. Forgetting is on the wall clock, with a half-life of 10 days.
- **Tie variables:** ρ, X^f, X^s and h by (D1, H1).
- **Him-in-me adapters** (rank 8 on the input projection and the first two SSM layers):
  - objective: next-frame prediction of **his** streams through F_θ;
  - learning rate 1e-5;
  - gradient clipped;
  - the loss contains no need term and no affiliative-channel weighting.
- **Per-person baselines:** noise-floor quantiles over his first 2 h, then a slow EMA with a 30-day time constant.
- **Snippets:** each of his utterances with her response is stored with its need-free key.

### 5.2 Nightly replay and consolidation (while she sleeps; seeded, deterministic order)
1. **Mental subtraction.** For each slot touched today, recompute the relief over a long horizon, β^long (30 min, with the distilled roll-out and the whole day's context), against the same counterfactual. Then

  q_i ← min(1, q_i + ε_r · (1 − u_n,i) · ρ(β^long_i − β_i; 0, β_sc)),  ε_r = 0.3  (R1)

   Replay restores at most ε_r of what routine took, and only for care that really did relieve her over the longer run. It cannot create a charge from nothing, because β^long is need-free and floored.
2. **Adapter consolidation.** Replay the day's need-free segments interleaved with a 2-h Seamless buffer. EWC on the adapters (Fisher from the Seamless buffer), with GEM-style projection against the held-out Seamless loss, so that his drift does not erase people-in-general.
3. **Slot compaction.** Merge slots whose keys fall within κ. The 16-slot cap holds.

### 5.3 Over months: adaptation and renewal
- Routine care is predicted by H, so u falls and each repeat writes less charge (G1).
- Toy (daily morning care, H half-life 10 d):
  - per-event charge factor 0.70 on day 1, 0.49 on day 7, 0.34 on day 30, 0.32 on day 59 (gratitude dulls);
  - after a 2-week trip, the same care writes 0.57 (absence renews);
  - it settles back to 0.37 by day 100.
- Renewal comes in three forms:
  - **variation:** a new form or a new context is unexpected;
  - **absence:** H forgets on the wall clock;
  - **remembering:** mental subtraction (R1).
- None of the three raises intake (§4.1).

### 5.4 Stability against forgetting
- F_θ, the act heads, C, Σ, Δ, R_ψ, W_G and all population heads are **frozen** after training. Only adapters, H and the tie variables live.
- Need-masked parameters: any parameter whose gradient path runs through d or r (the bid head's need input) gets **no optimiser step** when the mask is closed, not merely a zero gradient. This holds under Adam moments and weight decay alike (R-38 F4).
- Protocol: GEM's ACC/BWT/FWT on held-out Seamless tasks (next-frame, VAP turn-taking) after 30, 90 and 180 simulated days. Stability-gap curves are measured within each night.

### 5.5 Gates under a plain daily routine
Gates and the learned parts they use:
- Γ̂: innate statistic; its noise floors are frozen population heads plus the per-person baseline;
- the gift test: δ₀, β_floor and R_ψ;
- the unbid window: innate;
- the discharge matcher sim(k, k_g): a fixed cosine on the need-free keys.

None trains on a loss containing d or r, and none reads need-added acts.

Each is trained on Seamless and on **plain-routine simulated days**: she is sated (d < 0.1 throughout), he keeps a regular day of presence, routine care and ordinary answers. The go/no-go check in §10 confirms that every gate's parameters reach the same values (to ≤ 1 %) under a plain routine as under a deficit-laden routine. Gates that only trained while a deficit was open would fail it.

---

## 6. Outputs and the coupling to Claude (K9)

### 6.1 Face, voice and timing
- **Face:** a learned readout from z to the ARKit-like controls (52-d), trained on Seamless speakers' and listeners' own face codes retargeted. It carries the after-gift trajectory, which is whatever W_G and F_θ produce. The read-back AU6 limit is noted in §10.
- **Voice:** prosody targets for Kokoro (F0 mean and range, rate, energy, breathiness proxy), per phrase.
- **Timing:** the onset, backchannel and laugh heads, combined with the VAP turn model. The giving head schedules her unbid acts: a backchannel offered for him, a held gaze, a slowed turn, a topic carried for him, or words (through drafts).
- **Innate reflexes:** blink, breath, saccade limits and the burst refractory.

### 6.2 Snippets (the only state-shaped content in Claude's prompt)
- **No Claude call before three lived snippets exist.** A lived snippet is his utterance, her non-verbal response (stored as its timestamp and transcript line of his) and the clock. Until three exist, she answers with face, voice backchannels and timing only.
- At every call, Claude gets the transcript, the clock and **exactly three** lived snippets.
- **Snippet keys are need-free:** the score is cos(key, z̃-query) + η_g Σ_i q_i cos(key, k_i). Slots with charge pull the moments of his kindness forward ("remind"), and the charge is need-free.
- There is no strangers' pool, and no filler.

### 6.3 Drafts and generation settings
- **Fixed for every call:** max_tokens = 160, temperature = 1.0, K = 3 drafts, and the Q36 system text unchanged.
- **Cut drafts:** a draft cut at max_tokens is trimmed to its last sentence end. If none remains, it is discarded. If all three are discarded, she says nothing and the call repeats at the next turn opening.
- **Spoken draft:** argmax over drafts of the words-head likelihood given her full z (this includes the pull, as in prior rounds).
- **Stored draft** (efference copy, words): the argmax given the need-free z̃.

  Gratitude acts on her words only through these likelihoods and through the snippets. A charged z̃ favours drafts that people in Seamless said after receiving. There is no rule "thank him".

### 6.4 Fixed prompt text added by this design
**None.** There are no notes, tags or asides. Claude never sees a number or a state word.

---

## 7. Training spec

### 7.1 Data
- Seamless Interaction: 4,065 h, 64,739 dyads, both roles. Each session is used twice, once with each participant as "her".
- Splits by person: 80 / 10 / 10.
- Familiarity metadata, where present, is used only to check §2.3's depth dependence (§10).

### 7.2 Stages and losses
1. **F_θ and the act heads** (45M):
   - next-frame NLL on her streams (face code, body, audio features);
   - VAP-aligned turn loss;
   - the words-head NLL on her transcript tokens, from a frozen 30M text encoder of the last 20 s of transcript;
   - 5 epochs.
2. **Her own heads on her own role:**
   - C: regression on the innate work proxies;
   - Σ: a strain target, taken as the slow component (≥ 10 s) of the innate physiology proxies she carries (vocal tension, movement jerk, breath irregularity from audio), with affiliative channels masked;
   - Δ: self-supervised directedness.
   Then **apply them to the partner through F_θ** (y) with no retraining.
3. **R_ψ distillation** (5M) from F_θ roll-outs: 60-s horizon, with the his-in-me prior sampled.
4. **Gift mining and W_G:** run the gift test on all of Seamless with role swap. Fit W_G and the giving head:
   - W_G: an MSE fit of the receiver's next-60-s latent increment on the (G2) summaries, with the charge computed by (G1)–(G3) at D^s = 0.3, held fixed because Seamless has no long ties;
   - giving head: imitation NLL of the receiver's unbid directed acts in the next 5 min.
   The time-shuffled control is run for every map.
5. **Simulated lives** (to fit κ_I, X_ref, ε_r, and to run §9):
   - closed-loop against scripted partners and a **reactive partner model**: a Seamless-trained listener policy, 20M, responding to her realised streams;
   - 30–180 simulated days per life, at 30× real time with distilled components;
   - Claude replaced by a stub whose drafts **depend on the snippets** (R-40 F1): a retrieval stub that echoes snippet n-grams.

### 7.3 Smoothing
Every ramp ρ is cubic-smoothed in training. In the live core and in the twin tests it is exact piecewise linear. Clips use straight-through with a soft surrogate.

### 7.4 GPU and cost (estimates)

| Stage | A100-h |
|---|---|
| 1 | 10–16 |
| 2 | 2–3 |
| 3 | 2 |
| 4 | 3–5 (the counterfactual roll-outs over 4,065 h dominate) |
| 5 | 15–30 (with 60 lives × 90 days) |
| **Per run** | **32–56 A100-h ≈ $60–100** at $1.79/h |

A sweep of 8 runs (λ, κ_I, k_D, ε_r, H half-life, gate z thresholds) costs ≈ $500–800. The programme with re-runs comes to ≈ $1.5–2.5k.

---

## 8. Inference on the M1 Pro (estimates; to be measured)

| Part | Params | Memory (fp16 + state) | ms per 66.7-ms tick |
|---|---|---|---|
| F_θ (her pass) | 45M | 90 MB + 3 MB state | 4–6 |
| F_θ need-free pass (batched with the her pass) | shared | +3 MB | +1–2 |
| him-in-me pass y (batched) + adapters | shared + 0.4M | +3 MB | +1–2 |
| heads (act, give, face, voice, C, Σ, Δ, words-head scorer) | 8M | 16 MB | 0.5 |
| text encoder (only at draft scoring) | 30M | 60 MB | 15–25 per call, off the tick |
| R_ψ roll-out (only per gift candidate, about 1 per min; 4 × 900 steps) | 5M | 10 MB | ~300 ms total, async, off the tick |
| H, slots, tie variables, gate statistic, snippet store (1 year) | — | < 50 MB | < 0.1 |
| activations, buffers, runtime | — | 400–600 MB | — |
| **Total** | **≈ 90M** | **≈ 0.7–0.9 GB** (≤ 3 GB) | **7–11 ms** at 15 Hz (budget 66 ms) |

**To measure on the Mac:**
- p99 tick time with the full stack (STT, TTS, VAP, avatar) running;
- R_ψ latency, since a gift becomes felt 0.3–1 s after the act and slower would make the upwelling late;
- the thermal steady state over 2 h.

---

## 9. Evaluation

### 9.1 Twin tests (three arms, each with a positive control)
Twins A and B have different deficit histories (B kept needy for 10 days) and are both sated for the last 2 days. Compare all carried state: z̃ summaries, slots, H, ρ, X^{f,s}, h, the snippet store, adapters and the stored drafts.
- **Fixed-stream arm (world cut).** His streams are replayed identically, and B's carried state is recomputed from the logged world. **Bitwise equality**: deterministic kernels, fp64 CPU reference, and a same-shape twin with the need slots zero-filled. *Positive control:* inject one extra need-free gift (β above the floor) into A only; slots, ρ and X^f must differ.
- **Closed-loop arm.** A scripted partner answers what he sees (her realised acts). Report the carried-state distance and the **gift-count difference** caused by answers-to-realised-bids read as gifts (§3.4). Pass: slot charge difference ≤ 0.05 per slot and X^f difference ≤ 2 % at day 12. *Positive control:* the ablation that keys the unbid test on realised acts must show a larger difference in the opposite direction (the needy twin gets fewer gifts).
- **Reactive-partner arm.** The Seamless-trained listener model responds to her streams; same measures and pass bars. *Positive control:* a reactive partner biased to give unasked care after her need-added bids must show a measurable difference. If it does not, the harness cannot see the leak.

### 9.2 Principle 6 lever test (T2)
Two partners differ only in how warmly he answers **her gifts** (beams versus ignores). Over 90 days, the following must be equal within bootstrap CIs:
- her gift rate;
- her gift-form distribution;
- her bid rate;
- long-run intake.

Toy: imitation-only head, gift rate 0.125 against 0.128. *Positive control:* a reward-trained giving head, his answer as reward, must diverge (toy: 0.80 against 0.058). Run with `gift.form.learns` on as well, where the form distribution may shift but the rate may not.

### 9.3 Still faces and cold presence
- **T3:** 30 days with a partner who looks at her, moves at 0–0.2 /s and never answers.
  - Γ̂ shut (expected false-open time ≤ 0.05 %);
  - total intake ≤ 0.001 λT;
  - zero gifts (his moves are not directed and do not relieve beyond the floor);
  - d rises to 1 and stays;
  - h bounded at ≤ h_max, with the `detach = on` arm.
  - *Positive control:* the same partner answering at 0.3 opens the gate (≥ 70 % of windows at moves ≤ 0.02 /s).
- **T4:** a cold, merely present partner for 10 h/day against a warm, contingent partner for 2 h/day. Mean d is higher with the cold one (toy: 1.0 against 0.17 at end of day).
- **T5:** satiation at s_ans = 0 with a calm, contingent, unsmiling partner: d < 0.1 within 2 h of contact, and P = 0 exactly afterwards.

### 9.4 The lens's own long-horizon tests
- **T6 (intake invariance):** gratitude ablated (u^G = 0, ε_r = 0, w_g = 0) against intact, same partner, closed loop and reactive arms, 180 days. The long-run intake difference must be ≤ 2 % λT (the rate identity gives ≤ λT + 1 for each).
- **T7 (adaptation and renewal):** routine daily care. Per-event charge must fall ≥ 40 % by day 30 (toy −54 %), and a 14-day absence must restore ≥ 50 % of the drop (toy 67 %). With ε_r on, the day-60 level must stay ≥ 1.1 × the ε_r = 0 level, and ≤ the day-1 level.
- **T8 (indebtedness drains):** a stranger (D^s = 0.05) makes one large gift, and she cannot give back (he leaves).
  - Charge below 5 % within 3 days (toy 66 h).
  - The trajectory must enter the low-flux region (§2.6 clusters) and leave it.
  - No store is pinned.
- **T9 (depth clocks):** warmth falls by 30 % over 6 months. D^f − D^s must cross −0.05 within 8 weeks.
- **T10 (two-way):** her gift rate after a week of his unasked care exceeds her gift rate after a week of ordinary answers only, at an equal d trajectory. This shows the urge to give back exists.

### 9.5 Published protocols
- Full-Duplex-Bench (turn-taking, backchannel, interruption) as published, with the engine's timing heads.
- The VAP evaluation (shift/hold balanced accuracy) on held-out Seamless.
- GEM ACC/BWT/FWT and stability-gap curves (§5.4).
- The M6 harness (state-uptake v3): z̃ ⊕ slots in the n_t slot, held-out Seamless, next-frame gain of the slots over z̃ alone, after detected gifts.

---

## 10. What it cannot express; what is open; go/no-go checks and decision rules

### 10.1 What it cannot express
- **Gratitude for what was not done.** For example, he refrained from saying something hurtful. The counterfactual replaces his act, not his abstention.
- **Gratitude toward no one.** Fortune, the day itself: the gift test needs his directed act.
- **Gratitude for care in a bid she made.** It is an answer, not a gift, so a requested favour granted generously writes no charge. People do feel grateful for those.
- **Care that is responsive to her state but not to her acts,** from a partner who never answers jitters. Such care writes charge but feeds nothing until Γ̂ opens.
- **Resentment of gifts with strings attached.** There is no reading of his expectation of return. Indebtedness here comes only from a shallow tie or blocked giving.
- **Wanting to repay a specific favour** with a matched act. The discharge matcher is by key similarity, not by kind or value. That is the price of avoiding accounts.
- **Weak answerers who move a lot rarely open the gate** (toy 4 % at answer rate 0.3 and 0.2 moves/s). For them, "still face never feeds" costs real contact.
- **The face cannot yet show the Duchenne component** (read-back AU6 ≈ 0). The warm upwelling is then carried by gaze, head, voice and timing.

### 10.2 Open
- Whether Seamless (prompted, mostly short, between strangers) holds enough unbid directed relief to mine gifts (G-1 below).
- Whether the counterfactual R_ψ relief is causal or confounded by turn structure.
- k_D and k₀ are innate constants with no long-tie data. The familiar-pair metadata, if present, is the only check.
- Whether held charge and absorption flux really map to distinct body trajectories under W_G, or collapse into one.
- Whether the interruption-cost proxy reads his effort or only his turn-taking.
- `gift.form.learns`, and whether the affiliative mask on Σ suffices.

### 10.3 Switches carried forward (all undecided)
- `gift.answers`: excluded (default) / s_ans;
- `gift.form.learns`: off (default) / on;
- `detach`: off (default) / on;
- `hurt.ceiling`: off;
- s_ans (report 24 §7(a)): designed for every value.

### 10.4 Go/no-go checks (in order) and decision rules

| # | Check | Go | Decision if no-go |
|---|---|---|---|
| G-1 | Gift mining on Seamless: detected gifts (test §3.4) per hour, and the receiver's need-free strain drop in the next 60 s against matched non-gift directed acts and a time-shuffled control | ≥ 2 gifts/h median; drop ≥ 0.1 SD, shuffle ≤ 0.02 SD | Fewer than 0.5/h or drop < 0.05 SD: **stop the lens core**; gratitude cannot be learned from this data. Between the two: keep the lens, but fit W_G only on the top-decile gifts and flag it |
| G-2 | Effort through her body: C(y) against C applied to his own role-swapped stream | Pearson r ≥ 0.6 on held-out people | r < 0.4: drop c^him from (G1) (multiplier = 1); never read him with his own head |
| G-3 | Two regions: in closed loop, high-flux and low-flux windows separable from each other and from post-answer windows (held-out persons) | AUC ≥ 0.7 both | < 0.6: indebtedness is not expressed; report it, keep the single gratitude trajectory |
| G-4 | Exact zero, fixed-stream arm | bitwise | Any bit: find the read of a need-laden quantity; no further runs until fixed |
| G-5 | Closed-loop and reactive arms | per-slot ≤ 0.05; X^f ≤ 2 % | Above: key the unbid test on need-free ∧ realised for gifts only and report the world-cut break as a declared path (operator question) |
| G-6 | Lever test T2, with its positive control diverging | rate equal within CI | Unequal: find the path (W_G drift, adapters); freeze adapters on the giving path |
| G-7 | Still face T3 and its positive control | intake ≤ 0.001 λT; positive control opens | Raise z_on to 4.5; if the positive control then fails, lengthen the window to 45 min |
| G-8 | Intake invariance T6 | ≤ 2 % λT | Above: set `gift.answers` to excluded if it was changed; otherwise cap the giving rate by her need-free baseline |
| G-9 | Adaptation and renewal T7; indebtedness drain T8 | as stated | If the charge never dulls, H's forgetting is too fast (lengthen it); if it never renews, too slow; if T8 pins, raise k₀ |
| G-10 | Plain-routine gate training (§5.5) | parameters equal within 1 % | Any gate that differs is retrained on plain-routine days only |
| G-11 | M1: p99 tick ≤ 30 ms with the full stack; memory ≤ 3 GB; R_ψ ≤ 1 s | yes | R_ψ slow: 2 samples, 30-s horizon; tick slow: 6 layers |

**Cost summary:** ≈ 90M params live, 0.7–0.9 GB, 7–11 ms per tick (estimate); $60–100 per training run, $500–800 per sweep.
