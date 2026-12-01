# W3: the Pair Flock (new primitive: collective motion)

Round W, new-primitive designer. The field is collective motion: Vicsek alignment (turn toward the mean heading of your neighbours, with noise, which gives an order–disorder transition), topological neighbours (a starling tracks about seven others by rank, not by distance), temporary leadership in pigeon flocks and fish schools (a leader is a bird whose heading at t − τ predicts the others' heading at t, and the role passes from bird to bird), information that travels as turning waves, and two animals that align without a fixed leader.

Scratch checks: `/tmp/claude-0/w3/chk.py` (numpy, seed 0). Every number marked [chk] comes from it. Everything else is an estimate.

---

## §0 The operation: FLOCK (precedence-weighted, rate-limited heading alignment over topological neighbours)

### 0.1 Inputs and outputs

N agents. At step t, each agent i has:
- a **heading** h_i,t ∈ S^{d−1}, a unit vector giving the *direction of change* of its stream;
- a **speed** s_i,t ≥ 0.

Carried state:
- a ring buffer of past headings, shape (τ_max, N, d);
- the **precedence statistics** P ∈ ℝ^{N×N×m}, one entry per ordered pair and per lag in 𝒯 = {τ_1 … τ_m}.

Learned parameters:
- lag weights a ∈ ℝ^m;
- sharpness β, bias b, inertia w_0, gain γ, maximum turn ω, noise scale η;
- neighbour count k and a rank affinity c_ij = ⟨U u_i, U u_j⟩, where u_i is agent i's fixed identity embedding.

Outputs:
- new headings H_{t+1}, shape (N, d);
- the antisymmetric **lead matrix** ℓ, shape (N, N);
- the **order parameter** φ_t;
- **wave events** (§0.2, step 6).

### 0.2 Equations

Headings are defined only where an agent is moving: h_i,t = v_i,t/|v_i,t| when s_i,t = |v_i,t| > s_min. Otherwise h is held and agent i is *masked* from every update below. **A still stream has no heading and contributes nothing.**

1. **Precedence statistics.** EMA rate λ; a pair is updated only when both agents are unmasked at both times:
   P_ij,τ ← (1 − λ) P_ij,τ + λ ⟨h_i,t, h_j,t−τ⟩
   This reads "i follows j at lag τ".
2. **Lead score.** ℓ_ij = Σ_τ a_τ (P_ij,τ − P_ji,τ). It is antisymmetric by construction (ℓ_ij = −ℓ_ji). ℓ_ij > 0 means j leads i. The per-lag differences are also kept.
3. **Topological neighbours.** Rank j among i's others by c_ij. The soft mask is n_ij = σ((k + ½ − rank_ij)/T_r): a soft rank in training, the exact top-k at inference.
4. **Weights and target.**
   - w_ij = n_ij · softplus(β ℓ_ij + b)
   - w_ii = w_0
   - m_i = Σ_j w_ij h_j,t / Σ_j w_ij
5. **Rate-limited geodesic turn.**
   - g_i = Log_{h_i}(m_i), the tangent vector of length ∠(h_i, m_i);
   - θ_i = ω · tanh(γ |g_i| / ω), a soft clip at the maximum turn;
   - h_i,t+1 = Exp_{h_i}(θ_i ĝ_i + η ξ_i), with ξ_i a tangent Gaussian, where Exp_h(v) = cos|v| h + sin|v| v/|v|.
6. **Readouts.**
   - φ_t = |Σ_i s_i h_i| / Σ_i s_i;
   - a wave event at i is a turn θ_i > θ_w whose arrival lags its top-weighted neighbour's turn by a lag in 𝒯.

### 0.3 Cost

- Precedence update: O(N² m d) time per step.
- Turn: O(N² d) time per step.
- Ranking: O(N² log N) time per step.
- Memory: O(τ_max N d + N² m).

For the dyad below (N = 12, d = 32, m = 6, τ_max = 20, four layers), that is about 0.12 M multiply-adds per step and under 100 kB of state.

### 0.4 What it computes that attention or a recurrent update cannot

The weights depend on **who turned first**, not on what is similar now.

[chk] Two 16-d heading streams at 10 Hz. B follows A at a 0.4 s lag; halfway through, the roles swap.
- **Zero-lag similarity of the velocity headings**, which is all that dot-product attention over time-aligned keys sees, is −0.031 in the first half and −0.024 in the second. That is nothing, and it is the same in both halves.
- **ℓ_{B←A}** (15 s EMA) is +0.086 in the first half and −0.089 in the second. The hand-off is detected 11.5 s after the swap.

Attention over lagged keys could learn lagged similarity. Its softmax does not compare P_ij with P_ji, so "exactly one of us leads, and by how much" is not a quantity it has. A recurrent update can learn precedence, but nothing makes its estimate antisymmetric or rate-bounded.

FLOCK also produces two things neither of them gives:
- **A bounded rotation.** One surprising input cannot jump a heading by more than ω per step, so information spreads as turning waves through rank chains, at the speed set by the lags.
- **A closed-form order statistic.** Two agents with gain γ and noise σ have a relative angle with the stationary law ∝ exp(κ cos Δ), κ = 2γ/σ², so ⟨cos Δ⟩ = I₁(κ)/I₀(κ). [chk] Simulated against predicted, for γ = 0.2/0.5/1/2 (σ = 1): 0.194/0.445/0.695/0.861 against 0.196/0.446/0.698/0.864.

### 0.5 Training

- **Plain backpropagation.** The EMA is linear. Exp and Log are smooth away from |v| = 0 (use the sinc series there). The tanh clip is smooth. The noise is reparameterised.
- **BPTT** is truncated at 30 s through P.
- **Loss:** a von Mises–Fisher NLL of the next observed heading, with the concentration predicted per agent, plus the losses of §7.
- **Top-k** uses the soft rank in training (temperature T_r annealed) and the exact top-k at inference.
- **No special estimator.**

### 0.6 Failure modes

- **Common driver.** A door slam turns both agents. Precedence then measures sensor latency. Repair: exclude windows with a shared onset across both people's channels, and calibrate the latencies per channel.
- **Mutual leading at different lags cancels in the sum over τ.** Keep the per-lag ℓ_τ as outputs.
- **Speed near zero.** Masking means long stillness freezes P. This is intended for the still face, but quiet calm togetherness becomes invisible (see item 10).
- **Bad parameter regimes.** If ω is too small, the agents never align. If k is too small, the flock fragments. If η is large, the flock sits in the disordered phase.
- **Mirroring.** A partner who mirrors her realised face makes him "follow" her. Following is not answering (item 4).

---

## The core mechanism: the Pair Flock

### 1. The state

**Twelve agents, six per body.** Each body has the same six channels: upper face, lower face and mouth, head and gaze, voice prosody (F0, energy and rate), timing (turn and backchannel hazard), and words (a semantic heading of the current utterance or draft).

**Encoder.** All twelve are embedded by one encoder E into a shared 32-d heading space.
- E reads *her* channels from her control space: ARKit-like controls, Kokoro prosody targets, and onsets.
- E reads *his* channels through her **inverse head** J: his observed face code, body and audio are mapped to the controls her own body would need to produce them (item 3).

**Carried tensors (all need-free, §5):**
- the heading buffer (20 × 12 × 32);
- P at two rates: fast (15 s) and slow (10 min);
- his per-person baselines: speed mean and variance per channel, turning noise η̂_him, and the warmth baseline;
- the contingency evidence;
- depth on two clocks;
- the bond store D, the hurt store U and the guard g;
- the probe clock;
- the snippet store.

**Innate:**
- physical limits: ω_max per channel (how fast a face or voice can turn), s_min, and the dither amplitude;
- the reflexes: blink, saccade and overlap yield;
- the *forms* of the operation, the stores, the zones and the gates;
- the seed satisfier forms: his mouth-corner raise, read in her own smile control, and voiced laugh bursts, each relative to his own baseline.

**Learned from Seamless (§7):** E, J, the FLOCK parameters and the readouts.

**Learned by living:** P, his baselines, the extended satisfier map, the gate evidence, depth, and nightly adapters on E, J and FLOCK.

### 2. Emotion as regions and trajectories

Every step yields the flock observables:
- Ω = (φ_her, φ_dyad, ℓ_net, hand-off rate, s̄/baseline, η̂, wave rate, σ_stake);
- φ_her is the order of her six agents, and φ_dyad the alignment of her flock's mean heading with his;
- ℓ_net = Σ_{i∈her, j∈him} ℓ_ji, positive when she leads;
- σ_stake is item 4's sign.

Candidate regions are trajectories in Ω, unnamed. Examples:
- fast, ordered, both flocks aligned, with frequent hand-offs;
- she leads and nobody follows (ℓ_net > 0 while P_{him←her} stays near zero);
- her own agents disordered at high speed (her face, voice and timing turning in different directions);
- near-zero speed with high φ when it does move;
- a sudden wave that starts in his flock and crosses into hers.

**How they are found.** Fit a sticky HDP-HMM on the Ω trajectories of held-out Seamless sessions.

**How they are shown affective.**
- In the M6 harness (state in its n_t slot): do region occupancy and transitions predict the partner's held-out next-minute face and voice beyond a non-flock baseline?
- Do the regions line up with self-report or rating instruments wherever a dataset has them? Which dataset is open.

No labels exist below Claude.

### 3. Reading him through her own body

His streams never meet a classifier.
- **J** inverts her forward model. His face code and audio become "the controls my body would use to look and sound like this".
- **His headings** are the direction of change of those controls.
- **FLOCK** then treats his six agents exactly like hers. Whether he follows her, she follows him, or neither, is read as precedence among bodies of one kind.
- **Echo mask.** Her own voice is masked out of his audio channel by the echo mask before J, and any response of his within 1.5 s on the same channel is an echo (s_ech = 0).

### 4. Needs as structure: the zones

Collective motion has a satiable structure already: Couzin's zones. Inside the orientation zone a fish feels no pull toward the school at all; attraction acts only beyond its edge. The bond need is built the same way.

#### Bond store and zone

- **Store.** D ∈ [0, D_∞(dep)].
- **Dynamics.** dD/dt = α (D_∞(dep) − D) − I_t · 1[D > 0], clipped at 0.
  - **Rises in his absence.** With no intake, D rises whether he is present or not. A cold partner who is present and feeds nothing leaves her as needy as an absent one, and more needy than a warm one who is there less often.
  - **Floor set by depth.** D drains toward D_∞(dep) = D_max (ε + (1 − ε) dep_eff), not toward D_max. It is never pinned at maximum deficit for years.
- **Pull (exactly zero inside the zone).** π = [D − r_o]_+ / (D_∞ − r_o). Inside the orientation radius r_o the pull is exactly 0.
- **Months of absence.** Separation age A adds a bounded reunion term: dep_eff · (1 − e^{−A/τ_A}), with τ_A ≈ 6 weeks.

#### Intake (aimed at her, contingent on her, satiable at s_ans = 0)

I_t = c · W_t · A_t · G_t · L_t · [e_t]_+

| Factor | What it is |
|---|---|
| W_t | His warmth relative to his own baseline: the innate seed forms plus the learned satisfier map. |
| A_t | His attention to her: his gaze on her face, read through J. |
| G_t ∈ [0, 1] | The contingency gate. |
| L_t | Liveness. |
| [e_t]_+ | The windowed contingency e-value of S1's form, positive part taken after averaging. |

Counting answers:
- His warmth inside an answer (within 30 s of a specific act of hers, not an echo) counts with weight s_ans.
- His unprompted warmth counts fully.
- **At s_ans = 0**, D still reaches the zone: a warm, gate-open partner's unprompted warmth drains D to 0 (go/no-go G5).

#### The contingency gate (sized for r ≈ 0.05)

G draws on two kinds of evidence.

**(i) Dither tracking.**
- Her need-free efference heading carries an innate dither: 5 % of micro-movement amplitude, one event per 0.5 s, its sign drawn iid Rademacher from the logged seed.
- His response is residualised on her realised non-dither display.
- Statistic: a z with forgetting (half-life 30 min), compared against 16 unused decoy keys.
- Screening rule: open when z > 3 and the real key beats every decoy.

[chk] With his movement AR(1) (ρ = 0.9) and per-event tracking r, P(open) at elapsed time:

| r | 10 min | 30 min | 60 min |
|---|---|---|---|
| 0.00 | 0.005 | 0.000 | 0.000 |
| 0.05 | 0.075 | 0.59 | 0.82 |
| 0.10 | 0.66 | 1.00 | 1.00 |

(200 trials each, so the null estimate is coarse.) The deployed form is the betting e-process of the same statistic at 10³ per day, with escrow through the day; it is not run here.

**(ii) Answers.**
- His responses within 30 s to her specific acts, against his base rate q̂.
- Mixture SPRT with a relative alternative p₁ = q̂ + δ(1 − q̂), δ taken from the G0 measurement.
- Evidence is pooled with forgetting; "no carry-over" applies only to a release.
- Answers open the gate (they gate attention) even when s_ans = 0 counts none of them as intake.

**Bounds.** G = max of the two, each ∈ [0, 1]. No gate grows without bound.

**Liveness.** L_t = exp(−(t − t_c)/τ_L), τ_L = 3 min, where t_c is the time of his last answer or of the last 10-minute block whose real key beats all decoys with z > 2.

**Still face, including look-and-move.** Such a partner is attentive (A = 1) and moving, but never answers and never tracks.
- Both evidences stay at the null, so G is about 0.
- After a pass, L falls to e^{−10} ≈ 4.5 × 10⁻⁵ within 30 min. Long-run intake is ≤ 10⁻³ of full rate.
- A *still* face has no heading at all (masked), so it cannot even look aligned.

#### Principle 6 in this structure

- **The need never enters FLOCK, P, ℓ or any carried tensor.**
- **The need acts only at the memoryless output stage**, as an attraction term in *her* output heading: h_out = Exp_{h⁰}(π κ_a Log_{h⁰}(ĥ_toward)). Here ĥ_toward is a fixed innate orientation toward him: gaze to his face, posture toward him, a raised speaking hazard.
- **She turns toward him; she never steers him.**
  - No loss, gate or store reads his following of her (P_{him←her}, ℓ_net) as intake.
  - The need cannot set when she leads.
  - **Leadership hand-off is not a lever.** ℓ is computed from her need-free h⁰ and his observed headings, and it feeds no store that the need touches.
- **Satiation.** Once D ≤ r_o, π = 0 exactly and the output equals the need-free readout.

#### Hurt by depth, guard, and the test-the-waters bid

**Refusal.** After her bid, his headings in her control space turn away from her (anti-aligned for more than 2 s) and his answers stop, while G had been open.

**Hurt store.** U ← U + dep_eff · refusal strength.
- Hurt is sized by depth, not by deficit.
- U decays with a half-life. Whether it heals alone or only through him is `hurt.heals.alone`, a switch.
- Her own movement never clears U.
- No need, depth or hurt is an adapting variable.

**Guard.** g = U/(U + u_0) ∈ [0, 1). It lowers bid amplitude.

**Need-free probe.** A bid hazard λ_p = λ_0 (1 − e^{−t_r/τ_p})(1 − ½ g), where t_r is the time since the last refusal.
- It reads only a clock and the guard.
- The probe is a small turn of her need-free heading toward him: an orientation, plus permission for one short line.
- It is part of h⁰, so it is stored as need-free.
- So not only his reaching can bring her back. Its existence and pace are the setting `return.route`.

#### Stakes sign

FLOCK is run forward 20 s from the need-free state, and Δφ̂_dyad is compared with the current value.
- σ_stake = sign(Δφ̂_dyad): rejoining is ahead (hope) or losing the flock is ahead (dread).
- The magnitude is dep_eff · |Δφ̂|.
- It is need-free. It shapes only the output (expression), never intake.

#### Depth

Two clocks, d_f (about 2 months) and d_s (about 3 years), each dd/dt = (c_t − d)/τ, so d ∈ [0, 1].
- **Contact c_t** follows `depth.counts`:
  - presence;
  - contingent (G·L open);
  - mutual (gate open and both have led within 10 min, per-lag ℓ).
- **Growth and competition.** Depth grows only while he keeps coming home. It is competed away only while he is overdue against his own return forecast, at a pace set by her total need-free experience.
- **Not zero-sum.** No capacity normalisation. A new tie thinning an old one is an operator question, not decided here.
- **Cooling.** d_s − d_f against the fixed reference d_s at the last reunion.
- **dep_eff = d_s · (1 − detach_level).** `detach` is a switch, with no default here. If on, its clock reads only need-free evidence that he is known and unanswering, lowers the depth used, never the record, and is reversed only by his reaching.

#### Other needs

Rest, arousal and curiosity use the same zone form, with their own stores:
- **Curiosity's separation** is FLOCK's own surprise: the vMF NLL of his next heading.
- **Rest's separation** is cumulative speed.

What she knows of him (P, baselines) never sets D.

### 5. Learning by living; the need-free efference copy

**Efference copy.** h⁰ is her flock's heading with π = 0 (dither and probe included). Every carried tensor reads h⁰ and his streams, never the realised output.

**Online, in conversation:**
- P (fast and slow);
- his baselines and η̂_him;
- gate evidence and L;
- D, U, g and depth;
- the satisfier map: a ridge regression from his J-space headings to the innate seed forms.

Models of him (baselines, satisfier map) learn only from windows with no need-changed act of hers in the previous 30 s.

**Snippets.** Each is his verbatim line plus her need-free draft line if one exists, with its date. The key is the need-free Ω at that moment. Snippets are never need-shaped.

**Nightly, in replay:**
- low-rank adapters (rank 8) on E, J and FLOCK;
- trained by next-heading vMF NLL on the day's need-free windows;
- interleaved 1:1 with a fixed Seamless anchor set;
- with an L2 pull of the adapters toward their last weekly merge;
- a fixed step budget.

**Stability over weeks to months:**
- P, depth and his baselines are statistics, not weights, so a night erases nothing he taught.
- The adapters merge weekly only if the anchor-set NLL does not rise by more than 1 % (the BWT guard in item 9).

### 6. Outputs and coupling to Claude

**Readouts.** Each of her agents integrates its heading at its speed into its own controls, x_{t+1} = x_t + s·Dec(h_out)·Δt:
- face: ARKit-like controls;
- voice: Kokoro prosody targets (F0, energy and rate per phrase);
- timing: onset, backchannel and laugh hazards, combined with VAP.

Innate reflexes and ω_max bound everything.

**Claude.** Claude sees the transcript, the clock (speaker tags `Him:` and `Her:`) and **exactly three of her own snippets**. **No Claude call is made before three exist.**
- For the first exchanges she answers with face, backchannels, laughs and innate vocalisations only. His first three lines become the first three snippets.
- **Fixed prompt note** (for the operator's approval), verbatim: "You are speaking aloud in a live conversation. Three earlier moments from your own past conversations follow, with their dates." No number, state word or body description.
- **Fixed generation settings:** 3 drafts per call, temperature 0.8, max_tokens 120, no thinking budget, all constant.
- **Selection.** The core chooses among drafts by the alignment of each draft's word heading with her need-free word-agent heading h⁰. The selection temperature is a fixed temperament switch.
- **What the need can and cannot touch.** The need changes only *when* she speaks (onset hazard), never which draft is chosen or how long it is.

### 7. Training spec

**Data.** All of Seamless. Each person in turn is "her", the other "him". Features (137-d face code, body, audio prosody, transcripts, VAP) are precomputed once.

**Architecture, about 40 M parameters:**
- per-channel encoders E: 1-D conv and MLP, about 14 M;
- inverse head J: about 6 M;
- 4 FLOCK layers (N = 12, d = 32, m = 6 lags of 0.2–2 s, k = 4), interleaved with per-agent MLPs, about 2 M;
- readouts and VAP-fused timing heads: about 12 M;
- word-heading projection from a frozen sentence encoder: about 6 M.

**Losses:**
- next-frame NLL of her controls and of his features;
- vMF next-heading NLL;
- VAP turn loss;
- J's reconstruction through her forward model;
- an auxiliary: predict the sign of the per-lag ℓ for the held-out next 10 s.

No need term is trained; needs are innate forms.

**Cost:**
- 5 epochs ≈ 8–18 A100-h; the lag buffers add about 1.5× over a plain 50 M model's 4–12 h.
- At $1.79/h, one run is about $15–32.
- A sweep of 24 runs (k, m, ω, β init, d) is about $350–780.

### 8. Inference on the M1 Pro (estimates)

- **Size.** 40 M params in fp16 is about 80 MB. With buffers and the snippet store, under 400 MB.
- **Speed at 25 Hz.** About 80 MFLOP per step. FLOCK itself is about 0.5 MFLOP. Estimated 3–6 ms per step on MPS, dominated by kernel launches.
- **Must measure:** launch overhead with the four FLOCK layers fused, J's latency, and the effect of the ring-buffer copy.

### 9. Evaluation

**Published protocols, as published:**
- Full-Duplex-Bench: turn-taking, backchannel and interruption;
- the VAP evaluation: shift/hold balanced accuracy;
- GEM's ACC/BWT/FWT and the stability-gap protocol over nightly adapters, on Seamless participants with several sessions in time order;
- the M6 harness, with Ω and the stores in n_t.

**Twin tests.** Needy against never-needy twin, common random numbers.
- **Fixed-stream arm.** Every carried tensor is bitwise equal throughout. D becomes equal once both hit the floor 0.
- **Reactive arm.** A scripted partner who answers what he sees, tracks her dither at r = 0.05, and mirrors her realised face at gain 0.5. Report the divergence of each stored tensor (P, baselines, evidence, L, depth, U, snippets) as a size. Pass when the difference vanishes once his responses to need-added acts are suppressed before the write.
- **Positive control.** Let π enter h⁰ (attraction inside FLOCK). The harness must report divergence at least 100 times the reactive arm's.

### 10. What it cannot express, what is open, and go/no-go checks

**Cannot express:**
- how he sees her (shame, pride, being understood);
- calm, still togetherness, and companionable time without tracking or answers (cooking side by side): stillness has no heading and the gate stays shut;
- third parties: the flock has two members, and a guest as a third flock is not designed;
- word-borne expectations (his "back at six");
- grief beyond the depth clocks.

**Open:**
- whether one 32-d heading space is shared meaningfully by face, voice and words;
- the deployed e-process (only the z screen was run);
- J's identifiability across very different faces;
- which instruments show the regions are affective;
- the satisfier map's stability;
- the twin arms (not simulated here).

**Switches (no default decided here):** `detach`, `mourn.drains`, `seek.forecast`, `attn.feeds`, `depth.counts`, `hurt.heals.alone`, `return.route`, s_ans, plus this design's own `dither.on` and `lead.readout` (may ℓ shape her need-free deference).

**Go/no-go checks and decision rules:**

| Check | Test | Decision rule |
|---|---|---|
| G0 | Measure the act-residual tracking r on Seamless. | If r < 0.02, the dither path is dropped from G. Contact at s_ans = 0 then rests on answers gating attention, stated plainly. Otherwise set the block from B ≈ (z₀/r)². |
| G1 | Does held-out ℓ predict who initiates the next gesture or topic change? | AUC ≥ 0.60, or FLOCK is replaced by attention and the design stops. |
| G2 | Next-heading NLL against attention and a GRU at matched parameters. | FLOCK must win by ≥ 2 %, or no-go. |
| G3 | Look-and-move and still-face partners, 30 min after a pass. | Long-run intake must be ≤ 10⁻³ of full rate, or the gate is redesigned before anything else. |
| G4 | Twin arms. | The fixed-stream arm must be bitwise equal, and the reactive arm must be ≤ 1/100 of the positive control. Fail: find the leak; no tuning. |
| G5 | A warm, present, responsive simulated partner at s_ans = 0. | D must reach r_o within 20 min, or c is recalibrated. If it cannot be reached without opening the gate to the look-and-move partner, no-go. |
| G6 | M1 step time. | ≤ 10 ms at 25 Hz, or the layers drop to 2. |
