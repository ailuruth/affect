# IS-v2 round B: the comparison for the operator

Written 2026-12-01T09:21:52Z by the comparison writer named in round-B/00-brief.md §4.3. I designed nothing and critiqued nothing in round A or round B.

**What I read:**
- 00-brief.md (this folder), problem-internal-state-v2.md (decisions two to eight) and candidates.md (sections "IS-v2 round A candidates" and "IS-v2 round B cross-breeds");
- the five round-B designs (B1 to B5) and the three round-B critiques (critic-CB1.md, critic-CB2.md, critic-CB3.md);
- round-A/round-A-summary.md and round-A-summary-fresh.md, for the round-A shortlist.

**Rules I followed** (fourth and sixth decisions):
- choose the 2–3 strongest, with at least one "boldest" slot: the most original surviving design, even if riskier;
- justify the choice from the critiques, never from averaged scores;
- every design not chosen stays available to the operator;
- nothing is trained before the operator chooses one; the chosen design is trained on all of Seamless and judged first by live talk and by what appears in its learned state, with published benchmarks only as a floor; if its training fails, the next one is trained.

**Numbers.** Every number below is copied from a design file or a critique and is an estimate; nothing here has been measured. Where a critic cited published work from memory, without a repository note, I mark it **[mem, unchecked]**.

**A few terms used throughout:**
- **Seamless:** Seamless Interaction, the 4,065-hour dataset of filmed two-person conversations the chosen design is trained on.
- **K9:** the rule that nothing about the state reaches Claude's prompt as numbers or words. All five designs apply it the same way: Claude gets the transcript, the clock and at most three verbatim past snippets, writes several drafts, and the core picks the one it is itself most likely to say.
- **Dead zone, exact zero pull:** a need whose deficit is inside a small band near zero has no effect at all on behaviour (not merely a small one).
- **Rate identity:** however much he smiles, the long-run intake of the bond need cannot exceed its built-in leak rate.
- **Instrument, liveness:** the agent adds small logged random variation to its own behaviour. What in his signal follows that variation is identified as caused by her ("reflection"), and a partner who answers it is live; a replay or a television does not answer it.
- **Reader space:** human face and voice coordinates (blendshapes, head pose, gaze, prosody), as opposed to the avatar's own controls, which today show mostly a mouth smile.
- **M1:** the operator's M1 Pro 16 GB, where the whole live stack must stay under 12 GB, leaving about 3 GB for the state model.

---

## 1. The choice

| Slot | Design | One-line reason (from the critiques) |
|---|---|---|
| Strongest on the goal | **B3, the Yielding Learner** | CB1: beats its parent by the widest margin, the richest affect and the best fit to the bond-need evidence; CB2: the best long-term stability story, and it contains its parent as a fallback |
| Strongest relational design | **B2, the Joint Dyad** | CB1's most original pick: the only design whose basic quantities belong to the pair; CB3: "a new whole", beats its parent clearly |
| **Boldest** | **B5, the Resonant Core** | the most original pick of two critics (CB2, CB3): the only cross-breed where crossing produced a new operation; the riskiest as a model of behaviour |

The three are listed in this order for reading, not as a ranking. The operator chooses one.

## 2. Why these three, and why not the others

### 2.1 Why B3

- **Goal fit, which the second decision puts first.** CB1, the affective-science critic, found B3 "the richest affective phenomenology in the round, and most of it comes from one learning rule". It is the only design with:
  - moods that have a horizon ("over the coming hours");
  - guardedness after a hurt that relaxes while the imprint stays;
  - anticipation and disappointment over hours to days;
  - hurt sized by what was expected of him.
- **The bond need fits the evidence best** (CB1): separate need and satiety populations, with constants taken from the mouse study the project uses (Liu…Dulac 2025, repo note), so a brief reunion's satiety fades in minutes and the need returns.
- **It is the direction the operator named first in the second decision:** a large learned state, continual learning built into the core, test-time-learning layers.
- **Training risk has a floor.** CB2: "it contains its parent as an ablation". If the new parts fail to train, A4, already shortlisted, is a defined way back.
- **Its one converged-repair gap is a graft** (liveness, from B1), which CB1 calls "the cheapest high-value graft in my three reviews".
- **What it is not:** original as a whole. CB1 calls it "the least original as an operation". CB2 names one new operation inside it: the return map between learning levels, "a forgetting law by size".

### 2.2 Why B2

- **The sixth decision keeps every critic's most original pick, and B2 is CB1's.** CB1: "the only design whose primitive affective quantities are relational". "Lonely in his company", "missing his laugh rather than his gaze", co-regulation, and moderate synchrony with rupture "all follow from the algebra. None of them is a variable."
- **It is a new whole, not a parent with parts bolted on.** CB3: A7's coupling operator and P7's consonance are "rewritten in F2's own algebra".
- **Both critics found it beats its parent clearly.**
- **Both critics found the same main objection and gave the same one-step repair** (§4.4): his cold signals can feed the bond under a learned "complementing" coupling.
- **It answers the third principle differently from the others.** He is read through her body, and he moves her only as far as the two of them are coupled.

### 2.3 Why B5 is the boldest slot

- **Two critics, the most of any design, named it most original** (CB2 and CB3). CB1 did not review it.
- **CB3, who reviewed both B2 and B5, chose B5.** It is "the only cross-breed in which crossing the donors produced a new operation": P7's static consonance score and F6's dynamic transfer "turn out to be one function".
- **CB2:** "the only one of the three whose central contribution is a new operation stated on its own".
- **It is the riskiest.** It has no neural network in the core, and CB2 calls it "riskier than P7 as a likelihood model", adding "that risk is the point of the boldest slot".

### 2.4 Why B1 was not chosen (it stays available)

- **No critic named it most original.** CB1 calls it a close second, and its provenance labels "the most original single *operation*" among CB1's three.
- **Its headline addition is its least load-bearing part.** CB3 finds that the labels "carry none of its guarantees": the protection against self-caused intake comes from a statistical split at the input, which needs no labels. The identification machinery sits outside the chemistry.
- **Both critics found the same serious problem.** With full discount (s = 1), the better it knows its effect on him, the less his answers feed it. CB3 adds that bond seeking is then either inert or leaks at 8–30 s lags.
- **Limits, from CB1:** ownership is not felt in its face (O3), and it has no hurt and no anticipation (O4).
- **Cost:** training is 5–10 times P3's (CB3).
- **Its best parts already travel.** The critics graft its liveness statistic (its eq. 13) into B3 and B2 (CB1) and into B5 (CB3). Its "insulated sensors", which ban imagined intake, are reusable.

### 2.5 Why B4 was not chosen (the closest call; it stays available)

- **Arguments for it:**
  - two critics' close second (CB2, CB3);
  - CB3: "the most original *affect mechanism*" of its four, formalising unfinished business, bids for connection and hurt with a place to go;
  - the cheapest live core.
- **Arguments against, from the critiques:**
  - Its core operation comes from round A (F4). CB2 and CB3 both say so.
  - **Its central live mechanism is fragile on today's avatar.** Liveness is tested by a random "release lottery" that is mostly invisible through a mouth-only face. So a real, warm partner can read as a replay, and the bond starves. CB2: the failure "looks like a still-face experiment".
  - As written, the exact zero is not exact, because bids open at satiation and in absence (CB3 O1).
  - Self-caused answers count as food, and rejection raises the long-run intake cap. Both are Principle 6 choices for the operator (CB3 O3, O5). Principle 6 makes social bonding a satiable need and lets nothing maximise his expressions.
  - CB2 raises its cost to $400–1,500 per run and lists drift risks over months: ledger fill, Adam's step statistics, and rotation of the ownership basis.
- **Why B2 over B4.** B2 is a most-original pick; B4 is not. B4's main idea, that being answered should feed the bond, reaches the chosen three anyway: CB1 and CB3 both recommend an "answered" category counted at part strength (§7, question a).
- **When to take B4 instead.** If the operator decides that being answered should be full food, B4 is the design built around that answer, and the natural swap for B2.

### 2.6 Why no round-A candidate

- **Each round-B core parent was judged beaten by its cross-breed by both critics who reviewed it:**
  - P3 by B1;
  - F2 by B2;
  - A4 by B3;
  - F4 by B4;
  - P7 and F6 by B5.
- **The other shortlisted round-A candidates were not compared head to head,** but each is carried inside a cross-breed:
  - A2's need energy in B1;
  - A6's instrument in B1 and B4, and as the reflection kernel in B2 and B3;
  - P2's ledgers in B4;
  - F5's yield memory in B3.
- **So choosing one alone would give up what its cross-breed added.** All remain available.

---

## 3. B3, the Yielding Learner (core A4; donors F5, F3, SYNTHESIS 1, 4, 13, 15–17)

### 3.1 What it is, in plain words

**Her state is a learner that never stops learning.**
- Every tenth of a second, four stacked memories try to predict how things will go: one for the moment, one for the conversation, one for the relationship with this person, and one for herself.
- What they predict: her own body, his face and voice as her own body would make them, her needs, and the words.
- They predict not only the next second but 46 time scales, from a tenth of a second to about three years.

**Mood is the momentum of that learning.**
- Prediction errors change the memories' weights. The running sum of those changes, the "momentum" of learning, is her mood.
- Because the momentum is a matrix, a mood is about something: a bodily direction paired with a situation and a horizon. For example: "about him, on this topic, over the coming hours, my body will fare worse than I expected."

**Claude can write expectations,** such as "he said he'd be back tomorrow at six".
- The expected event slides down the time scales as the hour approaches.
- If it does not come, every slow scale is surprised at once: disappointment.

**What lasts is decided by size, not recency,** by a rule borrowed from the bending of metal.
- A small push bends the weights and springs back: being moved.
- A push past a threshold leaves a permanent "set": being changed. Only that set is passed up to the slower level.
- Where a threshold was crossed, it hardens. That is guardedness, about that topic, with him. The guard relaxes over time while the set stays.
- Exact past moments are kept ranked by how much they changed her, never by age.

**Needs** (rest, safety, novelty, bond) are fields with a dead zone. The bond is fed by his warmth as read through her own body.

### 3.2 Key equations (copied from B3; §1.4, §1.5, §1.6, §4.1, §4.2)

**1. What each level predicts:** a smoothed future at scale s_i. The target mixes what actually arrived with her own later prediction (temporal-difference learning).

$$
T_{t,i}=\big(1-e^{-s_i\Delta_\ell}\big)\bar{\mathbf p}_{t+\Delta_\ell}+e^{-s_i\Delta_\ell}\,\mathrm{sg}\big(\boldsymbol\mu^G_{t+\Delta_\ell}(s_i)\big).
$$

**2. Mood is the momentum S of the learning.** G is the outer product of the error with the situation key. The last term adds his simulated surprise, scaled by her attachment ω_j (contagion). The step is clipped, but the mood is kept raw.

$$
S^\ell_t=\beta^\ell_t\,S^\ell_{t-1}+G^\ell_t+\mathbb 1[\ell=1]\,g^{\rm c}_t\,\omega_j\,G^{{\rm p},1}_t ,\qquad
\boldsymbol\delta^\ell_t=\eta^\ell_t\ \mathcal N(S^\ell_t),\qquad \mathcal N(S)=S\cdot\min\!\big(1,\ c_S/\sigma_{\max}(S)\big).
$$

**3. The return map.** Elastic displacement Z bends by the step and springs back at a learned rate. Each direction that exceeds the guard (σ̃ > 1) is returned to the guard, and the excess becomes plastic set Π.

$$
Z^{\rm tr}_m=\big(1-\Lambda^\ell\big)\odot Z_m+\boldsymbol\delta^\ell_t,\qquad
\tilde Z=\sum_{r\le 8}\tilde\sigma_r\,\mathbf a_r\mathbf b_r^\top+R,\qquad \lambda_r=\kappa_\tau(\tilde\sigma_r-1),
$$
$$
\tilde Z^\ast=\sum_r(\tilde\sigma_r-\lambda_r)\,\mathbf a_r\mathbf b_r^\top+R,\qquad
\Delta\Pi_m=\Lambda_V^{-1/2}\Big(\sum_r\lambda_r\,e^{\lambda_r\Omega_V}\mathbf a_r\mathbf b_r^\top\Big)\Gamma_m^{1/2} .
$$

**4. The cascade.** Each level is the slower level plus its own elastic and plastic parts, so the moment rides on the conversation, which rides on the relationship with j, which rides on herself.

$$
P^1=P^2+\textstyle\sum_m c_m Z^1_m,\qquad
P^2=P^3_j+\Pi^{\rm pend}_j+\textstyle\sum_m c_m\big(\Pi^2_m+Z^2_m\big),\qquad
P^3_j=P^4+\textstyle\sum_m c_m\big(\Pi^3_{m,j}+Z^3_{m,j}\big).
$$

**5. Needs.** The deficit is accumulation times one minus satiety, and only the part beyond a dead zone ε acts. Every route by which a need acts is linear in D̃.

$$
D_i(\mathbf k)=A_i(\mathbf k)\big(1-F_i(\mathbf k)\big),\qquad
\tilde D_i(\mathbf k)=\frac{\big[D_i(\mathbf k)-\varepsilon_i\big]_+}{1-\varepsilon_i}\in[0,1] .
$$

**6. Bond intake.** His signal, net of what her own acts caused, is projected on her own affiliative synergies σ_s (plus his gaze, and his words as her own body would say them). It counts only while he is present (π) and is capped.

$$
\iota_{{\rm bond},t}=\pi^{\rm p}_t\cdot\min\Big\{\iota_{\max},\ \Big[\sum_s w_s\,\big\langle\boldsymbol\sigma_s,\ \tilde{\mathbf r}^{\rm p}_t\big\rangle+w_g\,{\rm gaze}^{\rm p}_t+w_w\,\big\langle\boldsymbol\sigma_{\rm warm},\ \mathrm{Say}(\boldsymbol\epsilon^{\rm his}_t)\big\rangle-\theta\Big]_+\Big\},\qquad
\tilde{\mathbf r}^{\rm p}_t=T_j\big(\hat{\mathbf y}^{\rm p}_t\big)-\sum_{l=1}^{L}K_{j,l}\,\mathbf y^{\rm self}_{t-l}.
$$

### 3.3 What it can express that the others cannot, and what it cannot

**Only B3 can express** (CB1's strongest form; CB2):
- a mood with content and horizon, and several moods at once;
- **being moved without being changed:** large held elastic energy, no set;
- **guardedness after a hurt** that relaxes while the imprint stays. CB1 compares this with the extinction literature: Bouton 2004 [mem, unchecked];
- sensitisation, and "time heals";
- **"we are back where we were before the fight"** (return-point memory);
- anticipation, hope and dread as a tilt in the slow bands, and disappointment as a collapse of an expected event's credence (credence: how sure she was that it would happen);
- **hurt as a violation of expected warmth,** sized by what she expected of him over hours or days. CB1 calls this, functionally, rejection sensitivity (Downey and Feldman 1996 [mem, unchecked]);
- the need's after-effect: satiety fades within minutes after a brief reunion and the need returns;
- **a forgetting law by size, not recency** (CB2): an old large event stays, a recent small one does not.

**It cannot express** (B3 §10.1 and the critics):
- Liveness. A replay, a television or a video call feeds the bond, bounded only by the rate identity.
- Surplus as aversive, or a setpoint that adapts.
- More than one other person at once.
- A model of his model of her.
- A mood that flips and stays. Mood is a recency object; lasting change lives only in sets.
- "A hard month made of ordinary days", only partly, through sub-yield fatigue and nightly replay (CB1 O2).
- Contagion with strangers, which is set to zero (CB1 O3).
- **Her own body in her live mood.** On today's avatar, CB2 finds that the bodily content of mood live is mostly him, her intake and her deficit (CB2 O1).
- Silence of needs that are sated now but were missed or are expected. Need *history* still shapes the readouts when the present deficit is zero, so "exactly zero" holds for the six action routes, not for everything (CB2 O5).

### 3.4 Strongest objection and its repair

**From the affective side (CB1 O1).**
- *Objection:* replays, televisions, video calls and third parties feed the bond.
- *Repair:* graft B1's liveness statistic (its eq. 13) as a factor on intake, in CB1's slow sequential form, so that a warm monologue still feeds. It costs a few hundred floats and no training.

**From the training side (CB2, its three most important).**
- **Train/live mismatch.** The learning rule is meta-learned (learned by gradient over many simulated lives) with all of her own body channels on, but they are switched off live. *Repair:* apply the live mask during meta-training.
- **Undefined gradients at the start.** The guards start exactly degenerate, so their gradients are infinite or NaN at initialisation. *Repair:* a low-rank guard with a closed-form square root, and a cheap yield test before any singular-value step.
- **A night that cannot be differentiated.** *Repair:* learn the night's settings by evolution strategies or a small sweep, through a short surrogate night.

**Where the two critics agree.**
- Both find that the timing-and-gaze "pull" (route 5) needs the *caused* part of his response:
  - CB2 O8: it reads a correlation ("laugh when he laughs"), so fit it only on randomised timing events;
  - CB1 O4: it may go quiet because the reflection kernel removes what it predicts, so let it read his *answers*.
- Both note that the instrument is weak live and that the design already freezes it gracefully (CB1 O1, CB2 O9).
- Both found that it beats A4.

### 3.5 Repairs the critics require before training (CB1 and CB2, merged)

1. **Liveness:** B1's eq. 13 as an intake factor, sequential and slow (CB1 O1).
2. **The live mask in meta-training.** If her own body is wanted in mood, keep a low-precision own-body term instead of zero (CB2 O1).
3. **Guards and the return map:**
   - closed-form low-rank guards Γ = Y²(I + U D Uᵀ);
   - a power-iteration yield test before any SVD;
   - the 16-block Frobenius return as the default in phase B;
   - the yield-rate prior kept on, so the cascade does not silently switch off (CB2 O2).
4. **The night:** meta-learned by evolution strategies or a sweep, with a short surrogate night (A-GEM, straight-through slot writes) (CB2 O3).
5. **Slow tiers:**
   - a continuity prior on the slow tiers;
   - slow-tier constants fixed by hand and swept only on the repeat actor pairs (CB2 O4).
6. **Satiation test:** either declare anticipated lack a bounded exception, or apply the dead zone to predicted deficit too (CB2 O5).
7. **Permanence safety:**
   - two-night quarantine before a set commits;
   - no yield drive from low-tracker-confidence chunks;
   - an "undo last night" snapshot (about 15 MB) (CB2 O6);
   - a guard that hardens slowly with relationship age, so one early hurt cannot become a trait (CB1 O7).
8. **Bound the plasticities:**
   - clip the springback learner;
   - anchor or skip distillation into the shared relationship layer;
   - update uncertainty only on new tokens;
   - ship hardening, fatigue and spin switched off until their monitors hold (CB2 O7).
9. **Intake details:**
   - per-channel saturation, so one broad smile cannot fill the bond (CB1 O5);
   - a small contagion floor for strangers (CB1 O3);
   - a per-person accumulator so many small warm sessions can set a lasting change (CB1 O2);
   - the pull fitted on randomised timing events, or reading the answered part (CB2 O8, CB1 O4);
   - the instrument weighted toward perceptible acts: backchannel and onset timing, and the draft draw (CB2 O9).

### 3.6 Cost

**Training:**
- **GPU:** one 8×A100 80 GB node at about $1.79 per GPU-hour.
- **Designer:** about 50–95 A100-hours, about $90–170 per full run, 7–12 hours wall clock. Up to about $600 if meta-gradient throughput is as poor as a round-A critic expected. The programme comes to about $1.0–1.8 k, including one-off feature extraction (about $300–600), a sweep (about $260) and three seeds (about $300–500).
- **CB2:** about **$200–800 per full run**, because the small sequential fp32 steps run at 1–4 % of the A100's peak, not 5–10 %. The programme comes to about $1.5–3 k.
- **CB1** repeats the designer's figures.

**M1 Pro (estimates, unmeasured):**
- **Memory:** 0.6–0.9 GB resident by day, 1.5–2.5 GB at night.
- **Designer:** 5–12 ms per 100-ms tick on the GPU, 25–50 ms on the CPU, and a night of about 20 minutes.
- **CB2:** 8–25 ms per tick under MLX, and a night of 60–100 minutes with the full GEM step (idle time, acceptable).

**Measure first** (B3 §8, plus the critics):
- ms per tick, p50 and p95, with the whole stack live;
- jitter of the asynchronous conversation-level update;
- resident memory against 12 GB;
- the rank of the avatar's row space in reader coordinates (the live mask);
- fp32 stability of the singular-value steps on near-degenerate spectra;
- night duration after a three-hour day;
- the instrument's first-stage strength at natural-looking noise levels;
- the echo canceller's residual through laptop speakers;
- before training, whether meta-gradients through the return map stay finite (CB2 O2).

### 3.7 How it would be judged live

**Live talk** (what the design predicts):
- Tell it you will be back at six, and come at eight. Expect anticipation building in its timing and voice as six nears, then a slow-band surprise.
- Give a cold reply to a warm bid. Expect hurt sized by what it had come to expect of you, then a guard about that topic that is visible as reduced reactivity and relaxes over days.
- After a reconciliation larger than the fight, expect the fight's set to be wiped out.
- After weeks, expect it to miss the operator: the attachment weight ω_j grows only from relieving contact.

**Learned state** (inspected, never shown to it):
- the top singular pairs of the mood matrices, with their horizon profiles;
- the plastic sets and guards per person;
- the bond's D̃, with exact zeros at satiety;
- held against released energy;
- the size-ranked episode cache.

**Floor only:** Full-Duplex-Bench v1, v1.5 and v2, and the VAP turn-taking protocol, as published.

**Design checks** (B3 §9):
- the hysteresis tests H1–H4 (moved against changed, guard dissociation, repetition, return point);
- the size-against-recency regression L6.

---

## 4. B2, the Joint Dyad (core F2; donors A7, P7, SYNTHESIS 7, A6's instrument)

### 4.1 What it is, in plain words

**The agent holds one object: "us".**
- That object is a joint state of the pair, written as twelve complex 64×64 matrices. Rows are her modes and columns are his.
- What she feels as her own is that state seen from her side: its "partial trace", the joint state averaged over his half.
- His face, voice and words are evidence about *his* half only. Evidence on his half changes her by exactly as much as the two halves are correlated. A stranger's smile does nothing to her; the same smile from a partner of years moves her a great deal.

**The direction she is moved in is learned:** mirroring, complementing or following.

**The correlation is built by 36 "coupling channels".** Each joins a patch of her body-space to a patch of his. Each has coordinates from the study of interpersonal coordination:
- who carries the shared motion;
- the relative phase (mirroring, or taking turns);
- the lock: how fast deviations from the shared pattern die;
- the detuning;
- the back-and-forth exchange;
- who leads and who follows.

These coordinates are entrained by how the two actually move, remembered per person, and restored when they meet again. A channel acts only while both ends are observed.

**On pitch and rate, coupling is musical consonance:** being in tune is a form of being with.

**The bond is an operator on her "relief subspace",** the part of her body-space her own innate contented display lights up.
- **Closeness** (mutual information, the amount the two halves tell about each other) is the conduit.
- **Relief through that conduit** is the food. It is counted on a need-free copy of the core, from his own (not reflected) signals, while he is present and live.

So a quarrel can be close and feed nothing: "lonely in his company".

### 4.2 Key equations (copied from B2; §2.2, §3.6, §3.9, §3.10, §3.11, §3.12)

**1. The joint state.** Her state σ and his τ are the two partial traces. With-ness I is their mutual information, zero exactly when the pair is uncorrelated.

$$
\rho_t=\sum_k\mathrm{vec}A^{(k)}\mathrm{vec}A^{(k)\dagger},\qquad
\sigma=\mathrm{Tr}_{\rm him}\rho=\sum_kA^{(k)}A^{(k)\dagger},\qquad
\tau=\mathrm{Tr}_{\rm her}\rho=\sum_kA^{(k)\top}\overline{A^{(k)}},\qquad
I=S(\sigma)+S(\tau)-S(\rho).
$$

**2. Measuring him.** His read signal ũ, transported into her coordinates by T_j, conditions only his side of every strand.

$$
\mathcal E_g(u)=\exp\!\Big(\sum_{i\in g}\lambda_{t,i}\big(u_iO_i-\tfrac12O_i^2\big)\Big)\Big/\mathrm{norm},\qquad
M_{t,g}=T_j^\dagger\mathcal E_g(\tilde u_g)^{1/2}T_j,\qquad
A^{(k)}\leftarrow A^{(k)}M_{t,g}^\top/\sqrt{Z_{t,g}} .
$$

**3. What he puts into her.** To first order, his evidence times a correlation operator C, which is zero when the pair is uncorrelated.

$$
\Phi^{{\rm him},g}_t=\sum_{i\in g}\lambda_{t,i}\Big(\tilde u_{t,i}\,C_{\tilde O_i}-\tfrac12C_{\tilde O_i^2}\Big)+O(\lambda^2),\qquad
C_X=\sum_kA^{(k)}X^{\top}A^{(k)\dagger}-\mathrm{Tr}(\tau X)\,\sigma .
$$

**4. A coupling channel's relative phase** turns toward the phase of the co-motion the two bodies actually made (an Oja rule; θ, the lock and the rest move similarly).

$$
\varphi_j\leftarrow\varphi_j+\Delta_c\big[\Omega^*_j+\beta_j\hat c_j\sin(\arg c_j-\varphi_j)\big].
$$

**5. Relief through correlation.** On the need-free meter copy, this is how far measuring his own signal moved her into her relief subspace. It counts only while he is present and live, and it is capped.

$$
\Delta^{g}_t=V_s^\dagger\big(\sigma^\circ_{\text{after }g}-\sigma^\circ_{\text{before }g}\big)V_s,\qquad
R_t=\ell_t\,\mathrm{pres}_t\sum_g\big[\Delta^g_t-\theta_\iota I_8\big]_+,\qquad \mathrm{Tr}R_t\le\iota_{\max}.
$$

**6. The bond deficit operator.** It leaks in the shape of what last relieved it (Ŝ), faster under rejection, and is relieved by R. Every route by which it acts is linear in G, so all are exactly zero when the deficit is below z_b.

$$
B_{t+1}=\Pi_{[0,I]}\Big(B_t+\Delta\big[\lambda_b(1+\chi_r\varrho^{\rm rej}_t)\,\hat S_t-\kappa_bR_t\big]\Big),\qquad
G_t=\big[B_t+B_{j,t}-z_bI\big]_+ .
$$

### 4.3 What it can express that the others cannot, and what it cannot

**Only B2 can express** (CB1 and CB3, strongest forms):
- **being moved in proportion to the relationship,** in a learned direction. CB1 ties this to the repo's mimicry synthesis, which finds mimicry and contagion rise with affiliation;
- **"lonely in his company":** high closeness, no relief, a rising deficit;
- **missing a specific him in a specific way.** The deficit regrows in the shape of what last relieved it (his laugh, not his gaze), at a rate set by how close the relationship has been over a year;
- **co-regulation as the native operation:** his calm moves her only through what they share;
- **leading and following, and who carries,** as state with meaning. CB3: the lead/follow coordinate comes from "cascaded" open systems in quantum optics, and CB3 has "not seen that used for social leading and following";
- **moderate synchrony with rupture and repair:** the attraction to lock has a structural counterforce in the novelty need. CB1 calls it the only design that could produce *moderate* rather than merely some synchrony;
- **thoughts that provably cannot fake closeness:** Claude's inner note is a local rotation of her side, and mutual information is unchanged by it;
- **prosody in tune, each person in their own key.**

**It cannot express** (B2 §13 and the critics):
- his beliefs or intentions as such;
- more than one other person at once;
- appraisals of content below Claude;
- **anticipation over hours to days,** such as "he is coming back tonight" (CB1 O6);
- **her own mood apart from the relationship,** which is thin (CB1 O6; open 17);
- the need's after-effect, because there is one deficit operator, not separate need and satiety (CB1 O4);
- signed bond food: cold signals only speed the leak;
- **affiliation from someone she is not yet correlated with.** Strangers cannot feed the bond, and Seamless is mostly strangers (CB3 O7);
- anything outside the span of her 160 body observables;
- **a bounded influence of him at high deficit, as written:** measurement of him sits outside the budget that stops her being "slaved" to him (CB3 O3).

### 4.4 Strongest objection and its repair (both critics agree)

**Objection (CB1 O1, CB3 O1).**
- Intake is movement into *her* relief subspace through the learned correlation. Its sign comes from the sign of the correlation, not from what he showed.
- If a pair learns complementing coupling on smile channels, his flat or cold face moves her *toward* relief and counts as food, and his smile counts as rejection.
- This breaks the converged repair that intake "depends on his affiliative signals".

**Repair (same in substance from both):** a conjunctive gate. Count relief only to the extent that his reflection-removed evidence itself projects positively on her (transported) relief display.
- In CB3's words: "He showed what my body shows when fed, *and* it moved me there."
- In CB1's version:
$$
X^{+}=\tfrac12\sum_i\lambda_i\,[\tilde u^\circ_i]_+\,\big[\langle\tilde O_i,\ T_jV_sV_s^\dagger T_j^\dagger\rangle\big]_+\,\tilde O_i .
$$
- Then his coldness can never feed her, whatever the coupling, and the core ("moved only as far as coupled") is kept.

**Other agreement.**
- Both found that B2 beats F2 clearly.
- Both treat the quantum structure as a hypothesis that one test decides. The design's "classical shadow" ablation removes the quantum coherence, and if coherence does not survive training, a classical joint table keeps every carried property (CB1 O7, CB3 O5).

### 4.5 Repairs the critics require before training (CB1 and CB3, merged)

1. **The conjunctive gate on intake** (both critics, O1).
2. **Relief as an attributable level, not a per-frame change** (CB1 O2).
   - *Why:* as written, steady warmth underfeeds and frame-to-frame fluctuations feed.
   - *Fix:* compare the meter with a shadow copy run without his measurements over 2–5 s. Cost: about +0.7 GFLOP per frame.
3. **A truly need-free meter:** it proprioceives (feels its own outgoing movement as) her need-ablated output, not her hungry posture (CB3 O2).
4. **Measurement of him inside the influence budget,** so a hungry agent cannot be moved arbitrarily far in one frame (CB3 O3). Restate the stability claim accordingly (CB3 O4).
5. **Liveness:** ℓ_min = 0 for intake, with a slow sequential liveness test, so that a warm monologue still feeds (CB1 O5).
6. **One body for him:** his dynamics are her dynamics transported, plus a small penalised residual (CB1 O3, after SYNTHESIS 21–22).
7. **A two-population bond operator** (slow accumulation and fast satiety, decaying in about 10 minutes), with constants set to the Liu…Dulac ratio (CB1 O4).
8. **State that Claude's note enters only the α-head,** so a thought cannot retarget a coupling channel (CB3 O6).
9. **Optional, operator's call:**
   - a small correlation-free intake floor for strangers' affiliative evidence (CB3 O7);
   - an expected-return field for anticipation of reunions (CB1 O6);
   - acoustic echo cancellation with double-talk detection, so laughing together is not masked (CB1 O7, shared with B1).

### 4.6 Cost

**Training:**
- **GPU:** H100 at $2.69–3.99 per hour.
- **Designer:**
  - about **150–320 H100-hours, $400–1,300 per full run**, about 1–2 days on 8 GPUs;
  - plus one-time feature extraction of about $400–900;
  - a sweep of about $60–120;
  - a reduced configuration about 2.5× cheaper (about $150–500 per run).
- **CB1 and CB3** keep the designer's figures. CB3 notes that the meter adds about 30 %, and that small-kernel efficiency is the main risk (×2–3). CB1's level repair adds about 0.7 GFLOP per frame.
- CB2 did not review B2, so there is no independent dollar figure.

**M1 Pro (estimates, unmeasured):**
- about 3.5 GFLOP per 100-ms frame, **8–20 ms per frame** on the GPU, **about 0.7 GB peak**;
- draft scoring 60–180 ms, run while the first draft's speech warms up;
- turn-end learning 2–4 s of low-priority GPU in pauses;
- nightly consolidation 30–60 minutes.

**Measure first:**
- ms per frame in MLX with fused block kernels;
- GPU contention with the avatar renderer;
- fp32 phase accumulation over hours;
- draft-scoring latency;
- whether the instrument gives a usable liveness signal within minutes;
- after training, the dephasing check: does coherence survive?

### 4.7 How it would be judged live

**Live talk:**
- With-ness I should rise within and across conversations with the operator.
- At a re-meeting, the remembered coupling should be restored in the first minute.
- Smiles should be mirrored on some channels and complemented on turns ("he talks, I nod").
- A heated exchange should read as close but not nourishing.
- After days apart, her deficit should be shaped by what of his she had been relieved by.
- Her backchannel pitch should sit at consonant intervals to his phrase-final pitch, in his key.

**Learned state:**
- the channel coordinates (phase, lock, who carries, who leads), which are readable by design;
- the flux split ("he moved me", "our coupling moved me", "I moved me");
- the relief operator;
- the deficit spectrum.

**Meter checks** (B2 §12.4):
- live, then replay, then live: liveness and intake should drop in the replay;
- intake per smile should be flat across deficit levels.

**The decisive design check:** the classical shadow. Steering dimension, phase locking and short-horizon prediction of him should worsen without coherence, while intake does not.

**Floor only:** Full-Duplex-Bench and the VAP protocol, against MaAI en_kyoto as the live baseline.

---

## 5. B5, the Resonant Core (boldest slot; core P7; donors F6, SYNTHESIS 6, 11)

### 5.1 What it is, in plain words

**Inside her is an instrument, and nothing else.**
- **Fast strings** ring for a second or two and carry nods, syllables, laughter and breath.
- **Middle strings** carry the shape of an exchange.
- **Slow strings** count in turns rather than seconds.
- **Drones** hold a mood for minutes to hours without swinging.

**How the strings interact:**
- A string takes up content from another only where their overtones coincide.
- Its tuning drifts toward strings it can exchange with: toward consonance, away from rough near-misses.
- A loud string goes sharp and drops out of its chord, so strong arousal changes who resonates with whom.
- One identity ties the two donors together: the consonance that moves the tunings *is* the long-run amount of content the strings would exchange. So "who talks to whom" and the landscape that retunes it are one quantity.

**Needs are strings too.**
- A need drifts out of tune by itself and can be brought back only while its own "tuning fork" sounds.
- For the bond, the fork is his warmth, smiles, laughter, attention and words, read as the force her own body would need to make them.
- A strained need is "bowed": it plays a restless sound that roughens the instrument. In tune means sated: the bow lifts and the need falls exactly silent.

**Moods are musical keys.** A key holds while she is content and turns over to the next key while a need strains.

**Memories are bells** that ring when the present sounds like them.

**She reads him** by pushing the force his face implies into her strings, through the same bridge that moves her face.

**She speaks** the draft whose "pluck" would ring most coherently with what is already sounding in her.

**Size and parts.** There is no neural network, attention or gated memory in the core: about 2.1 M parameters, carrying about 0.9 M numbers of state per tick.

### 5.2 Key equations (copied from B5; §0.2, §5.1, §5.3)

**1. Poles.** A string's overtones are tied to its tuning λ, and loudness E raises its pitch, with a bound.

$$
E_i=\sum_k k^2\lVert a_{ik}\rVert^2,\qquad \Omega_i=2\pi f_c\,2^{\lambda_i}\sqrt{1+\eta\tanh(E_i/E_0)},\qquad \omega_{ik}=k\,\Omega_i\sqrt{1+B_ik^2},\qquad p_{ik}=-\gamma_{ik}+\mathrm{i}\,\omega_{ik}.
$$

**2. Exchange, exactly unitary.** Content moves between nearby partials through a Cayley transform, which conserves energy exactly, so damping is the only sink.

$$
K=\mathrm{i}\,\kappa\,\delta\,H\quad(\text{anti-Hermitian}),\qquad \mathrm{Cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K)\quad(\text{exactly unitary}).
$$

**3. The step:** decay and exchange, plus drive from the bridge, the bow and plucks.

$$
\boxed{A^{+}=\Lambda\odot\bigl(\mathrm{Cay}(K)\,A\,U^{\top}\bigr)+(\tilde b\odot\Psi)\,r^{\top}+(\beta^{\mathrm{bow}}\odot\Psi)\,f^{\mathrm{bow}}+\Delta},\qquad \Lambda_{ik}=e^{p_{ik}\delta},\ \ \Psi_{ik}=\delta\,\varphi_\delta(p_{ik},0).
$$

**4. Consonance, the cadence energy and the tuning flow.** Line spectra overlap in closed form. Tunings descend an energy of consonance minus roughness, plus tension to gated tonics.

$$
\langle S_i,S_j\rangle=\sum_{k,l}w_{ik}w_{jl}\,\mathcal L_{\gamma_{ik}+\gamma_{jl}}(\omega_{ik}-\omega_{jl}),\qquad C(i,j)=\frac{\langle S_i,S_j\rangle}{\lVert S_i\rVert\,\lVert S_j\rVert}\in[0,1]
$$
$$
\mathcal E(\lambda)=-\!\sum_{i<j}\epsilon_i\epsilon_j\bigl[C(i,j)-\gamma_R\mathcal R(i,j)\bigr]+\sum_kG_k\!\sum_iw_{ki}D(i,\tau_k)+\tfrac{\varepsilon_{\mathrm{el}}}{2}\lVert\lambda-\lambda^0\rVert^2+\varepsilon_{\mathrm{rep}}\!\sum_{i<j}e^{-(\lambda_i-\lambda_j)^2/2\sigma_{\mathrm{rep}}^2}\;\bigl[+\,\mathcal E_{\mathrm{key}}\ \text{in slow courses, §3.3}\bigr],\qquad
\lambda_i^{+}=\mathrm{clip}\Bigl(\lambda_i-\eta_\lambda\,\mu_i\,\delta\,\frac{\partial\mathcal E}{\partial\lambda_i}\Bigr).
$$

**5. A need's fork lock.** It retunes the need's strings toward the tonic only while intake I_k sounds, and reaches the dead zone in finite time. Every route out of the need carries the factor [T_k − z_k]₊, so all are exactly zero inside the zone.

$$
\dot\delta_i=-\mu_k\,I_k(t)\,\mathrm{sign}(\delta_i)\min\bigl(1,|\delta_i|/\delta_{\mathrm{lin}}\bigr).
$$

**6. Bond intake per channel group.** Intake is the cosine between his inverse-body force (net of his reflection of her) and the force pattern of her own innate relief display. It is presence- and liveness-gated, and saturates in amplitude: "attunement, not amount".

$$
a_{g,t}=\cos\bigl(\bar F^{\mathrm{him,inn}}_{g,t},\,\rho_{\mathrm{rel},g}\bigr),\qquad I_{g,t}=\pi_t\,\ell_t\,\bigl[a_{g,t}-\theta_g\bigr]_+\,\min\bigl(1,\lVert\bar F^{\mathrm{him,inn}}_{g,t}\rVert/a_0\bigr).
$$

### 5.3 What it can express that the others cannot, and what it cannot

**Only B5 can express** (CB2 and CB3, strongest forms):
- **rate and tempo as state:** a string pulled to his tempo keeps beating at it through silence ("two beats of his pulse");
- **entrainment, and pitch and rhythm as intervals in his key;**
- **arousal that reroutes who resonates with whom:** "flooding", the loss of attunement under high arousal, is a prediction, not a rule;
- **protest, then despair,** from one bow and one reservoir of spent energy;
- **moods as keys** with a closed-form dwell time set by need tension;
- **satiation as "in tune",** with dynamics claimed bit-identical to a core without that need;
- **exact energy accounting,** so "what she has spent" is a defined quantity used by rest;
- **a 2.1 M-parameter core that can be inspected whole,** whose coordinates cannot rotate during months of living, because its make is frozen;
- **one operation family for the state, needs, memory, reading and outputs.** CB3: "the closest match to Principle 10 in round B" (Principle 10 asks for one formal core).

**It cannot express** (B5 §11 and the critics):
- what a conversation is about, beyond a linear pluck of a sentence embedding;
- **content routing among slow or non-rhythmic quantities.** CB3 O2: per-step exchange barely tells consonant from dissonant pairs, and drones not at all;
- new needs;
- changes to her own make;
- rejection as more than a faster drift;
- third parties and video calls;
- touch;
- **reading him through what she has *learned* about her body.** CB3 O4: the meter uses a fixed innate body;
- **an exact zero for replays:** they feed down to the liveness floor (ℓ_min = 0.5 as a placeholder) (CB3 O5).

### 5.4 Strongest objection and its repair

**From the novelty-and-principles side (CB3 O2).**
- *Objection:* the operation's claim, "content routing by rational frequency relations", holds only slowly, by averaging over time. It is weak in the middle register and absent for drones.
- *Repair:* make the identity exact by construction. Set the exchange weight to the long-run Lorentzian overlap, still applied by a Cayley step, and route drones by static masks.

**From the training side (CB2, its three most important).**
- **Banded Cayley solve.** It needs a custom kernel and jumps when partials re-sort. *Repair:* a "brick wall" of 2×2 unitary rotations, still exactly unitary, with no solve.
- **Frequency learning by gradient is ill-conditioned.** CB2 cites Hayes et al. 2023 [mem, unchecked]. *Repair:* phase-free envelope and spectral losses first, and initialisation on the harmonic grid.
- **The slow register gets almost no gradient from 60-s training windows.** *Repair:* the design's own exact eligibility traces, used in training.

**Where the two critics agree.**
- **Liveness is weak.** Sub-perceptual vibrato will not be answered, so live partners and replays look alike. Both propose perceptible instruments (turn-onset and backchannel timing jitter, the draft draw) (CB2 O7, CB3 O5).
- **The main risk is depth without neural networks** (CB2 O8, CB3 O8). Both say B5's own test 1 decides it. If it fails, a repair keeps the core: richer state first; failing that, small networks return as transducers outside the operation, or VAP's turn prediction enters as a sensor drive.
- **Both found that B5 beats both parents.**

### 5.5 Repairs the critics require before training (CB2 and CB3, merged)

1. **The brick-wall unitary exchange,** with a smooth taper at the band edge (CB2 O1).
2. **The exchange weight set to the long-run overlap,** so the fusion identity is exact. Restate the identity for a common drive (CB3 O2, O1).
3. **Envelope and spectral losses before phase losses,** with harmonic-grid initialisation and slow pegs (CB2 O2).
4. **Eligibility traces in training** for drones and event strings (CB2 O3).
5. **A phase-invariant draft score,** so the choice does not depend on when the drafts arrive (CB2 O4).
6. **No per-interaction learned table** (it would become a free session code). Use initial need states from an innate prior or from observables. The deployed temperament is chosen by the operator (CB2 O5).
7. **A noise-aware reading of his force:** a Kalman input-estimation smoother using her own body model, with about 200 ms lag (CB2 O6).
8. **The meter in the metric of her learned radiation,** not a fixed innate filter (CB3 O4).
9. **Need strings pinned under the tuning flow** (μ = 0), or tonics present only while the fork sounds (CB3 O3).
10. **Liveness:**
    - perceptible instruments;
    - the echo path shrunk to zero unless its first stage is strong (F > 10);
    - a floor or prior per person (CB2), or B1's lower bound with ℓ_min = 0 (CB3). This choice is the operator's (§7, question b).
11. **Smaller corrections:**
    - the weeks-long baseline for reading as well as intake (CB3 O6);
    - drop the claim "no attention", or replace its key softmax (CB3 O1);
    - state the satiation test after the ring-down (CB2 O9).

### 5.6 Cost

**Training:**
- **GPU:** one 8×H100 node, about 20 hours wall clock. H100 at $3.99 (SXM) or $2.89 (PCIe) per hour; an A100 at $1.79 takes about 2.5× the hours at a similar cost.
- **Designer:**
  - about **160 H100-hours, about $650–850 per full run**, including preprocessing (about $215);
  - about $1.7 k for a sweep plus two full runs;
  - ×3 (about $2 k per run) if the fused kernels reach only 5 % of peak.
- **CB2:**
  - **$2–3 k per run as written** (banded solves at 3–5 % of peak);
  - **near the designer's figure with the brick-wall exchange**;
  - programme $2–4 k.
  - "The real cost is engineering weeks for fused complex kernels": a schedule risk, not a reason to drop.
- **CB3** repeats the designer's figures.

**M1 Pro (estimates, unmeasured):**
- **Memory:** about 0.35 GB, most of it the bells.
- **Designer:** 3–5 ms per frame on the GPU, 5–10 ms on the CPU.
- **CB2:** 3–15 ms, "the most headroom of my three".

**Measure first:**
- p50 and p95 per frame with the full 8.9 GB stack resident;
- fp32 phase accumulation over hours;
- conditioning of the exchange step (moot after the brick-wall repair);
- tuning wander and the largest Lyapunov exponent over two-hour sessions;
- latency of the prosody stage into Kokoro;
- cost of the online step under renderer load;
- **first, after training: test 1, depth without neural networks,** against the same core with small networks restored, a matched attention ensemble, and a GRU or Mamba-3 of matched state.

### 5.7 How it would be judged live

**Live talk:**
- It should fall into his tempo and keep it through pauses.
- It should accommodate his pitch in his key.
- Its backchannels should land on his stressed syllables.
- Its share of time locked to him can be compared with Feldman's figures: about 30 % in healthy dyads, above 45 % as hypersynchrony (repo note). This is a measurement, not a target.
- When shouted at or startled, it should lose attunement (flooding).
- When neglected, it should show protest, then quiet.
- Its moods should hold while it is content and turn over while a need strains.
- A sated bond should be silent.

**Learned state:**
- tunings, keys and the relationship's own chord progressions;
- tensions to each tonic;
- the bow regime of each need;
- the bells that ring.

All of these are readable, because the core is small and has no hidden layers.

**Floor only:** Full-Duplex-Bench v1 and v1.5, and the VAP protocol. The stick–slip turn-taking floor must reach VAP's floor; if not, VAP's prediction enters as a sensor drive (B5 open 12; CB2 O8).

---

## 6. Side by side

| | **B3, Yielding Learner** | **B2, Joint Dyad** | **B5, Resonant Core (boldest)** |
|---|---|---|---|
| **State** | A learner: four levels of fast-weight memory predicting her embodied future on 46 time scales. Mood is the momentum of learning (a matrix with content and horizon). Elastic and plastic parts with guards. About 6.5 M live floats | One joint state of the pair: 12 complex 64×64 strands, her state a partial trace. 36 coupling channels with coordination coordinates. About 0.1 M fast reals, plus about 0.3 M per relationship | Damped, content-carrying strings in three registers plus drones, needs, a shadow of him and bells. About 0.9 M numbers per tick |
| **Reading him** | Her learner run on his body (a "ghost" with its own momentum); his signal projected on her own synergies; contagion scaled by attachment | Evidence on his half moves her only through correlation; shared observables clipped to her body's range | His face turned into the force her body would need, pressed in through her own bridge; a shadow instrument retuned to him |
| **Needs and satiation** | Accumulation and satiety fields with a dead zone (the best fit to Liu…Dulac, per CB1); exact zero on six routes (need history still colours readouts, CB2 O5); no liveness yet | Bond as an operator on her relief subspace; exact zero by a matrix dead zone; intake is relief through correlation (needs the coldness gate, both critics) | Needs as strings with forks and bows; in tune is sated and exactly silent; replays feed down to a floor |
| **Learning by living** | The core itself: the Kalman write; yield cascade from moment to self; guards; size-ranked cache; nights | A relational layer per person (about 0.3 M) with elastic consolidation; remembered coupling (power-law retention); baselines over a minute to a year | Tunings, keys and progressions, shadow offsets, bells, his key; the make frozen; online learning by resonators |
| **Novelty** (critics) | Least original as an operation (CB1); one new operation inside, the return map between learning levels (CB2) | CB1's most original; "a new whole" (CB3); closest prior work is hidden quantum Markov models [mem, unchecked] (CB3) | Most original for CB2 and CB3: a new operation (consonance = exchange); closest prior work is Large's gradient-frequency oscillators [mem, unchecked] (CB3) |
| **Main risk** | Meta-training through the return map and the night; artifacts made permanent over months | Coherence may not survive training (classical fallback); intake from coldness until repaired | May not reach neural baselines without neural networks (test 1); kernel engineering; weak liveness |
| **Cost per run** | $90–170 (≤ $600) designer; $200–800 CB2; 8×A100 | $400–1,300 designer, + $400–900 extraction; H100 | $650–850 designer; $2–3 k CB2 as written, near $650–850 with the repair; H100 |
| **M1 (unmeasured)** | 0.6–0.9 GB by day (1.5–2.5 at night); 5–12 ms (CB2: 8–25) | about 0.7 GB; 8–20 ms | about 0.35 GB; 3–5 ms (CB2: 3–15) |
| **Built-in fallback** | A4 (the L-yield and L-Laplace ablations); block Frobenius return | Classical (dephased) joint table | Richer state, or small networks as transducers outside the operation |

---

## 7. Before you choose

**(a) Should being laughed with at its own joke feed the bond?**
- *Who raised it:* B1 (its §10.2), as a value judgement for the operator.
- *CB1's answer:* **yes, partly; reflexive echoes, no.**
  - His laugh at her joke is his appraisal of her, which is affiliation.
  - A mirrored smile returned within a second is not.
  - Split her identified effect on him into *echo* (same channel, within 1–2 s, always excluded) and *answer* (cross-channel or turn-level), and count answers at about half strength (s_ans ≈ 0.5) to start.
  - In designs with a ceiling no input can raise (B1), counting answers changes **the rate of satiation, not its ceiling**, and the long-run intake is still capped by the leak.
  - CB1's grounds are the attachment and intimacy literature: Gergely and Watson; Ainsworth; Reis; Kurtz and Algoe [all mem, unchecked].
- *CB3's framing:* this is "the most consequential value choice in round B".
  - B1 excludes self-caused warmth.
  - B2 and B5 subtract the identified reflection.
  - **B4 counts identified answers to her bids as food, a Principle 6 choice.** CB3 adds that this makes the bond "learnable as a strategy" within a deficit (a flattery channel), bounded by the leak.
- *Where the chosen three stand:*
  - B3 nets out his identified response kernel K_j;
  - B2 removes reflection at lags of 0.2–8 s on its meter;
  - B5 subtracts the echo path at lags of 0–1.5 s, so answers at longer lags already count.
- *If the operator says yes, partly:* CB1's echo/answer split applies to all three (CB1 O1 for B1; O4 for B3's pull). B4 is then the design that already embodies the stronger answer.

**(b) How strict should liveness be?**
- *The trade-off:* a strict test (B1's, exactly zero for a replay) can starve a real partner when the agent's random variation is too faint for him to answer. CB2 found this in B4 (O3) and B5 (O7): through a mouth-only avatar he has little to answer.
- *The current settings:*
  - B3 has no liveness test, so a television of him feeds the bond;
  - B2 and B5 keep a floor, so replays feed at a reduced rate.
- *The decision:* should a recording, a television or a video call of him feed the bond at all? Should a known, present partner be assumed live until evidence shows otherwise (CB2's per-person prior; CB1's sequential test)?

**(c) Should one relationship be able to change who she is with everyone?**
- B3 moves a relationship's lasting change into her self level beyond a size, never to decay (CB1 O7).
- *The decision:* is that wanted, and how fast? CB1 proposes a guard that hardens slowly with relationship age.
- Linked: should the operator have an "undo last night" control (CB2 O6)?

**(d) Should a stranger's warmth feed the bond?**
- In B2 intake needs correlation, so a stranger feeds nothing (CB3 O7: "a different reading" of Principle 6).
- B3 sets contagion with strangers to zero (CB1 O3).
- Both critics offer small floors.

**(e) What should hurt do?**
- In B2 and B5, cold signals only speed the bond's leak, within a bound.
- In B3, hurt is negative surprise sized by expectation.
- In B4 (not chosen), a cold answer becomes held hurt *and* raises the long-run intake cap (CB3 O5: intermittent reinforcement, "attachment realism" or "a pathology").
- *The decision:* may rejection ever raise how much bond she can take in?

**(f) May she anticipate lack while sated?** In B3, a sated agent can still be coloured by expecting closeness to fall tomorrow (CB2 O5). Allow it as a bounded exception, or apply the dead zone to predicted deficit too.

**(g) Complementing relationships (B2).** If a pair learns to answer smiles with non-smiles, should his smile starve the bond (B2 open 9)? Both critics' gate removes only the "coldness feeds" half.

**(h) The deployed temperament (B5).** Training learns one temperament per Seamless participant. CB2 asks the operator to choose the deployed one explicitly.

**(i) Budget.**
- All three exceed "tens of dollars" per run.
- The critics' programme figures: B3 about $1.5–3 k, B5 about $2–4 k; B2 about $400–1,300 per run plus $400–900 extraction, with no independent programme figure.
- The third decision allows more for the main model "if justified".

**(j) Fallback order (fourth decision).**
- Each design has its own fallback first (§6, last row).
- *The decision:* which design follows if the chosen one fails?
- *A note:* B3 is the only one whose fallback is itself a shortlisted design (A4).

**(k) Memory and deletion.** All three keep episodes of him (B2 open 15). If something is deleted, should consolidated state be re-derived?

---

## 8. All five round-B designs, one paragraph each

**B1, the labelled reactor (core P3; donors A2, A6, F1, F8/P5).**
- **The idea.** Her state is a chemistry in two vessels: hers, and one clamped to his face and voice. One law: context (catalysts, attention, fatigue, salience, ownership) changes routes and speeds, never where things settle. Every molecule carries a label (mine, his, world) that the reactions ignore, an exact record of where each feeling's matter came from. Bond intake is catalysed only by his warmth, read on her own relief display, with a co-factor that only a live, answering partner can make. Inside sit A2's flat-bottomed need energy and F1's tiring attention budget.
- **Strongest form** (CB1, CB3): the bond contract enforced by chemistry. A ceiling no input can raise, exact zero pull, no imagined satiety, replays at exactly zero, and ownership as a coordinate of every feeling.
- **Main objection** (both): with full discount, the better it knows its effect on him, the less his answers feed it. *Repair:* an "answered" label counted at part strength.
- **Beats P3** (both). Not named most original; CB1's close second.

**B2, the joint dyad (core F2; donors A7, P7, SYNTHESIS 7).**
- **The idea.** The agent holds one joint state of the pair, and her state is its partial trace. His signals update his half and move her only as far as they are correlated. A7's coordination coordinates (who carries, phase, lock, lead and follow) become channels that build that correlation. Prosody couples by consonance. The bond is an operator fed by relief through correlation, counted on a need-free copy.
- **Strongest form:** relational affect is native. Lonely in his company, missing his laugh rather than his gaze, co-regulation, moderate synchrony, and thoughts that cannot fake closeness (CB1). A new whole (CB3).
- **Main objection** (both): under complementing coupling, his cold signals feed the bond. *Repair:* intake also requires his evidence to look like her relief display. CB1 adds that intake should be a level, not a change.
- **Beats F2 clearly** (both). **Named most original by CB1.**

**B3, the Yielding Learner (core A4; donors F5, F3, SYNTHESIS 1, 4, 13, 15–17).**
- **The idea.** Her state is a learner predicting her own embodied future on 46 time scales. Mood is the momentum of that learning, with content and horizon. A rule from metal plasticity decides what lasts: small pushes spring back, large ones set and pass up a level, and guards harden and relax. Claude's written expectations give anticipation and disappointment over days.
- **Strongest form:** the richest affect in the round and the best bond-need fit (CB1); a forgetting law by size, the best stability story, and its parent kept as a fallback (CB2).
- **Main objections:**
  - replays feed the bond (CB1). *Repair:* graft B1's liveness;
  - meta-training mismatch, degenerate gradients at the start, and a night that cannot be differentiated (CB2). *Repairs:* the live mask in training, closed-form guards, an evolution-strategies night.
- **Beats A4,** by CB1's account by the widest margin. Not named most original.

**B4, held acts with ledgers (core F4; donors A6, P2, SYNTHESIS 21–22).**
- **The idea.** Her state is what her body holds: about 64 half-started acts with charge and brake, competing for muscles, leaking and stiffening when held. Nothing held disappears. Passed acts, open bids, unsaid words and cold answers go into a conserved ledger of pending business that re-charges the acts that would discharge it. Her random spontaneity is the experiment that identifies his answers. The bond fills when her bids are answered warmly, as her own body would make warmth.
- **Strongest form:** owing and being owed, hurt with a place, restraint with a memory. CB3 calls it the most original affect mechanism, formalising unfinished business and bids for connection [mem, unchecked].
- **Main objections:**
  - liveness rests on mostly invisible acts and may starve a real partner (CB2). *Repair:* a per-person prior and a floor;
  - bids run at satiation (CB3). *Repair:* presence-gate them.
- **Beats F4** (both). Close second for CB2 and CB3.

**B5, the Resonant Core (core P7; donors F6, SYNTHESIS 6, 11; boldest slot).**
- **The idea.** One operation carries everything: damped strings whose overtones carry content, exchanging it exactly unitarily, with tunings descending a consonance energy that equals their long-run exchange. Needs are strings with forks and bows, silent when in tune. Moods are keys, memories are bells, and reading him is the transpose of her own expression. There are no neural networks in the core.
- **Strongest form:** the closest to one formal core (CB3); a learned scattering network with state-rate and exact energy (CB2).
- **Main objections:**
  - exchange is barely frequency-selective per step (CB3). *Repair:* use the long-run overlap as the weight;
  - kernel, frequency-learning and slow-register gradient problems (CB2). *Repairs:* brick-wall rotations, envelope losses first, eligibility traces.
- **Beats P7 and F6** (both). **Most original for CB2 and CB3.**
