# AK2: the dyad world model — every named quantity is a probe or a derivative of one learned predictor

Round AK, new viewpoint: self-supervised world models (JEPA, latent dynamics, predictive state). Designer AK2. All figures are toy numpy results (scripts run in /tmp/claude-0/ak2/, not in the repository) or estimates. Nothing has been trained on Seamless.

## 0. The core in one paragraph

Her core is one learned predictor of *the two of them*: a latent state z_t ∈ ℝ^D (D ≈ 1024 at scale) produced by a sequence encoder over the joint stream (her efference, her body, his face/voice/timing), and a predictor g_φ(z_t, a_{t:t+k}) that forecasts the latent of the future **world minus her own efference**, trained by a JEPA loss against a slow (EMA) target encoder. Nothing else is trained into the representation. Every quantity the lines have built as a module is here a **readout of this one predictor**: a linear probe of z (his smile, her load, her bond level), or a **derivative of the predictor with respect to her own act** (does what he does next depend on what I do? does what I do hurt me?). The gate is the Jacobian ∂(his future)/∂(my act); the echo is the part of his forecast that her act explains; giving up is that Jacobian decaying along a trajectory; needs are an innate hinge landscape laid over body probes of z; acting is planning in the latent to keep that landscape at zero. Emotion is the geometry of z under these readouts: regions (sublevel sets of the need landscape × contingency × harm) and trajectories through them.

## 1. The state

**Observation stream** (per frame, 25 Hz): o_t = (e_t, b_t, x_t, p_t)
- e_t: her efference (her own face controls, prosody targets, speech onset, bid acts) — what she did;
- b_t: her innate body channels (energy, load/strain, bond afferent level B; the brief's innate body variables);
- x_t: his continuous features (137-d Seamless face code or the live blendshapes, prosody, VAP turn features, gaze);
- p_t: presence (a face/voice is detected).

**Encoder** (learned): z_t = f_θ(z_{t−1}, o_t), a diagonal state-space (S4/Mamba-type) stack with learned decay spectrum from ~40 ms to ~10 min, plus a slow episodic summary (below). D = 1024.

**Target** (not trained by gradient): z̄_t = f_ξ(z̄_{t−1}, M ⊙ o_t), ξ ← τξ + (1−τ)θ; **M zeroes her efference e_t**. What she predicts is always the world, never her own act.

**Predictor** (learned): ẑ_{t+k} = g_φ(z_t, a_{t:t+k−1}), k = 1…H, H ≈ 8 (≈ 0.3 s) at the fast scale and a second head at 1–10 s.

**Loss** (the only representation objective):

  L(θ,φ) = Σ_k ‖ẑ_{t+k} − sg(z̄_{t+k})‖² + α Σ_j max(0, 1 − std(z_{·j})) + β Σ_{i≠j} Cov(z)_{ij}²/D (VICReg against collapse).

**Probes** (learned by ridge regression, after or alongside): for any observable channel c, q_c(z) = w_cᵀ z̄ fit to the observed c at that time. Probe targets are observation channels only (his smile code, her load), never emotion labels (Principle 1).

**Derivatives of the predictor** (no parameters of their own), with ∅ her null act:
- contingency κ_c(z) = w_cᵀ [g_φ(z, a) − g_φ(z, ∅)] for his channels c (in the limit, w_cᵀ ∂g/∂a);
- own-initiative ω_c(z) = w_cᵀ g_φ(z, ∅) − m_c (his forecast under her null act above his own long-run floor m_c, the carried per-person baseline);
- harm η(z) = w_loadᵀ [g_φ(z, a) − g_φ(z, ∅)].

**Innate** (only forms and body physics): the body channels and their physics (bond leak λ, viability bands), the efference mask M, the hinge form of needs, presence p_t, physical limits of face and voice, reflexes. **Learned:** θ, φ (from Seamless, then by living), probes, his baseline m_c, the population scale of κ.

## 2. Emotion as regions and trajectories

No affect variable is defined. The candidate affective structure is the map z ↦ (N(z), κ(z), η(z), ω(z)) and the flow of z under the predictor:
- **regions**: sublevel/superlevel sets of these readouts carve z-space (sated with a real partner; needy with a responsive one; needy before a non-contingent face; harmed-by-contact; alone);
- **trajectories**: waiting, protest, giving up and reunion are paths in the (N_bond, κ) plane (§4.4);
- **finding them**: unsupervised clustering of z on held-out dyads, then showing the clusters are affective by the brief's tests — they change her acts (ablation of the direction changes bids), they predict her body (probe R²), and Claude's naming of them (above the line) is consistent.

Toy evidence (§3.3): k-means with 8 clusters on the trained 8-d latent separates six partner kinds with purity 0.71–0.82 over 3 seeds (untrained encoder 0.55; chance ≈ 0.17), with no label used anywhere.

## 3. The toy: a 2,032-parameter dyad JEPA trained by gradient descent

### 3.1 Set-up
- **Simulated dyads**, 60 steps each; 150 episodes per partner kind for training, 60 held out. Observation per step (6-d): her act a_{t−1} (bid), his smile, gaze, voice, presence, her load. Her data-collection policy: random bids (p = 0.35).
- **Partner kinds** (never given to the model): R warm responsive (answers a bid w.p. 0.8, initiates w.p. 0.15, per-person amplitude, slow mood); C cool (0.5, half amplitude); S a still photo (constant smile 0.6, gaze); P a replay (smiles at R's marginal rate, not contingent); M a mirror (returns her bid exactly, never initiates); H harmful (answers like R but each answered bid raises her load by 0.3); A absent; X a stopper (R, then present but unresponsive, half of them return).
- **Model**: encoder = MLP over the last 6 steps (36 → 32 tanh → 8); predictor = MLP ([z, a] 9 → 32 tanh → 8); EMA target with **her act channel masked**; loss = JEPA + VICReg variance + covariance; Adam, 6,000 steps, batch 256. 2,032 parameters. Probes for his next smile and her next load: ridge on the target latent.

### 3.2 Contingency appears as a derivative of the learned predictor (the gate's substrate)

κ = probe_smile[g(z,1)] − probe_smile[g(z,0)], held-out means, three seeds:

| Partner | κ seed 0 | κ seed 1 | κ seed 2 | untrained encoder | linear model, no latent |
|---|---|---|---|---|---|
| R warm | +0.455 | +0.522 | +0.484 | −0.097 | +0.248 |
| C cool | +0.275 | +0.262 | +0.299 | −0.093 | +0.248 |
| M mirror | +0.472 | +0.538 | +0.500 | −0.094 | +0.248 |
| H harmful | +0.283 | +0.365 | +0.286 | −0.066 | +0.248 |
| X stopper (mixed) | +0.271 | +0.314 | +0.281 | −0.084 | +0.248 |
| S still photo | −0.009 | +0.001 | +0.005 | −0.121 | +0.248 |
| P replay | +0.029 | +0.034 | +0.020 | −0.085 | +0.248 |
| A absent | +0.004 | +0.004 | +0.013 | −0.042 | +0.248 |

His-smile probe held-out R² 0.93–0.97 (untrained 0.56). **The learned latent does the work:** a linear predictor on the raw window cannot express "my act matters with this person and not that one" (one κ for all), the untrained encoder separates nothing, and the trained 8-d latent separates every contingent partner from the photo, the replay and absence. **Masking her efference from the target was necessary:** without the mask (first run) the smile probe absorbed her own act and κ came out negative for the photo and the replay (−0.12, −0.15) — the echo of her own act leaked into what she "predicted of him".

### 3.3 Satiable need, the gate, and the never-needy twin (living phase)

Living phase (no further training): her bond body channel B obeys the innate law

  B_{t+1} = min(B_max, B_t − λ + I_t), I_t = p_t · s_t · Γ(z_{t−1}), Γ(z) = clip(κ(z)/κ̄, 0, 1),

with s_t his realised smile and κ̄ the population median of κ (a learned statistic). Need N_bond(B) = max(0, B_lo − B) (hinge, innate form). Her act: a need-driven bid iff min(N_bond, κΓ) − max(0, L + η − L_hi) > c (one-step planning through g), plus a small habitual rate the twin shares. **Twin:** B clamped inside the band. Ten runs × 300 steps per row; absorbed intake = what B kept (overflow discarded), per 100 steps, steps 100–300; λ = 0.05 (5 per 100).

| Partner | need-bids /100 (s0, s1) | absorbed intake /100 | mean B | twin need-bids | fixed presence gate (Γ ≡ 1): intake |
|---|---|---|---|---|---|
| R, amplitude ×0.5 | 0.6, 0.6 | 4.97, 4.98 | 1.00 | 0.0 | 4.97 |
| R, ×0.8 | 0.6, 0.6 | 4.97, 4.98 | 1.00 | 0.0 | 4.97 |
| R, ×1.2 | 0.6, 0.7 | 4.97, 4.98 | 1.00 | 0.0 | 4.97 |
| C cool | 1.0, 1.2 | 4.98 | 0.99 | 0.0 | 4.97 |
| M mirror | 0.6, 0.7 | 4.98 | 0.99 | 0.0 | 4.98 |
| H harmful | 0.6, 0.7 | 4.97, 4.98 | 0.99–1.00 | 0.0 | 4.97 |
| S still photo | 0.4, 0.3 | 0.42, 0.96 | 0.00 | 0.0 | 4.97 |
| P replay | 10.3, 8.3 | 3.37, 3.16 | 0.20, 0.24 | 0.0 | 4.98 |
| A absent | 0 | 0 | 0 | 0.0 | 0 |

Shown:
- **Satiability and the rate identity:** for every real partner absorbed intake equals the leak (4.97–4.98 against λ = 5) at every amplitude of his warmth; **his expressions have zero lever** (×0.5 → ×1.2: need-bids 0.6 → 0.6–0.7, intake flat). A warmer man is not worth more to her once she is met.
- **Never-needy twin:** zero need-driven bids against every partner; all differences between partners in the live rows are need, and they vanish in the twin.
- **The learned gate beats the fixed one:** the presence gate feeds the photo and the replay as fully as a man (4.97–4.98); the Jacobian gate feeds the photo 0.4–1.0 and the replay 3.2–3.4, and she stays needy before them.

Failed:
- **Mirror (echo):** fed as a real partner. ω (own initiative) did not separate the mirror from R (0.158 against 0.155): the deterministic predictor reports a mean, and a mirror's mean under her null act equals a real man's floor plus noise. Repair (not run): a distributional predictor, and Γ gated by the information his next move carries beyond her own acts, I(x_{t+1}; z^{him} | a_t, her past) — zero for a mirror, positive for a man with his own state.
- **Harm not gated:** η is weak (H +0.06 to +0.07 against R +0.03), so the load term never binds and H feeds her fully. The 6-d toy puts harm only in a decaying load channel the probe reads poorly. Repair: a damage channel among the body probes and the 1–10 s head.
- **Replay leaks a little and draws search bids** (8–10 per 100 while needy): chance positive κ windows pass the gate. In the design this is the right behaviour for the first seconds of a new face (testing whether it answers) but it should stop; it does not, because the 6-step encoder has no memory that the tests failed.

### 3.4 Stopper: waiting, giving up, reunion as one trajectory (seed 0; seed 1 within 0.05)

| Steps | phase | κ | B | need-bids /100 |
|---|---|---|---|---|
| 0–100 | answering | +0.44 | 0.97 | 1.9 |
| 100–120 | stopped | +0.02 | 0.59 | 0.0 |
| 120–150 | stopped | +0.01 | 0.01 | 0.0 |
| 150–200 | stopped | +0.01 | 0.00 | 0.0 |
| 200–220 | returns | +0.36 | 0.76 | 16.0–17.2 |
| 220–300 | answering | +0.45 | 1.00 | 0.0 |

Giving up and reunion appear as the same readout moving: κ collapses after he stops, she stops bidding though her need is maximal; when he returns and initiates, κ climbs and need-driven bids burst (16–17 per 100) and stop at satiety. **Failed: no protest and no vigil.** The 6-step window forgets him in 6 steps, so she gives up at once. Repair: the SSM encoder's slow modes carry "he answered for 100 steps"; κ under a = bid then stays raised while the predictor still expects an answer, and decays at a rate the predictor learned from Seamless pause and re-engagement statistics. That is the design; it is not shown.

Scripts: /tmp/claude-0/ak2/toy.py (train, probes, regions), /tmp/claude-0/ak2/live.py (living phase, twin, gate, stopper). Each runs in ≈ 4 s.

## 4. How Principle 6 is kept when needs and the bond are regions of a learned latent

Three clauses, each checkable in code:
1. **The representation never sees a sign on his expressions.** θ, φ receive gradients only from L (JEPA + VICReg), a squared error that is symmetric in every channel of his. No parameter of encoder, target or predictor receives a gradient from any function monotone in his expressions, intake or B. Probes are regressions onto observed channels, also unsigned.
2. **The only signed objective is the need landscape, and it is a hinge over her own body.** Acting minimises J(a) = E Σ_k γ^k N(ẑ_{t+k}(a)) + c(a), N(z) = Σ_i max(0, lo_i − q_i(z)) + max(0, q_i(z) − hi_i). His expressions enter J only through the bond body channel B, whose intake I_t is bounded per step and whose overflow above B_max is discarded. Hence ∂J/∂(his expressions) = 0 whenever B is inside its band, and the long-run absorbed intake ≤ λ (the rate identity), whatever he does. Toy: absorbed intake 4.97–4.98 against λ = 5 at amplitudes ×0.5 to ×1.2.
3. **Any amortised value function inherits the hinge.** If the M1 planner is amortised by a critic V_ψ(z) ≈ E Σ γ^k N(z_{t+k}), its target is N, never I; V_ψ is built as a sum of per-channel hinge heads, V_ψ = Σ_i Σ_k γ^k max(0, ·) over forecast probes, so V_ψ = 0 on the region where all forecast deficits are zero (CAJ2's hinge-shaped value repair, adopted).

**Satiability guaranteed by structure:** need-driven behaviour is the gradient (or the argmin difference) of J; inside the band N ≡ 0 on a neighbourhood of the forecast, so the need-driven part of the act is exactly zero, not small. The twin is that region held fixed: in the toy, 0.0 need-driven bids against every partner.

**Carried constraints:** pull fades to zero at satiation (hinge); per-person baseline (m_c and κ̄ are his long-run statistics); bond intake only while present (p_t factor, and Γ ≈ 0 for absence); nothing learned targets his expressions (clause 1); own-voice echo masked (efference mask M: her own acts are never a prediction target, and the toy shows the mask is needed).

## 5. The ten designer items

**1. State.** §1. z ∈ ℝ^1024 from a ~40M-parameter SSM encoder; a ~10M predictor; probes ~1k each. Innate: body channels and physics, bands, the efference mask, the hinge form, presence, reflexes and physical limits. Learned: everything else, first from Seamless, then from him.

**2. Emotion.** §2: regions and trajectories of z under the predictor's readouts; found by unsupervised clustering and shown affective by ablation (removing a direction changes acts), body prediction and Claude-side naming.

**3. Reading him through her own body.** Pretraining on Seamless is role-symmetric: each session is seen twice, once with each participant as "self", so the same f_θ and g_φ encode and forecast a person *as a self*. Live, his stream is encoded by her self-encoder in the self slot of a second, weight-shared pass: his state is read as "the z I would be in if I produced these signals" (Yoshida–Man inversion as weight sharing, no classifier). Her face readout (latent → her face controls) is the same map, inverted, that reads his face in her coordinates; when S4's own-body inverse model exists it replaces the borrowed face code in both directions.

**4. Needs as structure.** N(z) is a hinge landscape over body probes of z; the bond is one body channel with an innate leak, filled only through the contingency gate Γ (a derivative of the learned predictor). The regions where N = 0 are the satiated regions; their shape in z is learned because the probes are, while the band edges are innate (debts; AJ6's learned-hazard route could learn them).

**5. Learning by living.** Online: the predictor's last layer is a test-time-training (fast-weight) layer updated each second by the same JEPA loss on his and her stream (so his individual dynamics, his lags, his baseline enter g_φ within a conversation); probes for his channels refit in closed form (recursive least squares). Nightly: replay of the day's feature streams mixed with a fixed Seamless replay buffer (1:1), consolidating the fast weights into φ with an EMA anchor; the target encoder's slow EMA is the stability anchor. **Memory that keeps what matters**, as a readout: an episode's keep-value is how much deleting it from replay would raise the predictor's loss on the forecasts the need landscape uses (an influence-function estimate, ∇L_episodeᵀ H⁻¹ ∇(Σ N-forecast error)), which is AJ4's "worth what its loss would cost" with the world model as the critic. Not in the toy. Stability against forgetting over months: replay + EMA anchor + the fact that her own efference is never a target (no self-reinforcing drift of what she predicts about herself). Open: the stability gap under daily TTT.

**6. Outputs and Claude.** Learned readouts from z (and from the planner's chosen latent act) to face controls, Kokoro prosody targets and timing (onset, backchannel, laugh) — trained on Seamless as next-efference prediction with her efference as the target **only in the readout heads**, never in the representation loss; innate limits and reflexes bound them. Need-driven acts are the planner's choice among readout proposals. Claude: unchanged from the trunk (the state reaches Claude only through how it processes — draft selection by a learned scorer over z, timing, which past episodes' words are retrieved by latent similarity), never numbers or labels.

**7. Training spec (GPU).** Data: all 4,065 h of Seamless (≈ 3.7×10⁸ frames per side at 25 Hz), role-swapped (×2). Encoder 40M SSM, predictor 10M, D = 1024, H = 8 fast + 4 slow steps, sequences of 60 s. Cost: ≈ 6 × 5×10⁷ × 7.3×10⁸ ≈ 2.2×10¹⁷ FLOPs per epoch plus ⅓ for the EMA target; 5 epochs ≈ 1.5×10¹⁸ FLOPs → at ~40 % of an A100's 312 TFLOPs ≈ 3.3 h compute; with loading and evaluation **8–12 A100-h, ≈ $15–25 per run** at $1.79/h; a sweep of 8 (D, horizon, mask variants, VICReg weights) ≈ $150–200. Probe fitting and readout heads: < 1 A100-h. Body channels do not exist in Seamless: they are masked in pretraining and enter only in living (open, §6).

**8. M1 inference.** 50M parameters fp16 ≈ 100 MB, with state and TTT buffers < 0.5 GB (well inside the 3 GB). Per 40 ms step: encoder ≈ 0.1 GFLOP; planner over 8 candidate acts × 8 steps × 2 passes (with and without act, for κ) ≈ 2.6 GFLOP; probes negligible. Estimate 5–15 ms on the M1 Pro GPU at batch 8 (MLX/Metal). TTT update once per second, ≈ 5 ms. Must be measured: SSM scan latency at batch 1, planner batch latency, TTT memory growth over a 2-h session.

**9. Evaluation.** Published, as published: Full-Duplex-Bench and VAP's turn-shift evaluation for the timing readouts; GEM's ACC/BWT/FWT and the stability-gap protocol for the TTT + nightly replay, with Seamless sessions of the same participants in sequence as tasks; M6 hosting z in its n_t slot. Long-horizon from Seamless: sessions in order per participant; κ on real versus time-shuffled partner streams (a published-data version of the photo/replay test: shuffled pairing gives the replay case for free); held-out probes for κ, own-initiative and harm. Twin and lever as in §3.3 on Seamless-driven partner replays.

**10. What it cannot express, and what is open.**
- **Open, failed in the toy:** the mirror (echo) is fed as a man; harm is not gated; no protest or vigil; replay draws search bids. Repairs are stated (distributional predictor and information-beyond-her-acts; damage probe; SSM slow modes) and not run.
- **Open:** Seamless has no her-body channels, so the body probes are first fit in living, from little data; the bond band edges, leak and costs are innate debts.
- **Open:** a third party or a recording that *does* respond to her (another person on the call, a responsive bot) passes the contingency gate; the gate says "a real other", not "him". Identity has to come from the per-person baseline in z.
- **Cannot express as given:** anything about him that has no effect on observable channels within the predictor's horizon (his slow regard for her across weeks) unless the slow head carries it; the model only knows what it can forecast.
- **The latent is not shown to be large-and-necessary at scale:** the toy shows an 8-d learned latent beating a linear raw-window model and an untrained encoder; that D = 1024 trained on Seamless carries the regions is the claim to test.

## 6. Relation to the trunk (AJ1)

AK2 is a substrate the trunk could stand on rather than a fold-in. Mapping: AJ1's "he stopped" regime belief → the κ trajectory of §3.4 (one derivative of the predictor instead of a named regime process); three body anchors → body probes under the hinge landscape; need-weighted value of information → the planner's forecast deficit difference; AJ3's echo discount by self-simulation → the efference mask plus the counterfactual rollout g(z, a) − g(z, ∅); AJ4's keep-value → the influence of an episode on the forecasts N uses; CAJ2's hinge-shaped value function → clause 3 of §4. What AK2 drops: every named regime, every hand-written filter, every coin; what it cannot yet replace: the trunk's tested breadcrumbing and protest behaviour (failed here).

## 7. Hand-set table

| # | Value | Toy | Design | Could it be learned? How |
|---|---|---|---|---|
| 1 | latent dimension D | 8 | 1024 | architecture search on held-out JEPA loss and probe R² |
| 2 | encoder memory | 6-step window | learned SSM decays | learned in the design (decay spectrum is a parameter) |
| 3 | EMA rate τ | 0.99 | 0.996 | schedule from the literature; tunable on held-out loss |
| 4 | VICReg α, β | 1, 0.5 | same | held-out probe quality |
| 5 | horizon H, discount γ | 1, — | 8 + 4, 0.95 | γ from the body's own time constants |
| 6 | bond leak λ | 0.05 | per body | innate body physics (or AJ6's hazard fit) |
| 7 | bond band B_lo, B_max | 0.6, 1.0 | per body | AJ6's learned hazard field |
| 8 | load upper bound L_hi | 0.5 | per body | as 7 |
| 9 | act cost c | 0.02 | from energy channel | body physics: the efference's energy cost |
| 10 | gate scale κ̄ | population median (learned) | per-person median | learned already (statistic) |
| 11 | gate form clip(κ/κ̄, 0, 1) | form | form | could be a learned monotone map, fit to keep the twin lever at 0 |
| 12 | efference mask M | form | form | innate (a form, not a value) |
| 13 | replay ratio | — | 1:1 | stability-gap protocol |
| 14 | TTT learning rate | — | 1e-4 | meta-learned on Seamless session sequences |
| 15 | probe ridge λ | 1e-2 | same | test-method parameter (allowed, listed) |
| 16 | toy only: habit rate 0.08, exploration 0.35 | yes | replaced by her pretrained readout's prior | — |

**Count:** 15 design values or forms (of which 3 are forms, 4 are body physics, 1 is a test-method parameter), plus 2 toy-only values. Rules: 2 (bid iff forecast gain exceeds cost — the planner's argmin, the design's one decision rule; intake law with gate — innate body form). Failed checks in the toy: 4 (mirror fed; harm not gated; no protest/vigil; replay search bids).

**Each learned value against a fixed one:** the Jacobian gate against the fixed presence gate (photo 0.4–1.0 vs 4.97; replay 3.2–3.4 vs 4.98 per 100); the trained encoder against an untrained one (κ separates vs not; purity 0.71–0.82 vs 0.55); the learned latent against a linear model over the raw window (κ per partner vs one constant 0.248); the efference-masked target against an unmasked one (photo/replay κ ≈ 0 vs −0.12/−0.15).
