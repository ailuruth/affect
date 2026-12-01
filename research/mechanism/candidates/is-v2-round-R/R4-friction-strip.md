# R4: The Friction Strip. Bids and answers that can be held, slip, and be let go, on one conserved account (cross O1 × L2)

Round R, cross of **O1, the grasping body** (candidates/is-v2-round-O/O1-grasping-body.md; critiques CO1 §1, CO2 §O1) and **L2, the vortex dyad** (candidates/is-v2-round-L/L2-vortex-dyad.md; critiques CL2 §L2, CL3 §2). Written 2026-12-01 by an independent designer who opened no other round-P, Q or R design file.

**Binding:** round R's 00-brief.md and its chain: round Q, P, O, N and earlier briefs; pre-s7-fixes.md with its addendum (the shared answer set); Report 35 §4 and Report 36 §4; problem-internal-state-v2.md; brief.md Principles; the round-A designer brief with addendum 2.

**Checks marked [ran]** come from my numpy scripts in /tmp/claude-0/r4/ (strip.py, needs3.py, needs4.py, twin.py; listed in §12). They run toy parameters and say nothing about people.

---

## A. What each parent gives, and what is new

| From O1 (the grasping body) | From L2 (the vortex dyad) | New in R4 |
|---|---|---|
| The Grasp Step body: cables, obstacles, exact zero loads, a reading copy that closes on him, molds. | The **exchange strip**: her bids travel one way and his identified answers travel the other, as dipoles on a periodic channel at 10 ms. | **A meeting on the strip can hold.** Two dipoles in contact carry Coulomb friction with an exact stick region. "Met" no longer means only "swapped partners". It means a **held moment**: a bound pair that travels together for as long as the friction cone holds. |
| Friction with an exact stick region, plus slip and release decided by load × grip, not by time. | Exact, antisymmetric impulse transfer by provenance. "Who moved whom" is one conserved quantity. | **The load is mutual pressure:** λ = (m_his f_her + m_her f_his)/(m_her + m_his). Either side can carry a moment alone. It ends when the load falls below what the content mismatch needs (§0.3) [ran]. |
| Attribution of who began and who ended each contact, by counterfactual solves. | Content sets the impact parameter, so whether an answer meets a bid is learned. | **Hold criterion:** a moment holds iff the content mismatch Δy* < w + 2μλ/k. Content and pressure trade off in one inequality [ran]. |
| Memoryless need overlay; need-free carried state; a twin-test harness with a positive control. | The law reads the mood: slow need-free reads modulate the near field without breaking an invariant. | **One hold, two views.** The strip's contact load is the grip of her body's hold on the moment's token. When the moment holds on the strip, her face holds. When he slips it, the face's held shape loosens (O1's C6). Holding is the felt side of the exchange. |
| Snippet rule, fixed generation settings, go/no-go gates. | — | **Depth from the ledger:** a relationship's depth is the saturating integral of held load with him. Hurt is sized by that depth, never by the deficit (§4.4). |
| — | — | **The contingency gate from strip outcomes:** his attentive presence feeds the bond only while the recent share of her due bids that he met is high. It is counted per bid, not per unit time, so it cannot forget him (§4.3) [ran]. |

**Dropped from L2:** the vortex discs, Kelvin discs, the wall coordinates, the rail and the debt (hurt that sped the leak). The discs cost about 200 H100-h per run. In R4 their slow-memory role goes to O1's molds and routing. The strip keeps L2's far-field pair law between dipoles.

**Dropped from O1:** the per-token counterfactual attribution of shared moments on the body. It moves to the strip, where it is a closed-form two-body step. Ordinary body contacts keep O1's events.

### A.1 Known repairs carried (and where)

| Repair | Source | Where |
|---|---|---|
| Hurt sized by depth; the deficit term is memoryless and read only at read time; hurt never touches the leak or the stores | CO1 O1-1, Report 35 §4.1, Report 36 §4.5, CL2 O2 | §4.4 |
| No normalised bond gradient. Seeking scales continuously with s_ans and is not on/off at 0 | CO2 O1-1 | §4.5 [ran] |
| At s_ans = 0 answers do not count through the attentive channel: the attentive answer part is subtracted, and attention is closed while a due answer is absent | CO2 X4, O1-2 | §4.3 [ran] |
| Still face: only the continuous gate, so there is no one-tick chatter. D with a still face ≥ D without, at every tick | CO2 O1-5 | §4.3 [ran] |
| Need-free efference copy for face, words and timing; tested against a never-needy twin | CL2 O1, CL3 O1, X2; CO2 X1 | §4.2 [ran] |
| Frozen population bid head ("due") | CL2 O4, Report 36 §4.4 | §4.3 |
| Rotation limit restated | CL2 O5a | §0.5 |
| Projection-root qualifier | CL2 O5b | not needed: the strip has no projection (§0.5) |
| Known partner live until a recording test fails | Report 35 §4.4 | §4.3 |
| Sensitisation capped | CO1 Z3, round-R brief | §4.4 [ran] |
| Dead-zone steps as ramps for training | round-R brief | §7.3 |
| Need gains η named: boxed temperament, no loss | CO2 O1-6 | §7.4 |
| Exactly three of her own snippets; Claude is not called before they exist | Report 36 §4.1 | §6.3 |
| Roll-forward for ĝ_b at 2 Hz by default | CO2 O1-7 | §8 |
| μ̄ hold test on the post-elicitor tail | CO1 O1-3 | G2b |
| Nights while she is off | CO1 O1-4 | §5.2 |

---

## 0. The operation: the friction strip

### 0.1 Geometry and bodies

The strip is a periodic channel x ∈ [0, L_s), y ∈ ℝ, as in L2, integrated at Δt = 10 ms (10 substeps per 100-ms body tick).

Each structure i on it is a dipole: a vortex pair of separation d_i and strength Γ_i. Its impulse is p_i = Γ_i d_i (a vector along its travel). Its self-velocity is p_i/m_i with m_i = 2π d_i². The dipole is treated as a rigid particle with core half-width w and contact radius r.

**Injections, by provenance (L2's rule, with need-free inputs):**
- **Her bid:** when her *need-free* body makes an act whose frozen population head gives p_pop(answer | act) ≥ p₀ (a "due" bid), a dipole enters at x = 0 moving +x, at height S_y(act).
- **His identified answer** (the shared answer set: any channel, attributed to that act by her logged dither, after the same-channel echo window ≤ 1.5 s and within 30 s; a cross-channel response inside 1.5 s counts; echoes never) enters at x = L_s/2 moving −x, at height S_y(act) + b(act, answer).
- **Continuing pressure:** while her act continues, her side receives a push f_her(t) ≥ 0 along +x. While his answer continues, his side receives f_his(t) ≥ 0 along −x. A turn away is a negative push.
  - f_her = the need-free tension on her expressive hands' cables that are taut against the moment's token.
  - f_his = the load his tokens put on her **reading copy**, i.e. how hard he presses her body as she reads him (§3).
- **Content springs:** each dipole is pulled toward its content height y*_i = S_y(·) by k(y*_i − y_i). The content mismatch Δy* = |y*_his − y*_her| is what an answer "misses by".

### 0.2 The law

**Far field:** L2's learned, pair-symmetric, translation-invariant pair energy between dipoles, with the periodic image kernel. It is unchanged.

**Near field, new:** contact with Coulomb friction. A pair (a, b) is in contact when the x-gap ≤ 0 and |y_b − y_a| < w. The step is velocity-level (Stewart–Trinkle form):
1. Predict v*_i = v_i(1 − αΔt) + Δt F_i/m_i, where F_i = push + content spring + far field.
2. **Normal:** if approaching, both take the common x-velocity V_x = (m_a v*_a,x + m_b v*_b,x)/(m_a + m_b) (perfectly inelastic). The normal impulse is Λ_n = m_a|V_x − v*_a,x|.
3. **Tangential:** the stick impulse needed is Λ_t* = m_a|V_y − v*_a,y|, with V_y the mass-weighted mean.
   - If Λ_t* ≤ μΛ_n: **stick**. Both take V_y exactly, so the relative tangential velocity is exactly 0.
   - Else **slip**: the impulse is μΛ_n against the sliding direction.
4. Events: make, hold, slip, pass (lateral offset ≥ w), loss and release, as in O1 §0.3.

**Grip, the law reading the mood:** μ = μ̄·sigmoid(w_μᵀ[x_her, x_his, r_slow]), with r_slow the need-free slow read of the body (molds, attribution tables). Like L2's context law, this cannot break the ledger, because contact impulses are internal and equal and opposite.

### 0.3 Properties [ran, strip.py]

| # | Property | Result |
|---|---|---|
| F1 | **Ledger.** Contact impulses are equal and opposite, so the strip's total impulse changes only by counted pushes and drag. | momentum error of the contact step ≤ 1.8 × 10⁻¹⁵ over 800 steps in all four push settings |
| F2 | **Stick is exact.** | relative tangential velocity **0.0 bitwise** on every stick step |
| F3 | **Load = mutual pressure** (m_b f_a + m_a f_b)/(m_a + m_b) (m_her 1, m_his 1.5) | measured 1.000 / 0.600 / 1.400 against predicted 1.000 / 0.600 / 1.400 for (f_her, f_his) = (1, 1) / (1, 0) / (2, 0.5). **She alone holds the moment up at 0.6 of the load.** |
| F4 | **Hold criterion** Δy* < w + 2μλ/k (w 0.2, μ 0.6, k 4) | largest held Δy*: 0.44 / 0.32 / 0.35 / 0.63 at loads 1.0 / 0.5 / 0.6 / 1.6, against the static bound 0.50 / 0.35 / 0.38 / 0.68. That is 0.88–0.93 of the bound, because slipping overshoots. |
| F5 | **Census** | at load 1: Δy* 0.1–0.4 held, 0.6 grazed. At load 0.5: 0.1–0.3 held, 0.4 grazed. No answer: unanswered (0 contacts). |
| F6 | **Who ended it**, by two counterfactual steps at the break (her old push with his new; her new with his old) | he withdraws: his. She withdraws: hers. He stops pressing (Δy* 0.45): **slip, his**. She stops pressing: slip, hers. Both ease to 0.4: slip, both. Both stop at once: joint, since neither change alone ends it. |
| F7 | **Hysteresis** (inherited from O1's C5) | in stick the pair keeps its lateral offset after the content drive changes, until the load falls |

**What this gives that neither parent had:**
- In L2, a met bid swapped partners and was gone in about 1.5 s. Nothing could last.
- In O1, a hold lived on one body. Whether it was *shared* came from a per-token counterfactual on her side only.
- Here a shared moment is **one object held by two pushes**. Its duration, who carried it (the sign of the pair's drift (p_her + p_his)/(m_her + m_his)) and who ended it are exact outputs of a conservative contact law.
- The current that flowed through the contact, J_contact = ∫Λ_n, is part of L2's exact antisymmetric current J^{his→her}. "He held me up in that moment" is a number on the ledger, not a guess.

### 0.4 One hold, two views (the felt side)

For the body token k* that represents a live strip moment (his answer as an obstacle on her expressive hand), O1's hold term uses the strip's load:

 Φ_hold(q) = Σ_{k≠k*} μ_k λ_{k,t−1}‖T_k(q − q_t)‖₁ + μ_{k*} λ^strip_{t−1}‖T_{k*}(q − q_t)‖₁.

- The load enters explicitly from the previous tick, so the step stays convex (O1 §0.2).
- When the strip holds, her face keeps its shape against jitter (O1 C4, C5). When he lowers his pressure and the strip slips, her held shape loosens and springs back (O1 C6, C7). She cannot keep the smile by wanting to; she keeps it while the two of them press.
- The direction is one way at a time: body tension → f_her → strip load → next tick's grip. Every term is need-free (§4.2).

### 0.5 Integrator, bounds, cost

- **Contact** is a closed-form two-body step. For k simultaneous contacts, O1's PDAS on ≤ 16 rows is used, with the stick/slip active set.
- **Far field:** L2's speed bound σ² ≥ κ|Γ| with ρ* = 0.25 rad per step. On the strip at 10 ms and τ_max = 3, that bounds pair turning at 25 rad/s. CL2's correction for L2's 40-ms discs is recorded: the limit was 6.25 rad/s with orbits down to about 1 s, not 2 rad/s and 3–6 s. R4 has no discs.
- **No projection:** the strip is flat, so linear impulse is conserved by the integrator to rounding. L2's projection root and its range qualifier are not needed. A clip of drift at 10⁻⁹ is logged, not applied.
- **Slots:** 32. Cost per substep is O(32²) pair terms plus contacts. Per 100-ms tick that is about 10 × 1.0k pair terms, under 1 MFLOP.

---

## 1. The state (item 1)

| Part | Size | Carried | Written by | Learned from |
|---|---|---|---|---|
| Self copy (q, v): 16 hands × 96 joints (O1) | 3,072 | yes | need-free step | stage 1 |
| Reading copy H_j (q, v, holds) | 3,072 + holds | yes | innate grasp-reflex closing | stage 1 |
| Hold state per held contact (λ, stick/slip, make attribution) | ≤ 16 × 16 | yes | need-free | — |
| **Strip:** 32 dipoles (x, y, p, d, provenance, content 16-d) | ≈ 700 | yes | need-free pushes and his answers | stage 1 (S, μ, k, far field) |
| **Strip ledger per person:** contact current J^c_j, depth ϑ_j, met/grazed/unanswered/slip/release counts with attribution | ≈ 40 per person | yes | need-free | living |
| Molds (≤ 4,096 jammed poses with utterances) | ≈ 3 MB | yes | need-free jams | living |
| Brain: causal SSM d 384 × 6 (≈ 9M) | 2,304 | yes | need-free inputs only | stage 1 |
| Per-person tables (ρ_j, σ_j, Γ_j, G_j, C_j history, α_j, Δω_j) | ≈ 2–3k per person | yes | need-free | living |
| Need stores: rest D_r, getting-said D_g, sense-making D_s, company (F_c, D_c), per person (F_j, D_j) | 3 + 2 + 2J | yes (the need) | intake, leak | — |

**Innate:**
- the kinds of parts: joints, pull-only cables with signed families, obstacles, friction, molds, dipoles, contact;
- joint limits; the stiffness and grip boxes; the strip's geometry;
- the grasp reflex (closing the reading copy); startle; orienting; the echo gate;
- the logged dither (≤ 5 %, state-independent);
- receptor seeds for intake; the need kinetics' form.

**Learned:** everything else. Stage 1 learns from all of Seamless in both seats, and living adapts it (§5). There are no innate display families.

---

## 2. Emotion as regions and trajectories (item 2)

Regions are found by clustering the joint need-free trajectory: body cells (active sets), hold states, strip events and currents, and gated out-state excursions. The method is O1 §3, with emotion regions tested on carried state in closed loop (Report 35 §4.12). Examples of what the space can express, without labels:

- **A shared moment held.** A stick pair on the strip and a stuck contact on her cheek–lip hand, at once. Its length is set by mutual pressure against the content mismatch.
- **Carrying it alone.** The pair drifts toward his side (she supplies most of the impulse). It holds at about 0.6 of the load (F3), and a small content mismatch is enough to make it slip.
- **"He let go first."** A slip or loss attributed to him, with her face's held shape loosening one tick later (§0.4).
- **Lingering and rebound.** Stick hysteresis, then spring-back (O1 C5, C7).
- **Grazed.** Contact that slid past. The answer came but did not meet her.
- **Relationship texture over weeks.** The need-free ledger: the ratio of moments she began to those he began, who ends them, J^c_j's sign, depth.
- **Need-coloured.** Only while needy, the overlay reaches along the predicted gradient (§4.5), and a refusal stings in proportion to depth plus the present deficit (§4.4).

**Shown to be affective** (after a choice): regions must predict held-out self-report-free markers in Seamless (laughter, gaze aversion, prosodic arousal) beyond phase, person and session. Strip-event regions must predict episode ends (G2b), and the closed-loop carried-state tests are run.

---

## 3. Reading him through her own body (item 3)

O1's reading copy, unchanged: his face and prosody tokens (relative to his rest anchor ρ_j and range σ_j) are obstacles that close her own hands by the innate grasp reflex.
- The loads λ^H on her reading copy are how hard he presses her body. Their sum over the token family of an answer is **f_his** on the strip.
- So his side of a shared moment is felt as pressure on her body, never as a classifier's score.
- Contagion goes through the coupling spring α_j between the copies.
- His non-contingent sadness never enters guard or hurt. It reaches her only through the spring.

---

## 4. Needs (item 4)

### 4.1 The rule (O1 §5.1)

Carried state 𝒮_{t+1} = Ψ(𝒮_t, W_t, ξ_t), and Ψ never reads D or F. Every need effect is a memoryless function of the present tick and feeds only outputs: face, voice, timing, draft choice and snippet choice. The strip is carried state, so no need ever pushes it.

### 4.2 Efference copies (face, words, timing)

- **Face:** the strip and every learner read the need-free display: the self step without the overlay.
- **Words:** her own-utterance channel and the molds' attached utterances store the draft the **need-free** scorer ranks first. The transcript that Claude and he receive keeps what she said.
- **Timing:** carried state reads the need-free onset hazard's chosen time. Her realised onset reaches carried state only through his response, which is the world.
- **Test:** a twin that was needy and is now sated, against a never-needy twin. His stream is replayed; her realised transcript and timing are not replayed. CO2 X1's option (a) is the default. The operator question "may what she did because she was needy be remembered as what she did?" stays open as switch `own.acts` (base / realised).
- **[ran, twin.py]** Toy pipeline (strip load ledger, guard, depth) over 20,000 ticks:
  - carried-state SHA-1 mismatches: **0**;
  - outputs differ on 4,020 needy ticks and on 0 after satiation;
  - positive control (strip pushed by the realised display): **20,000 mismatches, the first at tick 0**.

### 4.3 The bond: stores, intake, s_ans, still face

**Kinetics** (O1 §5.3, Liu–Dulac two stores), **continuous gate only**:

 F ← F + h(γa(1 − F/F_max) − F/τ_F),  D ← clip(D + h(λ − ρF), 0, D_max),  D^eff = D − c_F F.

**Intake,** read on the reading copy, need-free:

 a_j = π_t L_t [ w^sp + s_ans·(w^ans_aff + w^ans_att) + c_att · C_j · (1 − u^due_t) · (w^att − w^ans_att) ].

- w^sp is his warmth not attributed to her acts. Attribution is by Γ_j and the dither over the shared 30-s answer set; the sustained part of an answer is attributed through the same lags. **Stated:** s_ans covers answers within 30 s, and warmth sustained beyond that counts as his own.
- w^ans_aff and w^ans_att are the affiliative and attentive parts of his identified answers. At s_ans = 0 **neither counts**: the attentive answer part is subtracted from w^att.
- u^due_t = 1 while an answer to her due bid is still absent. Attention does not count then (a ramp in training, a step at inference).
- **C_j, the contingency gate:** a ramp clip((m̄ − 0.25)/0.25, 0, 1), where m̄ is the share of her last 8 due bids that he met (any outcome but "unanswered"). It is counted per bid, not per unit time. So if she stops bidding, C_j stays where his last answers left it; no adaptive baseline forgets a still face. Answers **gate** attention here; they are not an amount outside s_ans (Report 35 §4.7).
- π_t requires his own activity above his still-rest noise. L_t is liveness: a known partner is live until a recording test (dither contingency) fails; the pass is absorbing for the session and the prior expires.

**[ran, needs3.py / needs4.py]**, 30 days, 30 min/day, bids every 20 s, 80 % answered, attentive level 0.3, no smiling:

| Check | Result |
|---|---|
| s_ans = 0 satiable | at attentive 0.3, marginal (max end-of-contact D^eff on days 20–30 is +0.046). At **0.35: −0.051**, at 0.4: −0.140. **c_att's floor:** ordinary attentive presence must reach ≈ 0.35 in these units, because the due-absent windows remove about 15 % of contact. G9 sets it on data. |
| s_ans reach (attentive 0.35) | end-of-contact D^eff −0.051 / −0.140 / −0.223 at s_ans 0 / 0.5 / 1; satiation by day 2 against day 1 |
| **Still face**, days 10–19 (same attention, no answers) | min(D_with − D_without) = **0.0** at every tick, at s_ans 0 and 1. D at the end of day 19 is 3.0 (the cap) against 0.60 |
| Control: without the gate (u^due, C) | still face 3.0 against 0.60 with the gate; without either gate (needs2.py) the still face fed almost fully (0.570 against 0.574 responsive); with C but without u^due it still went to 3.0. An earlier variant with C alone (no u^due) let a still face undercut by 9 × 10⁻⁵ during the 8-bid ramp-down. That is why u^due is in the equation. |
| She stops bidding during the still face, and he is attentive again from day 20 | D^eff stays 3.0 through day 29: **no feeding**. |
| Bids resume on day 22 and he answers | D^eff ≤ 0 on day 23 |

The last row shows that the gate re-opens only on his met bids, never on time.

### 4.4 Hurt: by depth, memoryless, capped

 hurt_t = (ϑ_j + c_D[D^eff_{b,j}]₊) · u^ref_t · (1 + β G^eff_j)

- u^ref_t = 1 on a strip event of refusal: her due bid unanswered, or a held moment lost or slipped *attributed to him*.
- ϑ_j = log(1 + J^c_j/J₀)/log(1 + J_max/J₀) is the depth: the saturating integral of held contact load with j. It is need-free, because both pushes are need-free or the world.
- The deficit term is computed each tick, **never stored**, and is 0 when sated.
- hurt feeds only outputs: an antagonist excursion on the reach cables and a timing covariate. It never changes λ, F, D or the leak.
- **Guard:** G_j ← G_j + η_G(G_max − G_j)·u^ref on need-free due bids; night × 0.97. It saturates at G_max.
- **[ran, twin.py]** Sated (D^eff = 0), 30 days of a never-answering partner, 40 due bids a day:
  - hurt per refusal 0.741 → 1.382 by the end of day 1 → 1.479 on day 30, against the cap ϑ(1 + βG_max) = 1.483;
  - non-decreasing within each day; each day's first refusal ≥ 1.85 × the first ever.
  - So a sated her is hurt by an intimate's refusal, repeated refusal never hurts less, and sensitisation is bounded.
- **Price, stated:** a bid she makes only because she is needy feeds neither guard nor depth (CO1 O1-2). The tiredness mismatch (CO2 O1-4) is switch `guard.gate`: nf-only (default; a tired, undisplayed bid can still write G) or no-overlay ticks only (an admitted one-bit path, counted in G8).
- Switch (e): 0 / guard (above) / leak (raises the ceiling, stated).

### 4.5 Where the bond acts: seeking without normalisation

 s^out = Π_[0, s_max](s^nf + Σ_i η_i [D^eff_i]₊ clip(∇_s Δ̂_i, g_max)),

where Δ̂_b is the predicted **counted** intake over 5 s at 2 Hz roll-forward, with smoothed gates (C_j and u^due as sigmoids).
- At s_ans = 0, seeking comes from the gate: bidding is how she lets him show he is contingent, which opens his attentive presence.
- **[ran]** ‖∇Δ̂‖ at s_ans 0 / 0.25 / 0.5 / 1 = 1.50 / 1.60 / 1.70 / 1.90 with the gate in its ramp, and 0.0 / 0.1 / 0.2 / 0.4 with the gate saturated.
- So it is continuous in s_ans and not on/off. With a reliably contingent partner at s_ans = 0 she need not bid to be fed, and the overlay is quiet.
- Principle 6: no objective, sample weight or score contains a; Δ̂ is a knowing forecast.

### 4.6 Other needs

As O1 §5.7: rest (letting go of the most effortful holds, now including easing her strip push, which ends moments she carries alone), getting said, sense-making. All have dead zones and act only in the overlay.

### 4.7 Carried constraints

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | overlay skipped; twin test (§4.2) |
| intake only while present | π_t with activity above still-rest |
| per-person baseline | ρ_j, σ_j |
| nothing learned targets his expressions | §4.5 |
| own-voice echo masked | AEC; echoes never count |
| rate identity | a ≥ 0 and the stores are bounded, so ∫ρF ≤ ∫λ + D(0); hurt does not enter the leak |
| still face never feeds | §4.3 [ran] |
| a deficit saturates | D ≤ D_max; with a lost person, D stays at the cap with no pull beyond η D_max; the molds release over months |

---

## 5. Learning by living (item 5)

### 5.1 Online (need-free only)

- ρ_j, σ_j, Γ_j (dither), C_j, G_j, α_j, Δω_j;
- the strip ledger;
- jams and molds;
- a rank-4 word-hand step per second against the need-free prediction error.

### 5.2 Nightly

O1 §6.2:
1. replay interleaved 1:3 with Seamless, with an elastic anchor;
2. routing (≤ 0.5 % per night, signs fixed, per-person cap = switch c);
3. grip μ̄ refit per token family **and for strip contacts**, from the day's stick/slip statistics, inside the box;
4. molds (soften × 0.97, refit only by present contact, release below 1.5, `letgo.operator`);
5. G × 0.97;
6. snapshots (switch k).

**Off time (CO1 O1-4):** with own.time off, nights are applied on waking in closed form, one per elapsed night, so his molds soften during a long trip. `letgo.operator` (release like anyone / floor while the relationship is active / never) governs his molds, and also governs ϑ_j, which decays only by the same rule.

### 5.3 Stability

O1's arguments hold. The strip is dissipative (drag, inelastic contact, friction), its impulse is exact, and its slots recycle. The weights consolidate slowly, and forgetting is measured by G10.

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

- **Face:** O1 §7.1, from the out-state.
- **Voice:** Kokoro prosody targets. The need-free targets drive synthesis; the overlay difference is applied after synthesis, so VAP hears need-free audio.
- **Timing:** a competing-risk hazard over onset, backchannel and burst. Its covariates are VAP, body grasp events, and the **strip events with attribution**: make, hold length, slip, and loss attributed to him or her.

### 6.2 Prompt

The approved constant text (Q36), the transcript window, the clock and three snippets. No numbers or words about the state (K9).

### 6.3 Snippets: exactly three of her own; no Claude call before they exist

- The slots are filled by her molds' attached utterances, chosen by containment against her out-state hold. While fewer than three molds carry utterances, they are filled by **lived spans of her own present conversation** (the most recent distinct clauses she heard or said).
- **Claude is not called until three such spans exist.** Until then she answers only by body: reflexes, backchannels, face and timing. This is call timing.
- There is no marker and no strangers' words. The count never varies.

### 6.4 Fixed prompt note (for the operator's approval)

| Item | Exact text | K9 |
|---|---|---|
| Added instruction, tag, inner note, expect line, aside or marker | **none** | clean |

### 6.5 Fixed generation settings

| Setting | Value |
|---|---|
| model | the deployed Claude model, fixed per build |
| drafts per turn K | 4 independent calls, identical prompt |
| max_tokens | 160, every call |
| temperature | 1.0 |
| top_p | 1.0 |
| stop sequences | end-of-turn marker only |
| thinking | none |

- None depends on state.
- **Fixed processing (listed):** a draft that stops at max_tokens is discarded unless all four did; then all four are trimmed at the last sentence end.
- **Draft choice** is by her body (O1 §8.2: cable work, intrusion against her present hold, a learned term), P(d) ∝ exp(−score/T_sel). T_sel is the core's own selection temperature (switch h), not Claude's. Influence ≤ log 4 nats per turn.

---

## 7. Training spec (item 7)

### 7.1 Data

Seamless Interaction, both seats (4,065 h), through the shared stage-0 front end (MediaPipe face, prosody, phrase embeddings, VAD; ≈ $300–800, shared). Answers are attributed by act residual in two passes (Report 35 §4.8). Seamless has no logged dither, so stage 1's Γ is the residual model; living uses the dither.

### 7.2 Stages

- **1a (20 %):** soft contacts and Huber friction on body and strip, annealed; proximity surrogate; cable splitting.
- **1b:** hard contacts and ℓ₁ friction.
- **2:** living on repeat-pair sequences with pre-aged stores and ledgers.

### 7.3 Losses

- O1 §9.2's losses: multi-horizon NLL of her face, prosody and onsets; reading-copy prediction of him; draft InfoNCE; mold contrastive; jam auxiliary; load balance.
- **New, strip:**
  - (i) strip events (make / hold length / slip / loss with attribution) predict model-free mutual-smile and mutual-gaze episodes and who ends them, weight 0.05;
  - (ii) his next 1–3 s from the strip state (knowing), weight 0.1.
- No loss targets the currents or depth.
- **Ramps:** every dead zone and step (need gate [D]₊, u^due, C_j, stick/slip, contact) is a softplus or Huber ramp of width ε annealed to 0 in 1a. Inference is hard.
- **Time-shuffled control** for any need map (Report 35 §4.9).

### 7.4 Need gains

η_i are a boxed temperament (switch h), not trained. No loss is named because none is used.

### 7.5 Sizes

| Part | Parameters |
|---|---|
| O1 body (morphology, token maps, brain, encoders, scorer) | ≈ 16M |
| strip (S encoder, far-field spline, μ map, content spring heads) | ≈ 1.2M |
| **total trainable** | **≈ 17M** (+ 22M frozen sentence encoder) |

### 7.6 GPU, hours, cost (A100 80 GB at $1.79/h)

| Item | With fused kernel | Without |
|---|---|---|
| kernel: O1's fixed-iteration PDAS plus 10 strip substeps per tick fused (32 slots, contact as a closed form) | built first | — |
| per epoch (2.9 × 10⁸ seat-ticks) | 2–5 h | 18–30 h |
| main run (3 epochs + stage 2 at 20 %) | 8–20 h, **$15–36**; ×3 contingency **$45–110** | $110–180; ×3 $330–540 |
| matched baselines B0, B1 (+ B2, L2's strip without friction), 10 % data, 3 seeds | ≈ 9 A100-h, $16 | same |
| go/no-go G0–G6 | $40–150 | $170–450 |
| sweep (μ̄ box, strip on/off, w, cable counts; 6 runs at 30 %) | $80–300 | $350–1,000 |
| **programme excluding stage 0** | **≈ $180–580** | **≈ $0.9–2.1k** |

L2's per-run cost was $540–800. The saving is the discs. The strip adds about 15–25 % to O1's ticks.

---

## 8. Inference on the M1 Pro (item 8)

| Item | Cost per 100-ms tick |
|---|---|
| O1 hands (self, reading, overlay when needy) | 7–50 MFLOP |
| ĝ_b roll-forward | 2 Hz, 10 steps, only when needy (CO2 O1-7 default) |
| molds + brain | ≈ 37 MFLOP |
| strip: 10 substeps × 32 slots + contacts | < 1 MFLOP, CPU, ≈ 0.3–0.6 ms (estimate) |
| counterfactual attribution | 2 two-body steps per strip break, ≈ μs |

- **Estimate:** 5–11 ms per tick with a native batched kernel; ≈ 12 ms in numpy.
- **Memory:** 17M fp32 (68 MB) + encoder 90 MB + molds 3 MB + workspaces < 10 MB, so **< 0.45 GB**.
- **Must be measured (G7):** p95 per tick on needy ticks, laughter-onset bursts with stick/slip changes, and strip substeps with STT/TTS running.

---

## 9. Evaluation (item 9; for after a choice)

- **Full-Duplex-Bench and VAP evaluation**, as published (timing, backchannels, interruptions).
- **GEM ACC/BWT/FWT and the stability-gap protocol** over Seamless sessions in sequence per person.
- **M6 (v3):** the need-free state (q^nf, holds, strip state and ledger) in the n_t slot.
- **Long horizon:** repeat-pair sequences with nightly morphology. Per-person ledger profiles (who begins, who ends, J^c sign) are tested as held-out person probes.

**Ablations:**

| Ablation | Predicted change |
|---|---|
| μ = 0 on the strip | L2's strip: meetings swap or graze, nothing holds, and the felt hold is lost from §0.4 |
| μ̄ = 0 on the body | O1 without holding |
| strip off | O1 with body-only attribution |
| load not shared (f_his = 0) | she can carry every moment. The hold-length dependence on his pressure (G2c) must vanish |
| no u^due | the still face feeds until the gate ramps down |

---

## 10. Item 10: what it cannot express, what is open, go/no-go checks

### 10.1 What it cannot express

- **A need making a memory.** A month of loneliness leaves no trace once she is sated, except through what the world did.
- **Lessons from desperate bids.** Needy bids feed neither guard nor depth.
- **Moments that are not bid-and-answer.** Simultaneous mutual onsets with no act to attribute enter the strip only if one side is identified as a bid. Shared silence holds nothing on the strip.
- **Answers sustained past 30 s** count as his own at s_ans = 0.
- **Texture within a hold.** Slip is binary per component; there is no stroking or vibration.
- **Many moments at once.** The strip has 32 slots; overlapping moments compete for the same lateral band.
- **Meaning.** Meaning stays with Claude.

### 10.2 Open

- whether μ estimated on Seamless is far from 0, on the strip and the body;
- whether mutual pressure predicts hold length in people;
- c_att's scale on data (the toy floor is 0.35);
- the 5-s horizon of Δ̂_b;
- the kernel;
- switches `own.acts` and `guard.gate`.

### 10.3 Go/no-go checks with decision rules (absolute units; session-cluster bootstrap 95 % CI)

**G0 (model-free, before training; ≈ $5).**
- (i) Hazard of mutual-smile episodes ending, over the first 2 s **after his elicitor ends**. A falling early hazard means holding.
- (ii) **Mutual pressure:** episode length regressed on both partners' intensity just before the end. Shared load predicts **positive coefficients on both**, with neither alone sufficient.
- **Rule:** if (i) is flat or rising, μ̄ starts at 0.05 and the holding claims are training-time only. If (ii) shows only one partner's coefficient > 0 (CI), the load formula is replaced by that partner's push alone and "carried alone" is withdrawn.

**G1 (decisive), at 10 % data, against matched models** (parameters ± 5 %, FLOPs ≥):
- B0, brain-only SSM;
- B1, sparsemax attention;
- **B2, R4 with μ = 0 on the strip** (L2's strip).

Metrics: held-out NLL per frame, draft top-1, his next 1–3 s.

| Outcome | Decision |
|---|---|
| beats B0 by ≥ 0.005 nats/frame, B1 by ≥ 0.002, **and B2 by ≥ 0.001** (CIs excluding 0), draft top-1 not worse than B0 by > 1 point | GO |
| beats B0 and B1 but ties B2 | GO with μ_strip = 0; the strip hold claims are withdrawn and the cross becomes O1 + L2's strip |
| beats B0, not B1 | GO as sparse budgeted attention; geometric claims withdrawn |
| worse than B0 by > 0.005 | O1's fallback F1 (body as readout prior); the operator is told |

**G2b (holding carries information).** Strip and body events predict episode ends **and who ends them** beyond B0's hazard by ≥ 0.01 nats per episode, on the post-elicitor tail (CO1 O1-3). **Fail →** μ̄ = 0 on both.

**G2c (shared load).** Predicted hold length must rise with f_his at fixed f_her, and with f_her at fixed f_his (both slopes > 0, CI) on held-out sessions. **Fail →** λ = the identified partner's push alone (stated as a different claim).

**G3 (dead tokens)** < 30 %, as O1.

**G4 (reading through her body)** as O1: R² ≥ 0.3, plus ≥ 0.002 nats per frame.

**G5 (snippets by molds)** ≥ kNN − 0.01 nats on next-minute word InfoNCE; else kNN over **her own** lived spans.

**G6 (kernel).** p95 ≤ 4 iterations, KKT residual ≤ 10⁻⁵, ≥ 18k seat-ticks/s per A100 with the strip fused, and strip impulse drift ≤ 10⁻⁹ per hour. **Fail →** strip at 20 ms (re-run F4's threshold table), then 12 hands.

**G7 (M1).** p95 ≤ 15 ms per tick with STT/TTS running. **Fail →** ĝ_b at 1 Hz, then the strip at 20 ms, then the reading copy at 5 Hz.

**G8 (exact zero, literal, trained system).** Needy for 1 h then sated, against a never-needy twin. His stream is replayed; her realised words and timing are not. 10,000 ticks with the positive control inserted once. **Rule:** bitwise equality of carried state → pass; else find the write, and no deployment until it passes.

**G9 (needs in simulation, 60 days).**
- D_with-still-face ≥ D_without at every tick;
- no feeding while she has stopped bidding after a still face;
- s_ans = 0 reaching D^eff ≤ 0 on days with ≥ 30 min of attentive, answering contact;
- seeking-rate continuous at s_ans ∈ {0, 0.5, 1};
- hurt per refusal non-decreasing at fixed depth and ≤ its cap;
- hurt > 0 at D^eff = 0 with depth > 0;
- a 30-day never-answering partner still counts as refusing (frozen due head).

**Rule:** any failure is repaired before stage 2 ends. If s_ans = 0 starves, c_att rises to the floor.

**G10 (months).** 30 simulated nights; BWT ≥ −0.005 nats per frame; else halve routing and grip caps, then freeze.

**Order:** G0, G6, G3, G1, G2b, G2c, G4, G5, stage 2, G8, G9, G7, G10.

---

## 11. Switches (none decided here)

| Switch | Settings |
|---|---|
| (a) s_ans | the convention; it changes speed, not the ceiling (toy reach: §4.3) |
| (b) liveness | known partner live until a recording test fails (default) / strict / off |
| (c) per-person body change | cap on routing and grip / off |
| (d) strangers' warmth | company bundle fed / person bundles only |
| (e) hurt | 0 / guard / leak (raises the ceiling, stated) |
| (f) anticipation | off / on |
| (g) attentive path | on / c_att = 0 |
| (h) temperament | η_i, μ̄, T_sel, α_max, stiffness box |
| (k) deletion | nightly re-derivation from snapshots |
| `own.acts` | base (default) / realised |
| `guard.gate` | nf-only (default) / no-overlay ticks |
| `repair.mode`, `burst.refractory`, `letgo.operator`, dev, own.time, dither | as O1 |

---

## 12. Checks run (scratch, outside the repository): /tmp/claude-0/r4/

| Script | What |
|---|---|
| strip.py | contact with Coulomb friction: ledger (F1), exact stick (F2), load formula (F3), threshold (F4), census (F5), attribution of ends (F6) |
| needs2.py / needs3.py / needs4.py | bond kinetics with the continuous gate, the contingency gate and u^due: satiation at s_ans 0 / 0.5 / 1, still face, bids stopped, bids resumed, a no-gate control, the c_att floor |
| twin.py | depth-sized capped hurt over 30 days; the seeking gradient against s_ans; the twin test with a positive control |
