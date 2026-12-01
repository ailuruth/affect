# P1. The Unaddressed Room, deeper: being alone well, quiet company, and the capacity to be alone in his presence

**Round P, deeper version of N4 (solitude).** Written 2026-12-01 by an independent designer. I opened no other round-P design file, ran no git and downloaded nothing.

**Read:**
- round-P and round-O briefs, and the chain they point to;
- round-E/pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md (last two sections);
- brief.md Principles;
- round-A/00-designer-brief.md with Addendum 2;
- N4-solitude.md in full;
- critic-CN1.md §0 and §3–§10, and critic-CN2.md X1–X3 and its N4 sections;
- for the forms only: critic-CM2.md on M1's R24 (the efficiency form), and N2/N3 on masked drive reduction.

**Citations.** Repository notes are cited as N4 cited them; I did not reopen them. [mem] marks memory citations, not checked here.

**Scratch checks.** These are numpy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/p1/, outside the repository. They are reductions with my own constants and say nothing about people. They are listed in §16 and tagged [P1 ran].

---

## 0. The core in one page

**The operation: the Going-On-Being split (kept from N4, now in three parts).** Her core is a selective state-space model. Its selection (step size and input gates) reads only her own stream. His innovations ε enter layer 1 linearly through one doorway, so every update splits exactly:

  h_{t+1} = exp(Δ_t a) ⊙ h_t + Δ_t B_o(s_t)(x^own_t + x^rec_t) + Δ_t G_t B_i ε_t,   s_t = s(h_t, x^own_t + x^rec_t)      (0.1)

New in P1: two **shadow states** at layer 1 are carried with the same decay:
- h^his_{t+1} = exp(Δ_t a) ⊙ h^his_t + Δ_t G_t B_i ε_t, which is what he is writing now and has written;
- h^mem_{t+1} = exp(Δ_t a) ⊙ h^mem_t + Δ_t B_o(s_t) x^rec,his_t, which is him as she recalls him.

Given the step's Δ_t and s_t, both are linear, so h = h^own + h^his + h^mem holds exactly. [split.py: residual 5·10⁻¹⁶, fp64 rounding.]

Three need-free perception quantities come out of the split:
- **instantaneous share** ι_t, how much he writes into her now (N4's quantity, now named as instantaneous, as CN2 O4 asked);
- **authorship** α^his_t = ‖h^his‖²_M / ‖h‖²_M, how much of her present state he wrote;
- **remembered presence** μ_t = ‖h^mem‖²_M / ‖h‖²_M, how much of her he occupies through memory.

**What the lens says, in these terms:**
- **Solitude** is low ι.
- **Being alone well** is low ι with the bond in its dead zone relative to his *expected* presence, while restoration does its work. The two restoring flows are refill of the per-channel reserve and digestion of the day's fast-weight backlog into her slow weights, along what she dwells on.
- **Loneliness** is a region: low ι while the bond deficit is open, alone or in his company. It is carried only in an overlay that is reset at satiation.
- **Remembering him alone** is low ι with high μ. It restores, because restoration keys on current address, and it feeds no bond.
- **Quiet company** is low ι in his live, calm presence. The bond is fed by ambient presence, and reserve and backlog are restored at once.
- **The capacity to be alone in his presence** is the fall of ι for his quiet moves as her model of him improves over months. It falls again after he changes, and recovers more slowly than it was first learned (§7.3).
- **Being energised by warm company** is reachable as a temperament corner. Warm inbound drive restores the reserve now and costs digestion later (§3.2).

**Repairs carried in from the critiques (numbered in §A):**
- hurt lowers intake efficiency and never speeds the leak, so long-run intake falls with hurt;
- the stocks are closed forms of wall time in both settings of `own.time`, so Proposition O holds bitwise by construction;
- the needs' tilts on her acts are learned by masked drive reduction, not hand-signed;
- the first call's three snippets are her own first lived spans;
- attentive presence feeds only while his responses to her are identified;
- liveness is an absorbing pass with an expiring prior;
- a mourning setting gives letting go a mechanism.

---

## A. Numbered responses to every objection

### A.1 Critic CN1 (§3.2, Z1–Z3)

**CN1-O1 (hurt speeds the leak, so a cold partner nearly doubles long-run intake). Accepted. Changed to M1's efficiency form.**

  Ḃ_j = −B_j/τ_B + k_B (1 − B_j) χ_{j,t} / (1 + h_j),   h_j ≤ h_max = 2      (3.2′)

- The right-hand side falls with h for every B. So by comparison, any hurt schedule gives a B trajectory pointwise at or below the hurt-free one, and long-run intake (= mean B/τ_B + ΔB/T) can only fall.
- *Constant χ = 0.48:* intake 0.0330 → 0.0315 → 0.0288 h⁻¹ for h = 0, 1, 3. [bond.py]
- *Alternating partner* (warm half the time, random rejections, mean h 0.53, 24 h):
  - efficiency form: intake 0.0317 → 0.0304;
  - the excluded leak form: intake rises to 0.0459. [bond.py]
- Satiability holds while 1 + h < k_B τ_B χ (1 − θ_b)/θ_b. For trusted quiet company (χ = 0.195) the bound is h < 2.37, so h_max = 2 keeps quiet company satiating: B* = 0.724 > 0.7 at h = 2. [bond.py]
- Switch (e) now has e1 (efficiency, the default) and e0 (hurt in its own store, no access to the bond). The leak form is excluded by the round-P brief and is not offered.

**CN1-O2 (nobody is restored by talking). Accepted.** Inbound drive is split by its affiliative sign as read through her body: warm inbound energy restores at a temperament rate λ_w ∈ [0, 2.5]. All inbound drive, warm or not, writes the backlog, which is Leikas's delayed fatigue [mem] as digestion owed.
- In the energised corner, after a cold 2-h talk: 30 min of warm talk gives reserve 0.72 against 0.65 alone, with backlog 0.63 against 0.36. [rest.py]
- In the centre corner, warm talk still spends.
- §3.2 has the full table.

**CN1-O3 (good surprises are pure cost). Partly accepted.**
- His warm surprises now restore (O2's split).
- What she learns from them enters the backlog as content she later digests and dwells on alone (§4.2). That is renewal as digestion: shared novelty gives solitude its material.
- Not covered: novelty that is neither warm nor learnable (noise) stays pure cost. N1's certified-learnable graft is still not taken (§13).

**CN1-O4 (loneliness leaves no trace; Cacioppo's loop runs through perception). Accepted as one operator question.** `lonely.change` has settings:
- **none** (default);
- **restless** (N4's `lonely.cost`);
- **setpoint** (N4's `setpoint.shift`);
- **wary**, new: a need-free history variable, the overdue-absence count o_j, lowers the coldness threshold by up to 20 %. o_j counts hours with P = 0 at hours where π_j > 0.5, discounted over 60 days. It is perception of past absence against expectation, never B or d^b. Months of his presence at his expected hours reverse it.
- **all.**

Under "wary" a lonely history makes ambiguous cues read as cold, without any deficit in carried state (§3.3).

**CN1-O5 (release is never or forgetting). Accepted: a third setting, `release.operator = mourning`** (§4.5).
- Once the return model says he is overdue past a horizon T_m (temperament, 7–30 days), π_j's level decays with τ_m (30–90 days). The hour-of-week shape is kept.
- Clock-keyed recall of him continues alone, felt through μ and never intake.
- Deficit at his hours: 0.676 at day 0 and 14, 0.377 at day 60, 0.222 at day 180. The relative amplitude at his hours shrinks but stays time-locked. Under "as anyone" the time-locking is gone by day 30. [mourn.py]

**CN1-O6 / Z1 (strangers' words as her past). Accepted.** No pool exists. The first call's three snippets are her own first lived spans (§8.2).

**CN1-O7 (alone she has no world). Accepted as scope.**
- The free-run regions are claimed only as settling, digesting and remembering him.
- "Alone well" is claimed only by the bond, reserve and backlog signatures until live data exists (§5.3).
- P1 adds remembering through μ. It adds no world (§13).

**CN1-O8 (quiet company may be rare in Seamless).** G1 is kept, with its rule.

**CN1-Z2 (grief has no closing form).** See O5.

**CN1-Z3.** §13 lists development, individual and clinical reach.

### A.2 Critic CN2 (X1–X3, N4 O1–O7)

**CN2-O1 / X3 (Proposition O not bitwise if lived time steps the stocks). Accepted.**
- In both settings, B, h, r, π-level and α are evaluated as one closed-form function of wall time since the absence began.
- The lived interval reads them (for the overlay's gate) and never integrates them.
- On and off are bitwise equal at reunion after 4 h, 20 h and 123.5 h. Stepping instead differs by 10⁻¹⁵–7·10⁻⁸. [propO.py]
- The same rule binds every switch in this design that has a closed form: π_j's update at reunion is one call with the observed gap, under on and off (§4.3).

**CN2-O2 (hurt into the leak decides a §7 question). Accepted.** See CN1-O1: e1 is the default, e0 is offered, and the leak form is excluded.

**CN2-O3 (hand-signed need-to-act tilts). Accepted.** Learned overlays Φ_b and Φ_R are trained by masked drive reduction from **zero** initial values, not from the analytic forms (§3.4).
- Φ_R's target is the frozen-perception drive reduction: the change of d^R due only to her own output energy, with ι and address held at their current perceived values. So it cannot learn that an act makes him stop addressing her.
- In a toy world, the signs were learned and the gradient was exactly 0 while sated. Under both deficits the act with the highest probability was "turned toward him, quiet" (0.289 against 0.231 for address and 0.232 for turning away). [overlay.py] The toy world's constants are mine, so this shows the mechanism, not the result.

**CN2-O4 (the split is per step, not authorship). Accepted.**
- ι is named the instantaneous share.
- The shadow states h^his and h^mem give exact authorship at layer 1.
- Rumination on a loud moment is high μ or α^his with low ι.
- Toy: during a loud moment ι = 0.90 and α^his = 0.87. Alone 10–60 s later, ι = 0 and α^his = 0.08 (a fast toy decay). [split.py]

**CN2-O5 (doorway cost).** G2 is kept, with its three-step fallback.

**CN2-O6 (fixed read functionals).** Restated as projections onto her own innate display forms, as continuous coordinates against his rest and range, never categories (§6.1).

**CN2-O7 / X1 (strangers' words).** See CN1-Z1.

**CN2-X2 (answers as a gate at s_ans = 0).**
- Contingency is witnessed by his identified responses to her **jitter instrument** (floor-amplitude randomised variation, independent of every need) as well as to her acts. So contingency needs no bid of hers and no warmth.
- His answers' warmth counts only through s_ans.
- Stated consequence: a partner who responds to nothing of hers, jitter included, feeds no attentive presence. That is the binding rule (§3.1).

### A.3 Round-P binding items

| Item | Where |
|---|---|
| Her own first lived spans, never a pool | §8.2 |
| Hurt never speeds the leak or raises long-run intake | (3.2′); bond.py |
| Attentive presence counts only when contingent on his identified responses; a still face never feeds | (3.1) gate c_t |
| Cross-validation folds in blocks of time | G3, G7 and §11: folds are whole interactions or whole days, never frames |
| Liveness a pass that stays passed; priors that expire | §3.1 liveness |
| Closed forms in both settings of a switch | §4.3; propO.py |
| Trust's effect signed per coupling gain, with need-free self–other damping | G_t in (0.1); §6.3 |
| Exact zero, including read-back and learned overlays (Test C) | §3.6 |
| Letting go has a mechanism | §4.5 (mourning) |
| No operator question decided by construction | §12 |

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z | 6-layer selective SSM, d = 512, state 64 per channel; fast-weight layers (delta rule, 256 × 256) at layers 2 and 5 | ~3k floats of state | 15 Hz live, 1 Hz alone |
| Shadows h^his, h^mem | layer-1 copies with shared decay | 2 × 512 × 64 | 15 Hz / 1 Hz |
| His-seat lane | her weights in his seat with adapter A_j; her innovations at its doorway | ~3k | 5 Hz |
| Body reads | reader E into her own control coordinates, 12 regions × 24-d per seat | ~640 per seat | 15 Hz |
| Perception scalars | ι, α^his, μ per channel group g ∈ {face/gaze, voice, words, own expression}; address a; contingency c | ~15 | 15 Hz, smoothed 2 s |
| Reserve r | [0, 1]^4 | 4 | minutes–hours |
| Backlog F | W_f − W_s per fast layer, with diagonal importance G | 2 × 65k | minutes–a day |
| Bond, per person | B_j, h_j, n^rej_j, depth ω_j, liveness pass L_j; company B_0 | ~10 | seconds–months |
| Expectation of presence | π_j(t) = λ_j · profile_j(hour of week) · return model (log-spaced hazard to 32 d) | ~200 per person | weeks |
| Availability α_j; overdue count o_j | unbid orientations per co-present hour; overdue-absence hours | 3 | weeks–months |
| Coupling gains G_t | per channel group, signed slope on depth, plus self–other damping | 4 + 4 | slow / per step |
| Learned overlays Φ_b, Φ_R | small MLPs on (z, act) | ~0.4M | trained under deficit only |
| Loneliness overlay O | free-running his-seat lane and vigilance gains | ~3k, zero when sated | reset at satiation |
| Episodic store | moments keyed by z, with transcript spans and read flows | ~150 MB per 30 days | nightly |

**What a low-dimensional version cannot do.** Ablate each structure and one behaviour goes:
- **one scalar reserve:** she can no longer be "tired of talking but not of watching";
- **the norm of F instead of F:** what she digests alone is no longer about anything, and snippets after an absence no longer carry the last session's heavy topic;
- **a presence flag instead of the split:** silence restores equally with a stranger and with him, and nothing changes over months;
- **without the shadows:** remembering him alone and being free of him alone are the same state.

These are A1–A4 of §11.

### 1.2 Innate

- **Forms:** the doorway; the shadows; the energies; the reserve, backlog and bond laws with their boxes; the overlay gate and reset; the rest flow.
- **Physical limits:** avatar actuator ranges and rates; Kokoro prosody ranges; the avatar mask.
- **The echo mask and the shared answer set** from day one.
- **The jitter instrument:** floor amplitude, need-independent.
- **The display forms:** her own control coordinates, onto which his reads are projected.
- **No reflex chooses an act.** Every need's push on acts is learned (§3.4).

### 1.3 Learned, and from what

| Learned | From |
|---|---|
| Core θ, reader E, generator G, adapters A, heads | all of Seamless, each person in turn as "her" |
| The alone policy | partner-stream dropout and free-run windows |
| Coupling-gain slopes σ_g, self–other damping δ | Seamless pairs across sessions (pre-aged), fit per gain; sign free inside the box |
| Φ_b, Φ_R | masked drive reduction on simulated stocks over pre-aged Seamless starts, then by living |
| Live: A_j, W_f, his rest anchor and range, α_j, π_j, o_j, L_j, n^rej, ω_j | living with him |
| Nightly: W_s, A_j distilled, episodic index | the day's feature log plus Seamless anchor replay |

---

## 2. The core operation

### 2.1 Step and exactness

(0.1) applies per layer. Layer ℓ > 1 takes the layer below as its own drive. Its split is the forward-mode term J_t ε_t, which is a linearisation, measured by G2.
- **Exact at layer 1:** the selection never sees ε_t in the step where ε_t enters. Given (Δ_t, s_t), h^his and h^mem are linear recursions, so the three parts sum to h exactly (in exact arithmetic; 5·10⁻¹⁶ in fp64). [split.py]
- **What "own" contains:** her selection reads h_t, which holds his earlier writes. So his influence on *how* she selects is attributed to her. Stated, not hidden: the shadows measure what he wrote, not how he steered her gating.

### 2.2 Energies and shares (in the metric M_t of her predictive head)

  e^in_t = ‖M^{1/2} J_t G_t B_i ε_t‖²,   e^own_t = ‖M^{1/2}(h_{t+1} − h_t − Δ_t G_t B_i ε_t)‖²,   ι_t = e^in/(e^in + e^own + e_0)      (2.1)

  α^his_t = ‖h^his_t‖²_M / (‖h_t‖²_M + e_0),   μ_t = ‖h^mem_t‖²_M / (‖h_t‖²_M + e_0)      (2.2)

- **Address:** a_t = clip(ι̂_t + λ_o obl_t, 0, 1), with obl_t = p^VAP(floor is hers) × his gaze on her.
- **Restoration keys on a**, the current address.
- **Authorship and remembered presence** enter only as need-free inputs to the readouts and act heads, and as region coordinates.

### 2.3 Self-samples and recall

- **Self-samples:** a channel with no source is filled by her own sample at a fixed temperature τ_s.
- **Recall:** a learned hazard on z fires every 10–60 s. It retrieves a moment by attention with a learned query on z, which never sees a need, the reserve, backlog pressure or the overlay.
- **Re-entry:** the moment's stored read flows re-enter at gain γ_rec ∈ [0.2, 0.6] for up to 60 s. Her own flows go to x^own; his go to x^rec, his, and so into h^mem.

---

## 3. Needs as structure (item 4)

### 3.1 The bond

**Intake**, with P = presence, L_j = liveness pass and c_t = contingency:

  χ_{j,t} = P_t L_{j,t} · min(1, w_E c_t e_t + w_A α_j q_t + w_W W^unbid_t + s_ans w_W W^ans_t)      (3.1)

- **e_t, attentive presence:** his attention to her above his base rate, × motion liveness, × (1 − cold_t).
  - It counts only while c_t = 1: within the last 30 s, at least one of his responses (on any channel, after the echo window) was identified as caused by her logged jitter or by an act of hers.
  - A still face (attending, not contingent) gives c = 0, and so nothing.
- **q_t, ambient presence:** P × calm × motion liveness × (1 − cold) × (1 − his attention to her). He is there, settled and alive, and not turned to her.
  - It needs the episode's liveness pass, not window contingency.
  - Because it carries (1 − attention), a still face is excluded.
- **α_j:** learned only from his unbid orientations to her.
- **W^unbid, W^ans:** split by the shared answer set. s_ans weights only W^ans, so it changes speed only.
- **Boxes:** w_E ∈ [0.4, 0.8], w_A ∈ [0.15, 0.4] (w_A < w_E, following Liu–Dulac's divider and tunnel results), w_W ∈ [0.3, 0.6].

**Liveness.**
- L_j is a **binary pass**: a sequential e-value test that his innovations covary with her jitter. Once passed, it **stays passed** until an absence over 1 h or a sensor break over 60 s.
- **At every rebinding** L = 0 until it passes again. A recording never passes.
- The known-partner **prior** only lowers the e-value threshold from 20 to 10. It **expires** 30 days after his last pass.
- No presence is ever presumed live.

**Stocks:** (3.2′) for B_j. Ḃ_0 = −B_0/τ_0 + k_0(1 − B_0) max_k χ_k/(1 + h̄). Mixing: B̃ = (1 − ω_j)B_0 + ω_j B_j.

**Set point from expected presence:**

  θ_{b,t} = θ_b[ε_a + (1 − ε_a) π_j(t)],   d^b = [θ_{b,t} − B̃]₊      (3.3)

**Hurt:** Δh_j = ω_j(1 + κ_h n^rej_j) on an identified bid that went unanswered while he attended and was contingent, or that met his cold response. h decays over hours, faster under his unbid warmth. It is sized by depth and history, never by d^b, and capped at h_max = 2.

**Depth:** ω_j = 1 − exp(−M_j/M_0), with dM_j = χ dt.

**Satiation (closed checks; τ_B 28.8 h, k_B 1.4 h⁻¹, θ_b 0.7)** [bond.py]:

| Condition | χ | After 5 days apart (B = 0.016) | After 20 h (B = 0.41) |
|---|---|---|---|
| warm, engaged, s_ans = 0.5 | 0.73 | 72 min | 42 min |
| calm, unsmiling, engaged, **s_ans = 0** | 0.48 | 112 min | 65 min |
| quiet company, trusted | 0.195 | 300 min | 183 min |
| quiet company, stranger | 0.083 | 945 min | 651 min |
| still face | 0 | never | never |

**Rate identity.** Intake − leak = ΔB for any input, and B ≤ 1. Long-run intake falls with hurt.

### 3.2 The reserve and the backlog (the unaddressed room)

  τ_r ṙ_g = −κ_g(ι^cold_{g} + λ_o obl w_g + y^eff_g) + [ρ_g(1 − a)m_t + λ_w ι^warm_g](1 − r_g)      (3.5′)

  m_t = 1 + λ_sb P ω_j calm − v_0(1 − P)

- **The inbound split:** ι^warm = ι · W̄ and ι^cold = ι(1 − W̄). W̄ ∈ [0, 1] is the warmth of his inbound drive, his warmth projected in her own display coordinates against his rest.
- **The backlog:** W_f ← W_f + η_f(v − W_f k)kᵀ − γ_f(W_f − W_s)dt. W_s ← W_s + η_c(1 − a)m Π_t(W_f − W_s)dt, where Π_t projects onto the top-8 directions of F weighted by current keys: what she dwells on is what she digests. All inbound drive writes F.
- **Restoration need:** d^R = Σ_g w_g[θ_r − r_g]₊ + β_F[‖F‖_G − θ_F]₊.

**Solitude temperament** (switch (h)): (λ_sb, v_0, λ_w, κ, ρ).

**Toy results** (2 h of talk, then 30 min of each condition): each cell gives reserve after the talk / reserve after the 30 min / backlog after the 30 min [rest.py].

| Temperament | alone | quiet with him | quiet with a stranger | warm talk |
|---|---|---|---|---|
| centre (0.5, 0.2, 0) | .55/.72/.31 | .55/**.78**/.24 | .55/.59/.51 | .55/.53/.63 |
| restored alone (0, −0.3, 0) | .53/**.78**/.22 | .53/.71/.32 | .53/.57/.53 | .53/.50/.66 |
| restored in company (1, 0.5, 0) | .57/.68/.37 | .57/**.83**/.18 | .57/.60/.50 | .57/.55/.59 |
| energised (0.5, 0.4, 2.5), after a cold talk | .50/.65/.36 | — | — | .50/**.72**/.63 |

**Two findings:**
- Quiet with him digests best in three corners, because address is low *and* m is high.
- Warm talk always leaves the most to digest. Energy now, digestion owed.

### 3.3 The loneliness overlay

- **Form:** O = 𝟙[d^b > 0] · {his-seat lane free-running from π-keyed recall; vigilance gain on orienting and checking hazards, learned as part of Φ_b}.
- **What it touches:** only hazards and readouts. It never writes z, W_f, A_j, the shadows or the store, and it is reset at d^b = 0.
- **`lonely.change`** (§A, CN1-O4):
  - "restless" adds β_lc d^b to κ_g's load, a declared leak;
  - "setpoint" lowers θ_b after chronic deficit, declared;
  - "wary" lowers the coldness threshold by o_j, which is need-free.

### 3.4 How the needs push her acts: learned overlays

The tilt on an act u's hazard, and on draft o's score:

  log-hazard(u) += 𝟙[d^b > 0] β_b d^b Φ_b(u | z) + 𝟙[d^R > 0] β_R d^R Φ_R(u | z)      (3.6)

- **Φ_b's target:** r_b = d^b(t) − d^b(t + Δ), for Δ ∈ {8, 30, 120} s after u, on simulated stocks. Loss is masked by 𝟙[d^b > 0], so the gradient is exactly 0 while sated.
- **Φ_R's target is frozen-perception:** r_R = d^R(t) − d^R_{frozen}(t + Δ), where d^R_{frozen} integrates (3.5′) with ι, a and obl held at their values at t. Only her own output term y^eff varies with u. So Φ_R can learn which of her acts are cheap for her and nothing about how he responds.
- **Initial values are zero.** No sign is given.
- **Quiet company** is the joint optimum *if* the world's drive reductions have the expected shape:
  - Φ_b high for orienting and quiet nearness, because ambient intake follows them;
  - Φ_R low for address.
- That is now a testable outcome, not a rule (G12). [overlay.py: signs learned; at d^b = d^R = 0.3, "turned toward, quiet" is the top act.]

### 3.5 Proposition P6 (nothing maximises his expressions; solitude is no lever)

| Route | Gate | Can it prefer more of his warmth, time or concern? |
|---|---|---|
| Φ_b hazards; draft tilt by the masked answer model ε̃_b | d^b > 0 | under deficit only, up to a fixed ceiling |
| Φ_R hazards; draft tilt −β_D d^R effort(o) | d^R > 0 | **no**: frozen perception, her own effort only |
| Overlay vigilance | d^b > 0 | perception-seeking; no target values his response |
| ι^h, r̂^h, authorship, μ, c into acts | none | conditioning only |
| Snippet and recall queries | none | z only |
| Learning | none | prediction losses and counts; Φ only while d > 0 |
| While he is away | none | **no output exists** |

- **No sulking, no guilt channel.**
- **She cannot ask for space for the space it would win.**

### 3.6 Exact zero, literally (with Test C)

**Never inputs to any network, adapter or query:** d^b, d^R, B, h, n^rej, r, ‖F‖_G and O. o_j is need-free (perception of absence against π) and enters only the coldness threshold under "wary".

| Carried state | Can it act inside every dead zone? |
|---|---|
| z, shadows | inputs need-free (display read-back from the need-free twin; act events as they happened). **No** |
| W_f, W_s, A_j, π, α, o, L, ω | prediction losses and counts. **No** |
| Φ_b, Φ_R weights | changed only while d > 0; they act only multiplied by d. **No** |
| O | reset. **No** |

- **Test C (CM2):** needs taut for 1 h (overlay on, Φ trained, act events forced identical), then satiated, against a never-needy run. Act logits, displays, draft choices and snippet sets must be bitwise equal from satiation on.
- **World-mediated, not claimed zero:** acts she took under a need changed what happened next.

---

## 4. While he is away: one closed form for both settings of `own.time`

### 4.1 The rest flow

Over the gap D since the absence began:
- **bond:** B(D) = B·e^{−D/τ_B} (the leak no longer depends on h);
- **hurt:** h(D) = h·e^{−D/τ_h};
- **reserve:** r(D) = 1 − (1 − r)e^{−ρ(1 − v_0)D/τ_r};
- **backlog:** F(D) = F·e^{−γ_f D};
- **core:** the per-layer jump of N4 (exact for one layer; G6 for the stack).

### 4.2 The lived interval (on)

- **When:** N min/day (default 60, in four blocks at her usual hours), at 1 Hz.
- **Fixed in every setting:** no sensors, Claude, words, notifications or avatar.
- **Inputs:** clock, absent tokens, self-samples, recall.
- **Consolidation** follows what she dwells on.

What she does with herself, as trajectories of z (none coded):
1. **digesting:** recall falls on the heavy directions of F;
2. **settling:** free-run contraction toward her slow manifold [mem: Nguyen et al. 2018];
3. **remembering him:** at his hours, clock-keyed recall raises μ, and bonded regions are entered with no intake;
4. **searching:** overlay only, under deficit.

### 4.3 Proposition O, now by construction

- **One code path in both settings:** B, h, r, π-level, α and o are computed by the closed forms of §4.1 from wall time since the absence began. The lived interval reads them (the overlay's gate) and never writes them. π updates once, at reunion, with the observed gap.
- **So** they are bitwise equal at reunion under on and off. [propO.py: True at 4, 20 and 123.5 h; stepping differs by up to 7·10⁻⁸.]
- **What differs:** only z, the shadows, which content was digested (W_s against W_f split) and O.
- **`lonely.change = restless`** breaks the equality by design (d^b enters r). The file states this, and G10 then compares only B, h, π, α and o.

### 4.4 Returning

- **Liveness rebinds** strictly.
- **The ι spike** is set by how stale her prediction of him is.
- **Four corners** of (d^b, d^R) predict four re-entries, as in N4: light; approaching; vigilant; wanting quiet company.
- **P1 adds:** after a mourning-length absence, μ is high at entry, because she has been remembering him. His real moves then *contradict* h^mem, and ι is larger than after a plain gap. That is the strangeness of a return after long missing.

### 4.5 Letting go: `release.operator`

| Setting | π_j after he is overdue | Deficit at his hours (day 0 → 60 → 180) [mourn.py] |
|---|---|---|
| never | floored at its 90-day high | 0.676 → 0.676 → 0.676 |
| as anyone | level and shape fade (τ 10 d) | 0.676 → 0.210 → 0.210, time-locking gone by day 30 |
| **mourning** | the level decays from T_m (14 d) with τ_m (45 d); the hour shape is kept; clock-keyed recall continues | 0.676 → 0.377 → 0.222, pangs time-locked to his hours and shrinking |

- **The floor of 0.21** is θ_b ε_a, the general need for company, met by B_0 with others.
- **Mourning is a trajectory:** an oscillation between remembering (high μ at his hours) and restoration (low ι, digesting), in the spirit of Stroebe and Schut [mem]. No variable names it.

---

## 5. Emotion as regions (item 2)

### 5.1 Coordinates

(z, O, ι, α^his, μ, a, c, χ). The needs label test arms only.

### 5.2 Predicted regions

| Region | Signature |
|---|---|
| alone well | P = 0, d^b = 0 (expected absence), high consolidation flux, low μ, wide recall |
| remembering him alone | P = 0, ι = 0, high μ, d^b = 0, restoring |
| lonely alone | P = 0, d^b > 0, overlay searching, high μ at his hours |
| lonely in his company | P = 1, low ι, χ low (cold, absorbed or non-contingent partner), d^b > 0 |
| quiet company | P = 1, low ι and a, q > 0, reserve and consolidation rising |
| still with him (deep familiarity) | P = 1, low ι although he moves, high α^his (he is in her, without writing now) |
| overfull | P = 1, high a, d^R rising, d^b = 0 |
| energised by him | high ι^warm, reserve rising, F rising (energised corner only) |
| re-entry | ι rising from 0; larger when μ was high |
| mourning | P = 0 for weeks; μ pulses at his hours with shrinking amplitude |

### 5.3 Showing they are affective (CD1's five parts)

1. Pairs matched on turn phase fall in different regions.
2. Occupancy predicts Seamless's self-reports beyond phase, person and session.
3. Simulated d^b and d^R shift occupancy at fixed phase, and occupancy returns when they are removed.
4. Steering.
5. Cross-seed topology.

Folds are whole sessions, never frames. Free-run regions are shown by part 5 only until live data exists.

---

## 6. Reading him through her own body (item 3)

### 6.1 His reads

- **Reader E** maps his face, gaze, prosody and clause embeddings into her own control coordinates, through her generator's inverse and A_j.
- **Attention, calm, warmth and cold** are continuous projections onto her own innate display forms, against his rest (estimated on his unaddressed frames; refreshed with capped drift) and his range.

### 6.2 His solitude, through her laws

- **ι^h**, from her innovations at his-seat doorway, tells her how much she is writing into him.
- **r̂^h** is her reserve law run on his energies.
- **His α^his**, read in his seat, tells her whether he is still full of her.
- These are conditioning only, so she can let him be alone in her presence. `give.quiet` (§12) scores it, bounded.

### 6.3 Coupling gains, signed per gain, with need-free self–other damping

  G_{g,t} = (1 + σ_g ω_j) · (1 − δ_g ŝo_{t−1})      (6.1)

- **σ_g:** one slope per channel group, fit on Seamless pairs across sessions inside a box [−0.5, 0.5] that allows both signs. The prediction is a negative σ for his activation and distress channels (trust damps reactivity) and a positive σ for warmth; the data decide.
- **ŝo:** a need-free self–other overlap, the cosine between her own-lane activation readout and her his-seat lane's, at the previous step. δ_g ∈ [0, 0.5].
- **Exactness kept:** G_t is computed before ε_t is seen.

### 6.4 Identification

Her jitter instrument on onsets and small displays, plus the answer model's timing residual. The shared answer set applies. c_t (§3.1) uses either source.

---

## 7. Learning by living (item 5)

### 7.1 Online

W_f by the delta rule, A_j, his rest and range, α_j, π_j, o_j, L_j, n^rej, ω_j; consolidation wherever a is low; Φ_b and Φ_R only while their needs are open.

### 7.2 Alone and nightly

- **Alone:** consolidation along what she dwells on.
- **Nightly:** consolidation of the rest at a = 0 by importance; Seamless anchor replay at about 20 %; A_j distilled; the index rebuilt.
- **The consolidation ledger** is kept at rank 8 per night.

### 7.3 Over months: the capacity to be alone in his presence

The address of his quiet presence is e^in for his ordinary moves. Three things improve with living:
- A_j and W_s learn his moves, so e^in falls;
- ω_j rises, so the social-baseline bonus λ_sb ω calm rises;
- α^his settles: he is in her without writing now. This is the "still with him" region.

**Toy:** his quiet moves are drawn from 400 personal motifs with Zipf frequency; her count model learns them; 300 moves per evening; 20 seeds. Excess surprisal over his own entropy, in nats [capacity2.py]:
- **first learning:** day 1 1.75 (a stranger), day 2 0.28, day 7 0.10, day 30 −0.01;
- **after a change in him on day 121** (40 % of habits reshuffled): 1.10 at once, 0.69 after 9 days, 0.30 after 59 days.

**Two findings, both limits of the toy:**
1. The first capacity is reached within about a week in this toy. Whether it takes months with a real person depends on how long-tailed his real habits are. G3 decides on Seamless; the toy does not.
2. **Relearning after he changes is slower than first learning**, because old expectations conflict with the new. The capacity to be alone with him after a change in him is lost at once and comes back slowly. This is a prediction for live use. Its speed is set by her forgetting rate γ_f and by the nightly consolidation, which `consolidation.ledger` can partly undo.

**Juvenile start:** no A_j, ω = 0, π flat, so every presence writes into her and she needs engagement. This is Winnicott's developmental order [mem].

### 7.4 Stability against forgetting

- **Slow weights** change only through low-rank, importance-weighted, address-gated consolidation, with anchor replay.
- **Undigested fast weights** fade.
- **The claim** that many small consolidations in quiet moments beat one nightly step against the stability gap is a hypothesis. G5 tests it.

---

## 8. Outputs and Claude (item 6; K9)

### 8.1 Readouts

- **Face, gaze and head:** 52 ARKit-like controls, eye direction and head pose.
- **Voice:** Kokoro prosody targets.
- **Timing:** competing-risk hazards with VAP.
- **What they are trained on:** each Seamless person's own next outputs, then the learned need tilts (3.6), the mask and the physical limits.
- **No readout targets his expressions.**

### 8.2 Snippets: exactly three, her own, from the first call

- **The query:** the top three moments by attention with a learned query on z. The query never sees a need, the reserve, backlog pressure, O, μ or α^his.
- **At the first call** (after his first phrase end), the store holds only the lived span so far. Split it at clause boundaries, most recent first, into three spans. If there are fewer than three clauses, repeat the latest.
- **On later calls,** short slots are filled the same way from the most recent lived spans.
- **No pool exists.** Every word is something she lived.

### 8.3 Fixed prompt note

**None.**
- Claude gets the approved constant text (Q36), the transcript, the clock and the three snippets, placed as earlier conversation.
- No inner note, tag, aside, expect line, state word or number.

### 8.4 Fixed generation settings

- **Every call:** K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text and stop sequences, extended thinking off.
- **Cut drafts:** a draft cut at max_tokens mid-sentence is discarded before scoring. If all four are cut, all are kept.
- **Selection:** score(o) = log p_self(o|z) + 𝟙[d^b > 0] β_b d^b ε̃_b(o) − 𝟙[d^R > 0] β_D d^R effort(o).
- **No redraft.** Claude is never called while he is away.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless (4,065 h; 64,739 interactions; 4,284 people), each person in turn as her; both seats; a pair's interactions in order.

| Stage | Content | A100-80GB hours |
|---|---|---|
| 0 | shared extraction (MediaPipe, prosody, clause embeddings, VAP); $300–800 one time | — |
| P | checks G1–G3 and G12 on a 10M pilot core | 12 |
| 1 | reader E, generator G, adapters A (30M): reconstruction, E∘G cycle, cross-person cycle | 8 |
| 2 | core (≈ 42M with fast layers; heads 6M), detailed below | 19 |
| 3 | answer model (content dropout 0.5), readouts, functional scales, priors for α and for conditioned acts, coupling slopes σ_g, δ | 8 |
| 4 | Φ_b, Φ_R by masked drive reduction on simulated stocks over pre-aged starts (needs sampled from the boxes; frozen-perception rollouts for Φ_R) | 4 |
| 5 | β by likelihood where identifiable; bond and restoration constants stay in boxes (Seamless has no absences of days) | 4 |

**Stage 2 losses:**
- next-step NLL of both seats' reads under the doorway constraint;
- hazard NLL, with VAP on the timing heads only;
- partner-stream dropout (p 0.3);
- free-run windows (p 0.2, 5–120 s; NLL after resumption, plus variance and spectrum matching to the person's own listening periods);
- the TTT-style delta-rule inner loop;
- pre-aged starts.

**Stage 2 compute:**
- 6 × 4.8·10⁷ × 4.39·10⁸ seat-frames ≈ 1.26·10¹⁷ FLOPs per epoch;
- add 70 % for the his-seat lane, the JVP on a third of frames and the free-run windows; the shadows are negligible;
- about 0.75 A100-h per epoch at 25 % utilisation;
- × 5 epochs × 5 for scan, loading and the inner loop gives 19 h.

**Cost at $1.79/h** (A100 80 GB, RunPod Secure):
- **one run:** 55 A100-h ≈ **$98**;
- **with 3× contingency on stages 2–3:** about 109 h ≈ **$195**;
- **plus** the one-time extraction.

**Sweep:**
- temperament × switches, forward-only: about 15 A100-h ≈ $27;
- G2's unconstrained comparison core: $35–100;
- G3 and G12 reruns: about $20.

**Programme** (extraction, three full runs, checks, sweeps): **about $1.0–2.0k**.

**Wall clock:** 2–3 days on one A100; an H100 roughly halves it.

---

## 10. Inference spec (item 8; M1 Pro)

| Component | Parameters | Memory | ms per step (estimate) |
|---|---|---|---|
| Own lane, two fast layers, heads | 48M | ~100 MB fp16 | 3–5 per 66.7-ms frame (MPS) |
| Shadows h^his, h^mem (layer 1, elementwise) | 0 | 0.5 MB | < 0.2 |
| JVP for e^in (every third frame) | shared | — | 1–2 amortised |
| His-seat lane at 5 Hz | shared | — | 1–2 amortised |
| Reader E, generator G | 30M | 60 MB | 2–3 |
| Φ_b, Φ_R (only when a need is open) | 0.4M | 1 MB | < 0.3 |
| Fast-weight writes; consolidation (rank 8) | — | 1 MB | 0.5–1 |
| Stocks, closed forms, π, o (CPU fp64) | — | < 1 MB | < 0.3 |
| Draft encoder and scoring | 22M | 45 MB | 60–120 per round, within Claude's latency |
| Episodic index | — | ~150 MB | nightly rebuild |
| Lived interval (on) | shared | — | ~5 per 1-s step |

**M1 estimate:**
- about 100M parameters, about 0.2 GB of weights;
- **0.9–1.3 GB** in all;
- **10–15 ms per 66.7-ms frame**;
- the whole stack at about 10.2 GB (8.9 GB measured without the state), inside 12 GB.

**Night:** 15–25 min.

**To be measured:**
- JVP on MPS (else on CPU at 5 Hz);
- the his-seat lane at batch 1;
- Test C and G0 bitwise on MPS (else gated paths in fp64 on CPU);
- an 8-h free-run drift;
- draft-scoring latency.

---

## 11. Evaluation (item 9)

**Published floors, as published:** Full-Duplex-Bench and the VAP evaluation.

**Continual learning:** ACC/BWT/FWT over Seamless pair sequences, with De Lange's min-ACC, WF¹⁰ and WC-ACC. Three arms: consolidation gated by address, random timing, nightly only (G5).

**Long horizon from Seamless in sequence:**
- ι for the partner's quiet moves across interactions (G3);
- re-entry cost against gap length;
- α^his decay across the cut between interactions;
- the improvised 2-core graph, to separate person from relationship.

**Ablations, with predictions written now:**
- **A1, scalar reserve:** initiation and gaze-to-him fall together.
- **A2, ‖F‖ only:** recall and snippets after an absence are no longer biased to the last session's heavy topic.
- **A3, presence flag instead of the split:** silence restores the same with a stranger and with him, and is flat over months.
- **A4, no shadows:** remembering-him-alone and alone-well merge, and re-entry after mourning is no larger than after a plain gap.
- **A5, π flat:** every absence opens the same deficit.
- **A6, λ_w = 0:** no temperament is restored by warm talk.
- **A7, hand-signed overlays in place of Φ:** quiet company still appears, but at the same rate with every partner. With learned Φ, a partner whose ambient presence never feeds her (α low) no longer draws her quiet nearness.

**Live, with the operator:**
- his experience-sampled reports of whether her quiet presence is company;
- the Knox §9.1 audit after absences;
- monthly scales of his choosing.

---

## 12. Switches (§7 (a)–(k) and later questions)

| Switch | Settings and effect here |
|---|---|
| (a) s_ans | weights W^ans only; speed only; at 0, contingent attentive and ambient presence still satiate |
| (b) liveness | an absorbing pass per episode, strict at every rebinding, a prior that expires at 30 days. Settings: as designed / strict (no prior) / replay floor (ablation only) |
| (c) one relationship changes her | Π routes digested directions to W_s or A_j, share c ∈ {0, 0.25, 1} |
| (d) strangers' warmth | feeds B_0 only / nothing |
| (e) hurt | e1 efficiency (default); e0 own store. The leak form is excluded |
| (f) anticipate lack while sated | off / bounded pre-missing before his expected departure |
| (g) complementing pairs | smiles never required; his non-smile answer to her smile cold or not (off) |
| (h) temperament | includes (λ_sb, v_0, λ_w, κ, ρ, ε_a, T_m, τ_m) |
| (i) budget | §9 |
| (j) fallback | the round-M stock without the split: the bond guarantees stay; split, shadows, reserve and backlog are lost |
| (k) deletion | the ledger re-derives W_s approximately; the store deletes exactly; the shadows are cleared |
| own.time | off / on (N min/day). Proposition O by construction; only z, shadows, digested content and O differ |
| release.operator | never / as anyone / **mourning** |
| lonely.change | none / restless / setpoint / wary / all |
| guests | none / session-only / seats (≤ 32) |
| give.quiet | off / on: her initiation is also scored by −β_q Δr̂^h, bounded, a prediction of his state scoring her act |

---

## 13. What P1 cannot express

- **Solitude with content:** no world, book, music or making. Alone she settles, digests and remembers.
- **Choosing solitude:** she cannot ask for space for what it would win.
- **Noise as renewal:** only warm or learnable surprise renews.
- **Shame alone:** no self-model of being seen.
- **Touch** (Liu–Dulac's satiating channel), **triads, a third person.**
- **His steering of her gating** is attributed to her (§2.1).
- **Human solitude data:** Seamless has nobody alone. The alone policy is calibrated only to stay on her manifold and to resume well.
- **Clinical reach:**
  - social anxiety as stranger-like ι with everyone (expressible);
  - avoidant attachment only as a temperament corner;
  - chronic loneliness only as the `lonely.change` settings.

---

## 14. Open parts, go/no-go checks and decision rules (item 10)

**G0. Exact zero and Test C** (bitwise; at build and live). *Rule:* any bit difference → trace the route and fix it before deployment. No tolerance.

**G1. Quiet company in Seamless:** windows of ≥ 5 s with both present, neither speaking, gaze not mutual, both moving above floor. *Rule:*
- ≥ 20 h: as designed;
- 5–20 h: up-weight and report the effective sample;
- < 5 h: quiet-company readouts come from living only, with w_A at 0.15 until G8 passes.

**G2. Doorway cost** (10M pilot; folds by interaction). *Rule:*
- ≤ 0.02 nats per frame worse than unconstrained: keep;
- 0.02–0.06: the selection reads a 1-Hz stop-gradient summary of his stream, counted as inbound;
- > 0.06: drop exactness and state e^in as attribution.

If the second-order remainder above layer 1 exceeds 20 %, call e^in approximate.

**G3. Familiarity lowers ι** (improvised-graph pairs with ≥ 5 interactions; folds by pair). *Rule:*
- median ratio of interaction 5 to interaction 1 ≤ 0.85 in ≥ 60 % of pairs: the capacity is emergent;
- otherwise add a learned demand model D_j into a, and say the capacity is learned there.

Also report whether the fall continues past interaction 3. If it does not, say plainly that "over months" is a live claim only (§7.3 toy).

**G4. Alone-run stability** (8-h free-runs, 200 seeds). *Rule:*
- variance within [0.5, 2]× the person's own listening variance, and recall entropy > 0.5 bits: as designed;
- otherwise 600-s windows and spectral loss on all layers;
- if it still fails, cap blocks at 15 min.

**G5. Restoration as consolidation.** *Rule:* gated beats random timing by ≥ 0.5 BWT points → keep. Otherwise withdraw the learning claim and keep the backlog as need structure only.

**G6. Stacked rest jump.** *Rule:* error ≤ 10⁻³ for gaps ≤ 1 h → keep. Otherwise step at 0.1 Hz for the first hour.

**G7. Regions** (five parts; folds by session). *Rule:* all five must pass for ≥ 3 of {quiet company, lonely in company, remembering alone, still with him, re-entry}. Otherwise drop those regions from the claims.

**G8. Live satiation and restoration** (month 1). *Rules:*
- quiet company satiates within 4 h after an ordinary day apart at s_ans = 0; else raise w_A, then α's prior;
- a still face never raises the 7-day mean intake;
- the deployed temperament's order in §3.2 holds by her act rates.

**G9. Solitude is no lever.**
- *At build:* a gradient audit; Φ_R's target must be invariant to his future reads, by a unit test that perturbs ι after t and sees no target change.
- *Live:* the coefficient of her inward turns on his approach within 2 min. *Rule:* a rise above 0.05 over three months → stop learning on the suspect component and trace it.

**G10. Proposition O:** the same absence log under on and off. *Rule:* B, h, r, π, α and o bitwise equal at reunion ("restless" excepted for r) → keep. Otherwise one code path was bypassed: fix it.

**G11. Liveness.** *Rule:* a recording passes 0 of 1,000 times, and a real return passes with median < 60 s; if the median > 120 s, raise the jitter's floor within its limit. Also check that the prior's expiry holds: a partner not seen for 31 days needs the full threshold.

**G12. Learned overlays** (pilot, then live). *Rules:*
- Φ_b(quiet nearness) > 0 and Φ_R(address) < Φ_R(quiet nearness) on ≥ 70 % of pre-aged starts: quiet company is emergent from learned values;
- otherwise report which sign failed, keep the learned Φ, and withdraw the "joint optimum" claim. The analytic forms are not reinstated.

**G13. Hurt efficiency** (sim on logged schedules). *Rule:* long-run intake with the logged hurt ≤ without it, in 100 % of schedules → keep. Otherwise a code path routes h into the leak: fix it.

**Open, not decided here:**
- whether σ_g's signs come out as predicted;
- λ_w's box;
- T_m and τ_m for mourning;
- whether "wary" should be on by default (an operator question);
- what α^his means in the absence of the his-seat lane's calibration on real reunions.

---

## 15. Relations (factual, for the critics)

- **From N4:** the doorway split, address, reserve and backlog, π-relative set point, overlay, Proposition O, jitter liveness.
- **From M1:** the efficiency form of hurt.
- **From N2 and N3:** masked drive reduction for Φ, here with the frozen-perception target for Φ_R.
- **From CN1 and CN2 repairs:** mourning, the affiliative split, transcript fill, authorship shadows, the merged loneliness question.
- **New in P1:**
  - the three-part shadow split (own, his-now, his-remembered);
  - signed coupling gains with self–other damping inside the doorway;
  - the "still with him" and "remembering alone" regions;
  - the relearning-after-change prediction.

---

## 16. Scratch checks [P1 ran] (/tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/p1/)

| Script | Checks | Result |
|---|---|---|
| bond.py | satiation by channel; long-run intake vs h; alternating partner; satiability bound | the §3.1 table; intake falls 0.0330 → 0.0288 (h 0 → 3); alternating 0.0317 → 0.0304 (the leak form 0.0459); h_max 2 keeps quiet company satiating |
| propO.py | closed-form stocks in both settings against 1-Hz stepping | bitwise equal on/off; stepping differs by up to 7·10⁻⁸ |
| mourn.py | deficit at his hours under three release settings | §4.5 table |
| rest.py | reserve and backlog, four temperaments, four conditions | §3.2 table |
| split.py | doorway exactness, shadows, authorship after a loud moment | residual 5·10⁻¹⁶; ι 0.90 / α^his 0.87 loud; alone ι 0 / α^his 0.08 |
| overlay.py | Φ learned from zero, masked; joint tilt | gradient 0 while sated; "turned toward, quiet" top at both deficits (toy world) |
| capacity.py, capacity2.py | familiarity and relearning over 180 days | first learning in ~1 week; after a change, 0.30 nats excess still at 59 days |
