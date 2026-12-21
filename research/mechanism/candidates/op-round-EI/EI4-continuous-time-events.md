# EI4: when each person's next change comes (continuous-time event models)

**Count and length, stated first.**
- **Three display lines, three assignments:**
  - (1) one recurrence on the stacked state (c, c̄, ρ): an exact flow between frames, plus a jump at learned events;
  - (2) the intensities of both people's next changes, written as their closed-form compensators;
  - (3) the read.
- The flow is written once, underbraced inside line (1), and evaluated again in lines (2) and (3) at other elapsed times. That is one function evaluated at several arguments, the way CCEH1 and CCEH3 accepted EH3's line (1).
- **Where-list items that are stated primitives:** the event head (a stated causal convolution, squared, compared with a running-percentile tracker under a straight-through indicator); the two heads (stated MLPs); the trackers (histogram counts and linear running sums without gradient).
- **Convention:** CCEB1's, as kept by CCEG1 and CCEH1.
- **Length on one footing.** I ran CCEH1's token script unchanged (/tmp/claude-0/CCEH1/len.py) over my lines in /tmp/claude-0/EI4/eqs.md:
  - (1) 119, (2) 85, (3) 79, **283 tokens** in all.
- **Against the EH designs.** No EH design covers continuous-time intensities: CCEH1's table lists "continuous-time event intensities and hazards" under "what no entrant represents". So I compare with the shortest EH designs that cover the nearest ground, a forecasting state stepped exactly in elapsed time:
  - **EH4-C: 223 tokens. EI4 is +27 % longer.**
  - EH1-S: 273. EI4 is +4 % longer.
  - EH3: 299. EI4 is −5 %, shorter.
  - The growth over EH4-C is line (2): an integrated intensity has no counterpart in any EH line.

## The three equations

Notation:
- Seats r ∈ {∘ her, • him}.
- Learned marks m = 1…M per seat (M = 8). Event types k = (r, m), 2M = 16 of them.
- D = 256 non-negative units.
- Processed step t, with elapsed time Δt_t, as the operator's absence clock reports it.
- State per stream: c_t, c̄_t ∈ ℝ^D_{≥0} and ρ_t ∈ ℝ^D, with δ_t = r̄ + e^{ρ_t}.
- Learned parameters: the population target c₀ ≥ 0 and per-unit slow rates r̄ ≥ r_min.

$$
\textbf{(1) flow and jump}\qquad \big(c_t,\bar c_t,\rho_t\big)=\big(\underbrace{\bar c^-_t+(c_{t-1}-\bar c_{t-1})\odot e^{-\delta_{t-1}\Delta t_t}}_{c^-_t},\ \underbrace{c_0+(\bar c_{t-1}-c_0)\odot e^{-\bar r\Delta t_t}}_{\bar c^-_t},\ \rho_{t-1}\big)+\bar\varepsilon_t\big(i_t\odot(z_t-c^-_t),\ \bar\imath_t\odot(\bar z_t-\bar c^-_t),\ \hat\rho_t-\rho_{t-1}\big)
$$

$$
\textbf{(2) intensities}\qquad \Lambda^{k}_t(s)=b_k s+w_k^{\top}\Big[c_0 s+(\bar c_t-c_0)\odot\frac{1-e^{-\bar r s}}{\bar r}+(c_t-\bar c_t)\odot\frac{1-e^{-\delta_t s}}{\delta_t}\Big],\qquad \lambda^k_t(s)=\partial_s\Lambda^k_t(s)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(L^r c_t(\tau),\ B^r(\tau)\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t(\tau);\ \bar c_t;\ \log\Lambda_t(\tau);\ e^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Where-list** (nothing here is stored except as noted):
- **The flow** Φ_s(c, c̄) = (c̄₀(s) + (c − c̄)e^{−δs}, c̄₀(s)), with c̄₀(s) = c₀ + (c̄ − c₀)e^{−r̄s}. It is line (1)'s underbraced part. In lines (2) and (3), c_t(s) means the first component of Φ_s(c_t, c̄_t).
  - λ^k_t(s) = b_k + w_kᵀ c_t(s) exactly.
  - Λ is λ integrated from 0 to s, in closed form.
  - (1 − e^{−r̄s})/r̄ is computed as −expm1(−r̄s)/r̄, and equals s at r̄ = 0.
- **Signs.** w_k = softplus(θ_w) ≥ 0, b_k = b_min + softplus(θ_b) with b_min = 10⁻⁴ s⁻¹, c₀ = softplus(θ₀), and δ = r̄ + e^ρ ≥ r̄. These keep the state, and hence every intensity, non-negative at every elapsed time (identity E3 below).
- **Learned events** (the marks; nothing named):
  - s^r_{t,m} = (Conv_m(f̃^r_{t−7…t}))²: the squared output of a stated causal convolution over the last 8 frames of seat r's lived features (65 channels; one kernel bank shared by both seats).
  - ε^r_{t,m} = ST(𝟙[s^r_{t,m} ≥ κ^r_{t−1,m}], σ((s − κ)/T_e)) · pres^r_t. ST is the straight-through primitive: the hard indicator forward, the sigmoid's slope backward.
  - κ^r_m is the stream's own tracker percentile of s, set so that each mark fires at a fixed rate per second of lived time (§3). It is read at t − 1 and carries no gradient.
- **ε̄_t** = min(1, Σ_k ε_{t,k}), per unit times (1 − held). Held units take no jump (hold's own bit, §11).
- **Gate head** (stated MLP 573 → 256 → 768, σ, σ, clip): (i, ī, ρ̂) from [LN log1p c⁻; LN log1p c̄⁻; ε_t (16 indicators); κ_t; u]. It reads **which** marks fired, never their content or size (G1).
- **Candidate head** (stated MLP 637 → 512 → 512, softplus): (z, z̄) from the gate head's input plus the event's content ξ_t = [max_m ε^r_{t,m} · ς^r_t · P_ξ e^r_t]_r (2 × 32).
  - ς is the singular-evening weight, read on the event's size z_s² = s/s̄. Here s̄ is the stream's no-gradient running mean of s, a ratio of linear running sums (CCEH1's allowed form).
- **Keep:** on a kept event, i and ī become 1 − (1 − i)^n and 1 − (1 − ī)^n, with unclipped content (§11).
- **Read:** L^r maps the 256 units to the reading seat's 2 × 65 channels in seat order (A8). B^r(τ) = softplus(head of φ(τ)) ≥ 0. Π are three projections to 64. D_θ, VIB, κ_t and φ(τ) are the harness's, as in EH1's line (3).

---

Designer EI4, round EI, 2026-12-21. Slot: row EI4 of op-round-EI/00-brief.md, **new field: continuous-time event models**.

**Read:**
- the EI brief, with its Rules for a design followed as written;
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- brief.md (Goal, Long-term goal, Principles);
- report.md (the summary; the open list with its context notes through round EH; Report 133);
- CCEH1, CCEH2 and CCEH3: summaries, standing checklist, rulings and EI slot sections;
- EH1: equations, layout, flags, rows, forward pass, interface, shapes, budget, comparison, configuration;
- EH4: equations, shapes, forward pass, objective, comparison, rows, G5, K4;
- EH6's constants, floor, `own.time`, `mourn.drains`, switch table and entry template;
- the X-files of round EA, for ingredients;
- training/data/README.md and loader.py, for shapes only.

**No data was opened. Nothing was trained or simulated.**

**Primary sources read for this file:**
- Mei and Eisner 2017 (NeurIPS), §2–3.2.2, eqs. (1)–(7), from the arXiv PDF;
- Kidger, Morrill, Foster and Lyons 2020 (NeurIPS), §1–3.5, eqs. (2)–(5), from the arXiv PDF.

Every other source is cited from memory and marked so (§16).

**Private checks** in /tmp/claude-0/EI4/ (**not evidence**):
- eqs.md: the token count above;
- chk.py: symbolic and sampled checks of the identities E1–E4 below.

---

## In words

- Her state is a small set of non-negative units (c), each settling toward a level it was last given (c̄) at its own rate, while those levels settle toward a population value (c₀) much more slowly.
- **Between changes nothing is written. The state only flows, by a closed form that is exact for 100 ms or for a day.**
- **A change is learned, not named.** Each person's recent features pass through a learned filter. A moment counts as a change of kind m when that filter's output is among the stream's rarest few per cent for its kind, at a fixed rate per second. Which filter defines a change is trained by the forecast. At a change, the state jumps toward new values that depend on what changed and on which kinds of change happened, and the jump also resets how fast it will settle.
- **From the state she reads, in closed form and for any horizon, how likely each kind of change is from either person over the next s seconds.** That includes the chance that nothing changes for a minute, and therefore when each person's next change is expected.
- The forecast of what both people will be doing at τ reads where the state will have flowed by τ if nothing changes, together with the expected number of each kind of change by then.
- Nothing names a change, a person's act, a situation or a feeling. What a change is, how it moves her, how fast its effect fades and how it raises or lowers the likelihood of the next one are all learned.

---

## 1. What modelling timing natively learns that fixed-window forecasts cannot

EH1 forecasts the mean and variance of both people's features in seven fixed windows to 60 s. EH4 forecasts discounted futures at seven learned timescales. Both forecast **what, in expectation**. EI4 adds a likelihood over **when**.

1. **A distribution over time to each person's next change, at any horizon, in closed form.** S^k_t(s) = e^{−Λ^k_t(s)} is the probability that no change of kind k comes within s. The first-change density is λ^k_t(s)S_t(s). A windowed forecast gives a conditional mean in each window. It cannot say whether a window's average change means "certainly one change, time unknown" or "a small chance of a large change". It also cannot give the waiting-time distribution, which is first-passage information, not a mean.
2. **Who changes after whom, and at what lag, as a learned hazard.** An event of hers moves the state, so his intensity is raised or lowered over the following seconds in a learned shape: rising, falling, delayed or suppressed. That is the cross-excitation kernel of a multivariate Hawkes process, made state-dependent. A fixed-window forecast blurs a lag distribution into bin averages, and it never scores whether the latency itself was predicted.
3. **Bursts and refractoriness.** Self-excitation (one change makes another of the same kind likely soon) and inhibition (a change makes the next less likely for a while) are native. Two streams with the same mean rate and different clustering give the same windowed means but different likelihoods here.
4. **Non-arrival as evidence.** The compensator term −Λ charges every second in which a predicted change did not come. So the learned flow is trained to encode how expectation should evolve while nothing happens. A regression on windowed means sees "nothing happened" only as a value near the mean.
5. **Exact elapsed time.** Λ is additive and monotone in s. Forecasts at all horizons are mutually consistent, and a day-long gap is one closed-form step (§4). EH1's bins end at 60 s. EH4's discounts are exact in Δt but do not compose into a waiting-time distribution.
6. **Rate-invariant events.** Marks fire at fixed rates per second, and intensities are in seconds. So the same operation runs at the 100-ms training frame, at the harness's decimations k ∈ {1, 2, 3}, and live at any frame rate (B7).
7. **A learned vocabulary of changes, and a sparse write.** Her state moves only at the moments the trained event head marks: about 4 changes per second per person summed over the eight marks at the default bank (§3), with an event of either person in roughly half the frames. Every other frame is flow. What she keeps is shaped by when things changed, not only by what was present.

**The connection to EH4, and where they part.** Take EH4 with an event indicator as its cumulant. Its row at discount τ_h holds E[Σ_j e^{−(t_j − t)/τ_h}], which is ∫e^{−s/τ_h}λ(s)ds under the no-update flow: the Laplace transform of the expected-count curve at seven points. EI4 holds the whole curve λ(s) and its integral, so it also gives the first-event distribution. Seven Laplace points do not determine that distribution unless the process is Poisson. Conversely, EH4 keeps a separate outlook for every context slot (P × K bindings). EI4 keeps one compressed state, 256 units per stream.

---

## 2. Which of brief.md's Principles it serves

CCEH3 found the current families weakest on Principles 3, 6 and 2.

- **The Long-term goal, directly:** "each side's expression moves the other's state **and the timing feels right**", and S5's claim that one face comes to follow the other's. Following with a lag is a cross-intensity, which is what line (2) learns and scores. No EH entrant has a quantity in which timing is scored as timing.
- **Principle 2 (valence and arousal read out, not set): partly.**
  - The total intensity Λ̇_t = Σ_k λ^k_t(0) is "how fast change is expected now". It is a candidate arousal-like **reading** that a later probe could test.
  - Λ^∘ against Λ^• says whose change is expected.
  - Neither is a variable, a target or an input to the dynamics. Nothing is named "arousal" in the mechanism. No valence-like quantity is proposed here.
- **Principle 10 (one formal core): strongly.**
  - The objective is one likelihood of a marked point process with continuous marks. The harness's forecast is the multi-horizon mark factor; L_PP is the time factor (ground process). For a marked point process, these are the two factors of the joint likelihood (Daley and Vere-Jones, from memory).
  - The factorisation is not exact here, because the harness scores marks at fixed horizons rather than at event times. Said plainly.
- **Principle 1 (no labels): yes.** Events are learned changes in continuous features, not detected categories. I29 (X2) used named onsets; that is exactly what is left out here.
- **Principle 3: only in its weak form.** One law for both seats (A8) and one state that both people's changes move, so mirroring of timing can emerge. **It does not read him by inverting her generator.** That is EI5's slot.
- **Principle 6: not served.** No satiable variable, no reward. The guard (§11) keeps it so.
- **Principle 4:** the fast loop never waits. About 0.5–1.3 M multiply-adds per frame (§5).
- **Principle 5:** ablation predictions, §13.

---

## 3. Learned events: what they are, why they cannot collapse, and the gradient split

**Definition.**
- An event of kind m for seat r at step t is defined by the learned statistic s^r_{t,m}, the squared output of a causal 8-frame convolution of that person's lived features.
- It fires when s reaches the stream's own percentile κ^r_m. Both seats use one kernel bank (A8).
- **What counts as a change is the convolution, which is learned. The threshold is a learned statistic's own rank.**

**The rate bank.**
- The eight marks fire at fixed rates per second of lived time, log-spaced: 2, 1, ½, ¼, ⅛, 1/16, 1/32 and 1/60 per second.
- The tracker's percentile is set per stream so that p_m(k) = 1 − k·r_m·0.1 s at decimation k. That makes the rates per second, not per frame.
- The bank is a design constant like K = 128, not a behavioural law. It ensures that some changes are frequent and some rare. The gate tests one alternative bank (all at ½ per second).

**Why the definition cannot collapse.**
1. **Never-fire and always-fire are impossible.** The rate is fixed by rank.
2. **No self-predictable events.** If the point-process loss could shape the event head, it would learn changes that are easy to predict from earlier changes, for example a periodic filter. **So the event head and its convolution receive gradient only from the harness's forecast loss** (`mark_grad = forecast_only`, the main arm):
   - L_PP's gradient is computed with `torch.autograd.grad` excluding the convolution's parameters;
   - the convolution's gradient comes from a second backward pass of L_harness alone;
   - cost about ×1.35 per step, booked in §8.
   - The event head therefore learns the changes whose content and timing help forecast both people's features. The intensity learns to predict those events. This is a stop-gradient pair, like a target network.
   - The arm `mark_grad = joint` (one backward) runs at the gate with a collapse log: time-rescaled KS and mark self-predictability. It is reported, not adopted by loss.
3. **Events are computed only from features, never from the state or the clock.** So an event cannot be a function of elapsed time.

**Per-stream thresholds** make an event "a change for this person": rank within the person's own lived history.
- Population table until warm (CCEH2 J2): the rarest mark at 1/60 s⁻¹ needs about 10/(1 − p) ≈ 6,000 frames.
- Cold sentinel +∞, never nan.

**The tracker in the count.**
- κ enters only as a rank threshold in the hard indicator, and as a no-gradient shift in the straight-through surrogate.
- s̄ is a ratio of linear running sums, used only in ς.
- Both meet CCEH1's conditions for a primitive: no learned parameter in the update, no gradient, output not a continuous normaliser inside a line.
- If a critic rules the surrogate's shift a normaliser, the repair keeps the count: replace σ((s − κ)/T_e) by σ((s − κ)/T_e) with κ detached and T_e a fixed constant. The forward pass is the hard indicator either way.

---

## 4. Gaps and day-long absences: exact, one step

**Identities** (symbolic and sampled in chk.py; not evidence):
- **E1, semigroup:** Φ_{s₁+s₂} = Φ_{s₂} ∘ Φ_{s₁} exactly. So a gap of Δt is one step whose result equals any subdivision without events.
- **E2:** ∂_sΛ^k_t(s) = b_k + w_kᵀc_t(s), and Λ(0) = 0.
- **E3, non-negativity:** c_t(s) = c₀(1 − e^{−r̄s}) + c̄(e^{−r̄s} − e^{−δs}) + c e^{−δs} ≥ 0 whenever δ ≥ r̄. The jump is a convex combination with non-negative candidates. So λ ≥ b_min > 0 at every elapsed time, and log λ is always finite. 10⁵ random draws with s up to 3·10⁵ s: no negative value.
- **E4:** at r̄ → 0 the slow term tends to (c̄ − c₀)s, which is finite.

**Over a gap:**
- The flow runs on the absence clock's Δt (raw, warped or stopped: the `own.time` row).
- No event is possible while a person is absent (ε × pres).
- **The point-process likelihood is censored at the onset of absence.** Time when a person is not present is not exposure (B8).
- Return times are **not modelled.** In training they follow the harness's synthetic gap law, so a return intensity would learn that law, not people. Left out deliberately (§14).

**Gradients across a day:**
- ∂c/∂(log r̄) = −r̄Δt·e^{−r̄Δt}(c̄ − c₀), bounded by |c̄ − c₀|/e.
- The jump's Jacobian in c is (1 − ε̄i) ≤ 1.
- No ODE solver runs over a gap, and no step count grows with gap length.
- State is carried and detached across chunks as in the harness.

---

## 5. Shapes, parameters, state, cost

### 5.1 Inputs per step (seat order)

| Part | Size | Path |
|---|---|---|
| lived features f̃^r (the harness's 65 channels per person; clipped at ±2ℓ at dilute levels) and the write copy under K4 | 2 × 65 (× 2) | event convolution |
| the harness's per-person embedding e^r | 2 × 128 | candidate content (P_ξ, write copy) and the read |
| presence pres^r | 2 | events; exposure |
| κ_t (log of δt + 0.01 s, and the harness's time features) | 6 | heads, read |
| u: the harness's `OperatorRows` (39 slots; v8's when it lands) | 39 | heads |
| τ, φ(τ) at the loss horizons, and the next-event offsets | H ≤ 6 | lines (2) and (3) |

**Never input:** EE1's list (`speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`). The loader's pair-level turn fields are never read. Events are learned from features alone.

### 5.2 Parameters

| Block | Shape | Count |
|---|---|---|
| event convolution (shared by both seats) | 8 out × 65 in × 8 taps, plus bias | 4,168 |
| P_ξ (content) | 128 → 32 | 4,128 |
| gate head | 573 → 256 → 768 (i, ī, ρ̂) | 344,000 |
| candidate head | 637 → 512 → 512 (z, z̄) | 589,000 |
| LN (4) | | 2,300 |
| c₀, θ_r (r̄), ρ₀ | 3 × 256 | 768 |
| intensities w, b | 16 × 256 + 16 | 4,112 |
| L (seat order), B(τ) head | 130 × 256; 16 → 130 | 35,500 |
| Π | (256 + 256 + 16) → 3 × 64 | 33,800 |
| T_e, ν (learned level) | | 2 |
| **Total** | | **≈ 1.02 M** (the harness's VIB, decoder and W_z are not counted, as for every entrant) |

This is within EH1's 1.0 M ± 10 %, so it compares at equal size.

### 5.3 State per stream

| Tensor | Shape | Numbers |
|---|---|---|
| c, c̄, ρ | 3 × [256] fp32 | 768 |
| causal window (both seats; write copy under a strict K4 reading) | [2, 7, 65] (× 2) | 910 (1,820) |
| trackers (no gradient): event statistic per seat × mark | [16, 128] log bins | 2,048 |
| keep statistic z_s² per seat; s̄ running sums | [2, 128]; [16 × 2] | 288 |
| hold statistic \|c̄ − c₀\| over unheld units | [128] | 128 |
| **Total** | | **≈ 4.1 k numbers, about 17 KB** |

That is about 60× smaller than EH4's 0.236 M and EH1's map. The richness here is in the learned flow and intensities, not in a stored table. §9 says what that costs.

### 5.4 Cost per frame (live, B = 1, both seats; multiply-adds)

| Item | Cost |
|---|---|
| event convolution, both seats | 8.3 k |
| P_ξ, both seats | 8.2 k |
| gate head | 0.34 M |
| candidate head (live: only on frames with an event, about half at the default bank) | 0.59 M |
| flow and jump | 3 k |
| intensities at one s (16 × 256) | 4 k |
| read at 5 horizons (flow, L, Π) | 0.35 M |
| **Total** | **0.5–1.3 M**, under 0.015 GFLOP/s at 10 Hz |

EH1 is 3.8–5.9 M per frame.

### 5.5 Training memory (estimates from shapes, not measured)

- B = 128, L = 600, checkpoint every 25 steps: the stored per-step activations of the two heads are about 3.3 k numbers per stream. Peak about **5–8 GB**, dominated by the harness's decoder at the loss horizons.
- With the second backward pass for the event head (§3), add about 20 %. The long run at L = 1,200 with two-level checkpointing (CCEH2 J1) peaks at about **7–10 GB**.
- No ring, no versioned contexts, no fp64. **Every arm fits one 24-GB GPU with margin.**

---

## 6. Forward pass (27 lines; shapes)

```python
# B streams; seats r=0 her, 1 him; M=8 marks per seat (K=16 types); D=256 units; f [B,2,65] lived features (seat order); e [B,2,128] embeddings
def ei4_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state); live = training
    st = tree_where(inp.reset, W.init_state(), st)                    # birth: c = cbar = c0, rho = rho0, window 0, trackers empty
    c, cb, rho, win, trk = st                                         # c, cb [B,D] >= 0; rho [B,D]; win [B,2,7,65]; trk no grad
    u = W.rows(inp.u); dt = cfg.absence_clock(inp.dt, inp.gap, u)     # Δt the flow sees (own.time); any gap is one step
    rb = W.rbar(u, W.held(cb, trk, u))                                # r̄ = max(softplus θ_r, r_min); 0 on held units under exempt; pull cell
    cbm = W.c0 + (cb - W.c0) * exp(-rb * dt)                          # flow, slow part: the levels relax toward c0      (line 1)
    cm = cbm + (c - cb) * exp(-(rb + exp(rho)) * dt)                  # flow, fast part: c relaxes toward its level      (line 1)
    fw = W.write_feats(inp.feat, u)                                   # K4: his covered groups masked per reading; write factors (0.4,0.2,0.4)
    x = cat(win, fw[:, :, None], 2)                                   # [B,2,8,65] causal window, both seats, one kernel bank
    s = W.conv(x) ** 2                                                # [B,2,M] learned change statistic
    kap = trk.level(W.p_m(inp.decim))                                 # per seat x mark percentile at t-1; rate per second; population until warm
    eps = st_hard(s >= kap, sigmoid((s - kap.detach()) / W.Te)) * inp.pres[..., None]   # straight-through events [B,2,M]
    zs2 = s.detach() / trk.mean_s()                                   # event size in z² units (ratio of running sums, no grad)
    sig = W.level(zs2, u); kf = W.keep_flag(zs2, inp.zbar_flag, trk, u)   # ς: off | learned | dilute(l); keep flag (own | common)
    eb = eps.sum((1, 2)).clamp(max=1)[:, None] * (~W.held(cb, trk, u))     # ε̄ per unit; held units take no jump
    g_in = cat(LN(log1p(cm)), LN(log1p(cbm)), eps.flatten(1), inp.kappa, u, -1)
    i, ib, rh = W.gate_head(g_in)                                     # from state and WHICH marks fired; never their size (G1)
    xi = ((eps * sig).amax(-1, keepdim=True) * W.Pxi(W.write_emb(inp.emb, u))).flatten(1)   # content of the event [B,64]
    z, zb = W.cand_head(cat(g_in, xi, -1))                            # softplus candidates >= 0
    i, ib = W.keep_gain(i, ib, kf, u)                                 # 1-(1-i)^n on kept events
    c1, cb1, rho1 = cm + eb * i * (z - cm), cbm + eb * ib * (zb - cbm), rho + eb * (rh - rho)   # line (1)
    Lam, lam = W.intensity(c1, cb1, rb, rho1, inp.s_eval)             # line (2) at loss horizons and next-event offsets [B,16,H]
    ct = W.flow(c1, cb1, rb, rho1, inp.tau)                           # c_t(τ) [B,H,D]
    r = cat(W.Pi[0](ct), W.Pi[1](cb1)[:, None].expand_as(ct[..., :64]), W.Pi[2](log(Lam)), inp.emb_seat, -1)   # -> W_z, VIB, D
    mu, var = W.L(ct), W.Btau(inp.tau_emb)                            # line (3), linear path
    trk = trk.update(s.detach(), zs2, cb1.detach(), inp.pres, u)      # after the write; reset at birth
    return (r, mu, var, Lam, lam), (c1, cb1, rho1, x[:, :, 1:], trk)
```

**Notes.**
- **No Python branch on a per-stream value.** Hold, K4 reading, level, floor and the pull cell are all tensors selected by `where` (CCEH2 H4).
- **Event targets for L_PP** are computed per chunk before the scan:
  - the convolution is stateless beyond its window, so it runs over the chunk and its 600-step look-ahead in parallel;
  - the trackers are advanced over the look-ahead in a no-gradient scratch copy and discarded;
  - a reverse cumulative-min scan gives, for each t, the time T_t to the next event of any type, its type k*_t, and the censoring time C_t (60 s, interaction end, or the first frame where either person is absent).

---

## 7. Training data and objective

**Data.**
- The Seamless Interaction `official_split = train`, both people of every interaction, per 100-ms window. It is read through the harness's session cache and stream iterator over training/data/loader.py's features.
- Interactions are grouped per person into streams. Gaps follow the harness's law: 0 with p = 0.1, else log-uniform from 10 s to 1 day; a gap is one step. Decimation k ∈ {1, 2, 3}. Chunks of L = 600, state carried and detached. Lives of 4–40 interactions. The curriculum: single interactions for the first 15 %.
- Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. "Similar" corpora count only through the same extraction pipeline.
- **No data was opened.**

**Objective:**

L = L_harness + λ_PP · L_PP, where:

- **L_harness** is the harness's L_total, unchanged:
  - the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s, scored unclipped, through line (3);
  - β_VIB · KL with free bits;
  - the mismatched-partner contrast (D2);
  - λ_• · his seat's loss.
- **L_PP = −(1/N) Σ_t χ_t [ 𝟙[T_t ≤ C_t] · log λ^{k*_t}_t(T_t) − Σ_k Λ^k_t(min(T_t, C_t)) ]**:
  - from every frame t with both people present (χ_t), the exact log-likelihood of the **next event of any type**, its time and its type, under line (2);
  - the events between t and t + T_t are none by definition, so line (1)'s flow is the exact conditional state, and line (2) is the exact conditional intensity;
  - censored at C_t;
  - summed over starts. Each start is a proper conditional likelihood. Summing over starts counts every inter-event interval from every point inside it, which weights long intervals more; this is a stated scoring rule, not the sequence likelihood.
  - The sequence likelihood (starts at events only) is the gate arm `pp_starts = events`.
- **λ_PP** is chosen at the gate from {0.3, 1, 3}: the value with the best next-change NLL among those whose 2–30-s L_pred is within one seed SD of λ_PP = 0's. That is engineering, not an operator row.

**No term rewards his expressions.**
- L_PP is a likelihood of both people's learned change times under her model. It is maximised by calibrated prediction, never by more or fewer changes: −Λ charges every predicted change that did not come.
- No act is generated, scored or chosen. No quantity of his (rate, size or kind of change) is a target to raise.
- L_harness is the harness's likelihood, as for every entrant.

**Why this objective makes her state carry what the Principles ask.**
- **Persistence:** the only path from a change long ago to a forecast now is (c, c̄). Later interactions and the carry metric pay only for state that predicts these two people after gaps of up to a day. That trains r̄ (how long levels last), the jump (what a change writes) and δ (how fast it settles).
- **Timing as state:** L_PP pays for a state whose flow predicts when each person's next change comes, so non-arrival shapes the flow (§1 item 4).
- **Learned, not derived:** what a change is (the convolution), what it writes (candidates), how much (gates), how fast it fades (ρ̂, r̄), and how it raises or lowers the next change (w, b with the state's dynamics) are all trained. The forms are stated primitives: the exponential flow of Mei and Eisner's eq. (7), its exact integral, and a convex gated jump. No behavioural law is written by hand.
- **One law for both people** (A8): one kernel bank, one state, intensities for both seats in seat order.

---

## 8. Recipe, gate, budget, baselines, decision rules, logs

### 8.1 Recipe
- AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; bf16 heads, fp32 state and intensities.
- B = 128, L = 600, checkpoint every 25 steps; two-level checkpointing (100/10) in L = 1,200 runs.
- One epoch (1.0·10⁸ processed steps), with the harness's pre-registered second-epoch trigger.
- The K4 phase in the last 20 % for streams born in it.
- **Operator rows drawn as the harness draws them** (§11). They start only with a stream's life, after the curriculum.
- Initialisation:
  - log r̄ spaced from 1/(10 s) to 1/(30 days) across the 256 units;
  - ρ₀ spaced from 1/(0.2 s) to 1/(60 s);
  - c₀ = 0.1; w small and positive; b at the bank's base rates, so that λ starts at the empirical rates.

### 8.2 Phase 0 (code tests; nothing trains until all pass)

| Test | Content |
|---|---|
| TE1 | semigroup: one step of Δt = 1 day equals 864,000 event-free steps of 0.1 s (fp32 tolerance) |
| TE2 | autograd ∂_sΛ equals λ at 200 random s; Λ(0) = 0 |
| TE3 | c(s) ≥ 0 and λ ≥ b_min for random states, s up to 10⁶ s, r̄ down to 0 |
| TE4 | the r̄ → 0 limit through expm1; r̄ ≡ 0 exactly in the pull-off cell |
| TE5 | Hawkes nesting (§10, N-H): with flags set, λ equals a direct sum of exponential kernels over past events |
| TE6 | the straight-through forward pass equals the hard indicator; the backward pass is the sigmoid slope |
| TE7 | `mark_grad = forecast_only`: the convolution's gradient from L_PP is exactly 0 |
| TE8 | the next-event scan against brute force, with censoring at 60 s, interaction end and absence |
| TE9 | rate per second: at decimation k the realised event rate per second matches the bank (on synthetic noise) |
| TE10 | compiled equals eager; no per-stream Python branch; one graph serves every row draw |
| TE11 | K4: under strict readings his covered groups reach neither events nor content of the write copy; his loss targets are unchanged |
| TE12 | guard: no function evaluates line (1) at a counterfactual mark of hers; the jump is private (`seek.forecast`, §11) |
| TE13 | tracker parity, live against training; population until warm; sentinel +∞ |
| TE14 | G1 invariance: at "off", scaling an event's statistic above threshold leaves i, ī, ρ̂ bit-identical |

### 8.3 Gate (one-epoch subsample, 1 seed, 0.1–0.2 h per run)

About 14 runs:
- the main arm;
- λ_PP ∈ {0, 0.3, 3};
- `jump = additive` (the Hawkes-side nesting);
- `mark_grad = joint` (collapse log, reported only);
- `rho_state = off` (δ a learned constant per unit);
- `events = frames` (every present frame is an event: a gated continuous-time RNN);
- `content = off` (marks only);
- the alternative rate bank;
- `pp_starts = events`;
- one K4-phase run;
- one pull-off-cell run (§11);
- lr × 2.

Arm choices (jump form, `rho_state`, bank) go by the harness's Rule A, with cells over every singular-evening level and floor level, never pooled.

### 8.4 Budget (one 24-GB GPU; estimates from shapes, not measured)

**Per epoch:** about 7.8·10⁵ serial steps at B = 128. At 3–6 ms per step (forward and backward, compiled, with the event head's second backward), that is **1.0–2.0 GPU-hours**, including the decoder and data.

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | tests, throughput, tracker warm-up check | 0.3–0.5 |
| Gate | §8.3 | 1.4–2.8 |
| Full runs, 1 epoch, 1 seed | EI4 main; λ_PP = 0; `events = frames`; N-H (Hawkes nesting, no candidate head) | 3.6–7.2 |
| Timing comparator | the harness GRU with a discrete-time hazard head (C3) on EI4's frozen events | 0.5–1.0 |
| Seeds | main, 2 more | 2.0–4.0 |
| Long run | main at L = 1,200, two-level checkpointing | 0.7–1.4 |
| K4 | phase inside each full run; bias run (K4 draw from step 0) | 1.2–2.5 |
| Evaluation | every level and floor level; the carry metric per gap decade; the 60–120-s band (extrapolated in τ through the flow; labelled); timing metrics | 0.8–1.5 |
| **Total** | | **≈ 10.5–20.9, central ≈ 16** |

- The harness's shared baselines (GRU, Mamba-2, GDN) are not booked here.
- At the centre this is about two-thirds of a day on one GPU.
- **Against EH1:** EH1's first wave is about 61 GPU-hours central, and EH4 about 39. EI4 is cheaper per run because its state is about 17 KB and it has no ring.

### 8.5 Baselines (what it must beat when trained)
- **Primary metric (the harness's):** L_pred at 2–30 s on interactions k ≥ 2, against the GRU, Mamba-2 and GDN at about 1 M, against EH1-S and EH4-C where their runs exist, and against `events = frames` and N-H.
- **Timing:** next-change NLL per type on test, with EI4's trained event head **frozen**, so every model predicts the same events. Against the GRU with a discrete-time hazard head (C3) at equal size, and N-H.
- **Calibration:** the KS distance of time-rescaled intervals per type (Brown et al. 2002, from memory; under a correct model, Λ between events is Exp(1)).
- **Carry:** the harness's Carry_g(τ) per gap decade. Reset = (c, c̄, ρ) at birth, window cleared; trackers not reset.

### 8.6 Decision rules (fixed before training)
1. **EI4 earns a first-wave slot** if both hold:
   - its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline, or better;
   - its frozen-event timing NLL beats the GRU-plus-hazard comparator by more than the seed spread.
   Otherwise its intensities are reported as a diagnostic family. Nothing else changes.
2. **λ_PP:** chosen as in §7.
3. **Arm choices:** by Rule A only. `mark_grad` and `pp_starts` are definitions, reported and never adopted by loss.
4. **Operator rows** are never chosen by loss.

### 8.7 Logs (decide nothing)
- Realised event rates per mark, seat and decimation.
- Warm-up shares.
- The share of frames with an event.
- Mean z_s² at events.
- The jump size by mark.
- The spectrum of learned r̄ and δ.
- Implied cross-intensity response curves: his λ after her events, by mark, and the reverse.
- KS per type.
- Units held; the share of the hold statistic from kept events.
- The G1 invariance residual.
- The pull-off cell's L_pred and carry.

---

## 9. Comparison with existing operations

| Operation | What it shares | What EI4 adds, or why it is not just that |
|---|---|---|
| **Softmax attention; Transformer Hawkes and self-attentive Hawkes** (Zuo et al. 2020; Zhang et al. 2020, from memory) | a learned summary of past events and an intensity read | Attention's state grows with history, and its intensity between events is a softplus of an interpolated score whose integral needs Monte Carlo. EI4 keeps a fixed 4 k-number state, an exact closed-form compensator, and a day-long gap in one step. A month of events costs attention a month of keys. Attention holds no expectation of *when* anything comes |
| **S4, S4D, Mamba, LRU** | diagonal exponential flows, exact in Δt (B7, the ZOH step); Mamba's input-dependent Δ is a soft "skip this frame" | 1. Updates only at learned events: like a selective SSM whose selection is a rank-thresholded learned change, made hard. 2. The fixed point c̄ moves at each event and itself relaxes: a two-level flow, not a single decay. 3. A non-linear gated jump. 4. **An intensity read with an exact integral**, so the state is scored on time as well as content. An SSM outputs regressions at the frames it is given and has no hazard |
| **Linear attention, DeltaNet, GDN, fast weights** | an input-gated recurrent write | No associative memory: EI4 does not bind contexts to outcomes (EH1 and EH4 do). It cannot recall "what followed this context" per context beyond what 256 units compress. Fast weights have no likelihood over times |
| **LSTM, GRU; continuous-time LSTM** (Mei and Eisner 2017, read) | gated cells; the CT-LSTM's c(t) = c̄ + (c − c̄)e^{−δ(t − t_i)} and per-event δ, c̄ (their eqs. 6–7) | EI4 is the CT-LSTM's flow with three changes: non-negative cells read linearly (Mei and Eisner's tanh and scaled softplus need Monte Carlo for the integral; here it is closed); a second, slow relaxation of c̄ toward a population c₀ (persistence across days, and the place the floor and the prior pull act); learned marks from features instead of given event types. Inhibition, which motivated their softplus, is kept through the state: a jump can lower c |
| **Neural CDE** (Kidger et al. 2020, read) | z_t = z₀ + ∫f_θ(z)dX, driven by the data path; their §3.5 uses the cumulative count as a channel of X | Line (1) is a CDE driven by the path X = (t, N_t), with N_t the counting process of learned events: dz = G(z)dt + F_θ(z, mark)dN_t. The dt part is solved in closed form, so no solver runs over a gap. The control is left-continuous and causal; their natural cubic spline is not causal live. It is the jump-ODE form (Jia and Benson 2019; ODE-RNN, Rubanova et al. 2019; GRU-ODE-Bayes, De Brouwer et al. 2019; all from memory) with an exact flow |
| **Intensity-free and fully neural TPPs** (Shchur et al. 2020; Omi et al. 2019, from memory) | closed-form likelihoods of the next time | They model the next inter-event time directly. EI4 keeps intensities per type for both people, so cross-excitation and type competition are explicit, and the same state serves the feature forecast |
| **NTM, DNC, memory networks** | content-addressed slots | none of that here. No slots, no recall of one moment. The point is the opposite trade: a tiny state with a native model of when |
| **Hawkes 1971** (from memory) | λ_k = μ_k + Σ_h α e^{−β(t − t_h)} | nested exactly by flags (§10). EI4 adds state-dependent jumps (inhibition, moving baselines) and learned marks |
| **EH1** (map of moments × seven bins, certainty) | the harness, the read's form, A8, the K4 path | EH1 binds about 116 k context–future associations with certainty and can be exact over a 64-s ring. EI4 binds none. It has a likelihood over times, which EH1 cannot express (CCEH1: "no intensities in continuous time") |
| **EH4** (TD on discounted futures) | timescales exact in Δt; expectations of the future as state | EH4's rows are Laplace points of the expected-count curve per context slot (§1). EI4 has the whole curve and the first-change law for one compressed state. EH4 is richer per context; EI4 in time |

**In short:**
- What EI4 can represent that none of these can at once: a fixed-size, event-driven state, exact over any gap, whose read is a closed-form integrated intensity for each person's next change, with what counts as a change learned.
- **What it cannot:** content-addressed associations, certainty per association, overlay of two versions of one association, exact recall of one moment.

---

## 10. Nestings, joins, and hosting

**Nestings (exact, by flags; tests TE5, gate runs):**
- **N-H, the multivariate exponential Hawkes process.** Flags: `jump = additive` (c ← c⁻ + ε̄z with z a learned constant per mark, which is α), c̄ ≡ c₀ ≡ 0, ρ fixed per unit (δ_d = β_d), b = μ. Then λ_k(t) = μ_k + Σ_{h} Σ_d w_{kd} α_{k_h d} e^{−β_d(t − t_h)}: Hawkes with sum-of-exponentials kernels. Its branching ratio is not bounded by construction, and it runs at the gate only.
- **N-C, the CT-LSTM's flow:** `slow = off` (r̄ ≡ 0 and c₀ unused) with the convex jump. This is Mei and Eisner's eq. (7) with non-negative cells and a linear read. It is not their transfer function, so it is kin, not a nesting.
- **N-F, events = frames:** every present frame is an event. That is a gated continuous-time RNN (ODE-RNN-like with an exact flow). It measures what learned events buy.

**Joins with existing families (each at most three equations):**
- **J-a, EH1 with learned writer times.** EH1's (1C)/(2C)/(3) with `writer_times = events`: the closing schedule's writers gated by EI4's event head, which is a where-list primitive. Three lines. It inherits EI4's event definition but not its intensities. Proposed as an EJ slot if both pass their gates.
- **Refused:** EH1's map with EI4's line (2) as an extra read. That is four lines, because the intensity needs EI4's flow state as well as EH1's map.

**Hosting: EI4 stands alone as a family.** Its state type has no rows × slots, no ring and no keys, and it does not fit EH1's `Second` interface without a fourth line. It enters through the harness's entry template (v7 §14; v8's when it lands) and **reuses EH1's code-base modules** unchanged: `layout`, `lived`, `levels` (the tracker class), `context`'s write-copy (c_w) path for K4, `OperatorRows`, the absence clock, the schedule's look-ahead slicing (for event targets), the recipe and the harness hook. A `ctfamily/` package of about five files sits beside `mapfamily/`.

---

## 11. The standing checklist and the configuration (no switch decided; no default labelled chosen)

Rows are drawn as the harness draws them (v7 §3, v8 when it lands): equal shares wherever a row's levels are all trained settings.

### 11.1 G1–G5, H1–H3

- **G1 (at "off", no learned per-moment weight reads the written moment's own size).**
  - Met with one stated exception, which is the definition of an event: the indicator 𝟙[s ≥ κ] reads whether the moment is a change. Above threshold, its weight is 1 whatever its size.
  - The gates i, ī and the rate ρ̂ read only the state and which marks fired (TE14).
  - Only the candidates (values, like EH1's targets) read content.
  - Label: "the event indicator is a selection by rank of a learned statistic: G1's exception, by construction".
- **G2:** no content-selecting gate is overridden for flagged moments. Kept events change the gate's exponent, never its input.
- **G3, joint keep with cap:** a kept event writes n-fold with unclipped content; every other event takes the drawn dilute level.
- **G4, one keep code; hold its own bit (H3):** yes.
- **G5, what a larger moment does to its own persistence, with key and rate routes:**

| Level | What a larger event does |
|---|---|
| off | it fires at most once per mark (weight 1). Its content size reaches z and z̄, the values, so it can move the slow level c̄ further, and that lasts at the units' r̄. **Rate route:** none from size (ρ̂ reads which marks fired, not size); r̄ is static. **Key route:** none (no keys). **Mark route:** a larger change can cross the rarer marks' thresholds too, so more kinds fire at once; which kinds fired is read by the gates. Learned |
| learned | the Student-t weight on z_s² shrinks the content of unusual events; routes as off |
| dilute at ℓ | content scaled by ς = ℓ·rsqrt(max(z_s², ℓ²)); data clip ±2ℓ on f̃; routes as off |
| keep (n) | gates 1 − (1 − i)^n on c and c̄, unclipped: the event's content is written as if n times, into the slow level too |
| keep with hold | as keep. Held units take no jumps and, under `keep.decay = exempt`, r̄ = 0 on them |

- **H1 (rate heads see the present):** ρ̂ sees the present only through the 16 indicators of which marks fired, a coarse rank of size. Logged: ρ̂'s response by mark at "off". The masked arm (`rate_input = masked`: ρ̂ from the state alone) is a gate arm, reported.
- **H2:** the floor's levels span the gap law (§11.4).
- **H3:** hold is its own bit.

### 11.2 K4: shares, readings, word clause

**Shares:** `self_write` (her events' write factor) and `k4_write[group]` (his groups in the write copy of his features) at {0, ½, 1} with **(0.4, 0.2, 0.4)**.

**Write copy:** his covered groups are masked in the write copy f̃^•_w, and the factor scales them, as EH1 does with c_w. Events and content that **write** her state come from the write copy. **His L_PP and L_pred targets always come from his full features.** Predicting him is not crediting him.

| Reading | What must not read his covered groups | Label |
|---|---|---|
| D172 | nothing | base |
| (i) | per-moment weights: his event indicators that gate the jump (ε̄, and the gates' indicator inputs) from the write copy. Candidates and rates from the full copy | strict |
| (i), rates masked | also ρ̂ from the write copy | **broader, labelled** |
| (ii-a)/(ii-b) | also the candidates' content (where a change is filed: the nearest analogue of keys) | strict |
| (iii), her targets kept | every write quantity from the write copy; her targets still enter L_PP and L_pred | narrower than (iii) in its target half |
| (iii), her targets excluded | as above, and her events neither write nor enter the losses on that stream | faithful on recorded data, at the cost of her rows' learning on that stream |

- Neither (iii) form is chosen; both are drawn ½ / ½ inside (iii)'s share.
- **The word clause:** both recorded readings are met at `k4_write[words]` = 1, because nothing credits an act. Factor 0 and `k4_words_input = off` are the broader third reading, labelled.
- A reading whose TE11 fails is reported "not implemented", never as a reading.

### 11.3 The singular evening, at every level, and the keep criterion

- **`innovation_bound`** {off, learned, 8, 4, 2} at 0.2 each, as above. The operator's level replaces the learned weight.
  - Squared statistic: z_s² = s/s̄, with mean 1 by construction.
  - ς multiplies content, not a squared bracket, so no centre c(ℓ) is needed. Said so for the template's column.
- **`keep_singular`:**
  - unset ½;
  - else level {99th, 99.9th, 99.99th} of z_s² **among events** × budget (n ∈ {10, 30, 100}, n_k ∈ {1, 4, 16});
  - criterion: **common** (the harness's decoder statistic z̄²) or **own** (z_s² of the event), ½ / ½.
  - Label for own: "singular means a change far larger than this person's changes of that kind".
  - The keep level never includes the moment it judges (tracker read at t − 1).
- **`keep.decay`** {ages, exempt} ½ / ½.
- **`keep_second`:** n/a.

### 11.4 The permanence floor and the prior pull

**`permanence_floor`** {none, 1/week, 1/day, 1/hour} at ¼ each: r̄ ≥ r_min on every unit. Since δ ≥ r̄, it bounds everything.

| Level | Half-life of anything unrefreshed | Retention bound over one live month | Over one live year |
|---|---|---|---|
| 1/week | 4.85 days | 0.014 | e^{−52} |
| 1/day | 16.6 h | e^{−30} | e^{−365} |
| 1/hour | 41.6 min | ≈ 0 | ≈ 0 |

- These levels span the training gap law. A slower level (1/month, 1/year) is indistinguishable from none in training and identified only live (CCEH3 H5).
- **`keep_vs_floor`** {exempt, reaches} ½ / ½ where both are set. Exempt: held units keep r̄ = 0. Reaches: held units decay at r_min. No default.

**The prior pull on means:**
- It is c₀: the levels c̄ relax toward the population c₀ at the learned rates r̄.
- **Here "pull off" is representable and stable:** r̄ ≡ 0 exactly. c̄ is then a convex combination of bounded candidates, with no expansion.
- So EI4 can **draw the five-cell joint row** CCEH3 asked for (H4): pull off with floor none; pull on with floor none, 1/week, 1/day or 1/hour. Equal shares, on streams born after the curriculum, scored at every cell.
- The cell's code is v8's to lay out (one bit beside the floor code). Until v8 lands, it is one gate run and one evaluation cell.
- "Pull off with floor > 0" demands opposite things of one rate. It is neither drawn nor defined.
- **No cell is chosen.**

### 11.5 Erasing or overlaying; `cause_birth`

- **Erase only, labelled:** every jump revises (c, c̄) in place.
- Hold keeps old content on held units. That is protection, not two versions.
- **Overlay is not representable.** `cause_birth` has no place.

### 11.6 `seek.forecast` and every route to the forecast handle

- **Guard:** no act is generated, scored or chosen. Labelled **"encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision."**
- **The handle row (new route, named):** "R1-effect in EI4: the change in his intensities λ^•(s) after a counterfactual event of hers injected into line (1); sits at `seek.forecast` / L27; not proposed, not wired."
- That is the only route to the handle in EI4. TE12 keeps line (1) private: no API evaluates the jump at a mark she did not make.
- Before "on" is ever wired, the record's "off" form must be computable here. That is a note beside the switch, not a decision.

### 11.7 Other switch rows

- **ϑ_N (`need_acts_stored`):** no effect. There is no generator of her own acts. Her events are her recorded behaviour, read like his.
- **`own.time`:**
  - `absence_clock` (raw, warped, stopped) sets the Δt the flow sees on gap steps. Exact for any value; zero gaps train "stopped".
  - `.sensed`: whether κ_t sees raw time or the clock's.
  - `gap_replay`: not implemented (no store), budget 0.
  - Nothing is computed during an absence except one closed-form step.
- **`mourn.drains` (`partner_drain`):**
  - an extra decay e^{−dΔt_gap} of (c, c̄) toward c₀ on gap steps;
  - d ∈ {none, a configured rate, full};
  - **object:** under one state, **mixed** (the units hold what both people's changes wrote; said, not hidden); under per-partner states (`partner_maps` = per partner), his alone;
  - **not drawn** (the harness's reason); live only;
  - `keep_vs_drain` {exempt, reaches} for held units, live only.
- **`omission.stings` (placement only; nothing decided):**
  - non-arrival of a person's learned changes while that person is present enters the **training likelihood as evidence** (−Λ);
  - it enters her **beliefs** through log Λ in the read;
  - it enters the **written state** only through the learned flow, never by a write.
  - Absence of a person is treated as missing at random (censoring at onset; B8). The alternative exposure ("all session time counts") is a labelled level.
  - Both exposure levels can be drawn ½ / ½ if v8 gives the row a bit. Until then they are two gate runs, neither chosen.
- **`detach`, `letgo.*`, `hostile.binds`, `bond.any`, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`, L25/L27 (beyond the handle row), K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates (no enrolment; placement `partner_maps`), `cause_birth`, depth.\* and the rest of the harness's §6.11:** **no place.** Listed so that nobody assumes they are wired.

### 11.8 Entry template rows (v7 §14), filled

| Row | EI4 |
|---|---|
| Constants | τ_max = 60 s; 1 epoch; the harness's curriculum; two-level checkpointing in long runs |
| u map | 39 slots read: ℓ, keep, floor, K4, write factors. Not implemented: `cause_birth`, store rows, `gap_replay`, sub-row 2. Needs from v8: the pull bit, the exposure bit |
| G1 route | §11.1 |
| `keep_singular` tracker | z_s² among events, per seat; event statistic per seat × mark; hold statistic \|c̄ − c₀\| over unheld units |
| Hold | implemented |
| Floor | r̄ ≥ r_min; both `keep_vs_floor` values coded |
| Prior pull | c̄ → c₀ at r̄; the pull-off cell representable |
| Arm choices | Rule A: `jump`, `rho_state`, bank; reported only: `mark_grad`, `pp_starts`, `rate_input` |
| Band and carry | the band through the flow, extrapolated in τ beyond 60 s (labelled); reset at birth for carry |

---

## 12. What could reach Claude (named; nothing decided)

These are native quantities a later coupling could attach to:
- the expected time to each person's next change of each kind, read from S^k_t(s);
- the total expected rate of change;
- whose change is expected;
- the slow levels c̄.

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36). **No numbers or words are proposed for Claude's prompt, and no fixed text.**

---

## 13. Ablation predictions (Principle 5; written before training)

| Removed or changed | Predicted change |
|---|---|
| λ_PP = 0 | 2–30-s L_pred about equal or slightly worse. Timing NLL on frozen events clearly worse. KS per type worse. The learned r̄ and δ spectra collapse toward the forecast's needs (fewer units between 2 and 60 s) |
| `events = frames` | at equal size, L_pred about equal within sessions. Carry across gaps of 1 h–1 day lower (the state is rewritten at every frame, so the slow levels fill less selectively). Timing NLL worse |
| `slow = off` (r̄ ≡ 0, no c₀) | carry after gaps ≥ 10 min changes sign or vanishes; the pull-off cell's figures lie between |
| N-H (Hawkes) | timing NLL worse after the other person's changes, where suppression matters (it cannot inhibit); L_pred clearly worse (no content) |
| `mark_grad = joint` | marks drift toward self-predictable filters: KS better, frozen-event NLL "better" but L_pred worse; event content less useful |
| `content = off` | L_pred worse; timing about equal |
| `rho_state = off` | timing worse at long lags after rare marks; L_pred about equal |
| the alternative bank (all at ½ s⁻¹) | carry beyond 10 min worse; L_pred at 2–30 s about equal |
| floor 1/hour | carry after gaps over 1 h near zero; L_pred within sessions about equal |

---

## 14. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| **Point-process likelihood of his events given both histories, learned kernels** (made two-sided, with learned marks in place of named onsets) | X2 I29 (R54) | lines (2), L_PP |
| **Event-gated write with what counts as an event learned** | X2 I9 (R35, R39) | line (1)'s ε̄ |
| Hazard read for timing | X3 C3 (R91, R102, R106) | the GRU comparator; line (2) generalises it |
| Elapsed-time step; a gap is one step; rate invariance | X3 B7 (R79, R80, R122–R125) | the flow; rates per second |
| Presence as a point of the domain | X3 B8 (R73, R77, R120, R121) | ε × pres; censoring |
| A log-spaced bank of timescales | X1 S5; X2 I4 | r̄ and ρ₀ initialisation; the rate bank |
| State-dependent timescale | X1 U6 | ρ̂ decided at events |
| A store of "when" | X2 I7 (R34, R37, R38, R40) | the flow's role, without oscillators |
| Forgetting read against elapsed time since last event | X2 I20 | the flow is a function of time since the last event |
| Learned forgetting hazards | X3 B5 | r̄, δ |
| One law for both people, by role | X3 A8; X2 I2; X1 S2 | one kernel bank, one state, seat order |
| Population prior plus per-pair fast part | X3 D4; X2 I5 | c₀ and the levels |
| Births at zero weight | X3 B13 | reset to c₀ |
| Bounded-influence weight | X3 B11 | ς |
| Affect as reads of the operation | X3 C4 | the tempo reading (§2), not set |
| Multi-horizon likelihood; contrast; sufficiency | X3 D1–D3; X2 I31, I32 | the harness's loss |

**Outside the X-files:**
- Mei and Eisner 2017 (the flow and the per-event targets and rates; read);
- Kidger et al. 2020 (the counting-process channel of a CDE; read);
- Hawkes 1971 (nesting);
- the straight-through estimator (Bengio, Léonard and Courville 2013, from memory);
- time rescaling (Brown et al. 2002, from memory).

**Left out, deliberately:**
- **Named onsets** (I29's VAD, turn and blendshape onsets): Principle 1 and the 2026-12-13 rule.
- **A return intensity across gaps:** it would learn the harness's synthetic gap law (§4).
- **Monte-Carlo compensators** and tanh/softplus intensity reads: closed form kept instead.
- **Spline-driven CDEs:** not causal live.
- **An attention memory over past events:** state grows with history.
- **A content-addressed map:** EH1's job; the J-a join if wanted.
- **Unwriting on omission** (I9's second half): it would make non-arrival a write, which is `omission.stings`' territory.
- **Any act head, value or reward:** Principle 6 and the guard.

---

## 15. My own objections, each with a repair or a stated limit

1. **The state is small (about 4 k numbers).** At equal parameters EI4 may lose 2–30-s L_pred to EH1, whose map binds contexts to futures.
   - *Repair inside the design:* D = 512 at about 1.9 M parameters, as a gate arm labelled "not equal size".
   - *As a family:* the J-a join (EH1 with learned writer times) carries EI4's event definition into the map.
   - The decision rule (§8.6) makes the timing claim stand on its own metric.
2. **Summing next-event likelihoods over every start weights long intervals.**
   - *Repair:* `pp_starts = events` is the sequence likelihood, run at the gate. Report both. The main arm stays the every-start form because it matches the harness's per-frame horizons.
3. **Event targets are the model's own and move during training.**
   - *Repair:* evaluation freezes the head (§8.5).
   - The training drift is the target-network case, logged as the per-epoch change in mark rates and in which channels the kernels weight. The rates are fixed by rank, so only the definition moves.
4. **The second backward pass costs about ×1.35.**
   - *Limit:* booked in §8.4.
   - The cheaper `joint` arm is reported with its collapse log, never adopted by loss.
5. **Decimation changes the kernels' span in seconds (8 frames are 0.8–2.4 s).**
   - *Repair:* rates are per second (TE9), and κ_t carries log δt.
   - A dilated kernel per decimation is a gate arm if TE9's per-decimation KS differs by more than the seed spread.
6. **Hard events give the convolution gradient only through the straight-through surrogate.**
   - *Limit and log:* the surrogate's temperature T_e is learned within [0.05, 1] of the statistic's tracker scale; the share of the convolution's gradient per mark is logged.
7. **The read uses the no-event flow c_t(τ), which is biased when changes are likely.**
   - By design, the decoder also sees log Λ_t(τ), the expected number of each change by τ, and can correct.
   - The H1 path μ_lin = L c_t(τ) is labelled "the forecast if nothing changes".

**Left open (for the critics):**
- whether the tracker's shift in the straight-through surrogate counts as a primitive (§3; the repair keeps three lines either way);
- whether v8 gives the pull bit and the exposure bit;
- whether J-a is worth an EJ slot.

---

## 16. Sources

**Read in the original for this file:**
- Mei, H. and Eisner, J. (2017). The neural Hawkes process: a neurally self-modulating multivariate point process. NeurIPS. arXiv:1612.09328, §2–3.2.2: the log-likelihood (eq. 1), Hawkes (eq. 2), the decomposable model with scaled softplus (eq. 3), the CT-LSTM (eqs. 4–7).
- Kidger, P., Morrill, J., Foster, J. and Lyons, T. (2020). Neural controlled differential equations for irregular time series. NeurIPS. arXiv:2005.08926, §2–3.5: the CDE (eqs. 2–5), the comparison with GRU-ODE (§3.3), adjoint memory (§3.4), the cumulative count as a channel (§3.5).

**From memory, and said so:**
- Hawkes, A. G. (1971), Biometrika: spectra of self- and mutually exciting point processes.
- Daley, D. J. and Vere-Jones, D.: marked point processes and their likelihoods.
- Zuo, S. et al. (2020): the Transformer Hawkes process.
- Zhang, Q. et al. (2020): self-attentive Hawkes processes.
- Shchur, O., Biloš, M. and Günnemann, S. (2020): intensity-free TPPs.
- Omi, T., Ueda, N. and Aihara, K. (2019): fully neural network TPPs.
- Rubanova, Y., Chen, R. and Duvenaud, D. (2019): latent ODEs and ODE-RNN.
- Jia, J. and Benson, A. (2019): neural jump SDEs.
- De Brouwer, E. et al. (2019): GRU-ODE-Bayes.
- Brown, E. N. et al. (2002): the time-rescaling theorem.
- Bengio, Y., Léonard, N. and Courville, A. (2013): the straight-through estimator.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
