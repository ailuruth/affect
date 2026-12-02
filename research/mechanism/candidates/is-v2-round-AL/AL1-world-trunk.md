# AL1. The world-model trunk: AK2's learned predictor is the state; AK1's behaviours are probes, objectives and the acting rule on it

Designer AL1, round AL (trunk). Parents: AK2-world-model.md, AK1-one-trunk.md. Critics answered: CAK1, CAK2, CAK3 on AK1 and AK2. No other round-AL design file was opened. Figures tagged **[al1]** come from numpy toys in /tmp/claude-0/al1/ (world.py, gru.py, train.py, evalp.py, live.py). The world and its constants are mine. Nothing has been trained on Seamless.

**Result first.** The toy was built so that the decision quantity (does a bid now get *his own* answer?) depends on a hidden Markov regime, a per-person answer lag, a per-person expression baseline and scale that drift, and on whether the partner has a state of his own at all (real, mirror, replay). I trained a recurrent world model by gradient descent (3 seeds), using only an unsigned prediction loss on his channels with her efference masked. Its 24-d latent, read by a linear probe, **beats every window statistic and the calibrated linear readout of 52 hand-built multi-timescale traces**. It **does not beat** a ridge-calibrated quadratic readout of the same traces (1,430 features). That readout is within noise of the latent, and ahead of it on the gate. **Every readout, including the latent, half-feeds the mirror.** So the central demand (a toy that only a learned latent can pass) is **not met**. §3 gives the numbers and says why, and §3.5 names the next toy.

---

## 0. The merge in one paragraph

The state is AK2's predictor: z_t = f_θ(z_{t−1}, o_t), an SSM encoder over the joint stream, with ẑ_{t+k} = g_φ(z_t, a_{t:t+k−1}) trained by JEPA against an EMA target from which **her efference is masked**. AK1's latent of him, h, is not a second network. It is **g's slow head**: its targets P_H (his act rate over H) and A_H (his answers per bid over H) are probes of z. Every AK1 behaviour becomes one of three kinds of object:
- a **probe or derivative** of g: the gate, the echo discount, the regime directions, his baseline, harm;
- an **objective** on g: the dwell head, the dispersion head, the invariance augmentation;
- the **acting rule**: one planner that minimises the hinge landscape J over forecasts, amortised by AK1's hinge critic V_φ, with the band cost outside the network.

No behaviour has its own rule. The list follows.

| AK1 behaviour | In AL1 it is | Kind |
|---|---|---|
| gate (real other) | Γ = learned monotone map of the **own-state contingency** κ° (§1.3), per-person scaled | derivative of g + learned head |
| giving up only on evidence | the planner's value of a bid falls as g's slow head forecasts A_H → floor; no give-up rule | acting rule over probe |
| keeping a depressed man | dwell head (completed low stretches end) on g's slow modes; expression enters as change from his own baseline | objective on g |
| waiting / vigil | κ under "bid" stays raised while g's slow modes still forecast an answer | derivative along a trajectory |
| protest | need gradient through a κ that has not yet decayed: the planner bids more when D′ > 0 and the forecast still pays | acting rule |
| reunion | κ climbs again when he initiates; bids burst and stop at satiety | same readouts |
| echo discount | efference mask (target) + echo sham (κ° removes what her own act explains) | form + derivative |
| memory keep-value | influence of an episode on the forecasts N uses (AK2 §5), computed with V_φ and slot dropout (AK1 §1.6) | derivative of the critic |
| effect horizon | H = 1/λ̂_d, refined by held-out fit; intake credited in escrow (§1.4) | derived + learned |
| one coin | a random share of her bids displaced (AK1 §1.3); also keeps κ identifiable when she is needy (CAK1 O1 on AK2) | form, share learned |

---

## 1. The trunk

### 1.1 State, loss and probes
These are as AK2 §1, with four changes:
- **Two heads.** A fast head (≈0.3 s) and a slow head (1 s – 10 min, event time, as CAK2 asks for AK1). The slow head is AK1's h.
- **Inputs relative to his own baseline (CAK1 O1 on AK1).** His expression channels enter the encoder twice: raw, and normalised by a per-person running mean and scale. That mean and scale are carried in z's slowest modes and estimated by the encoder itself; they are not a hand filter. Pretraining adds an **invariance augmentation**: a random per-person offset and gain applied to his expression for a whole session. The loss then asks that the slow head's forecasts (A_H, P_H, the dwell head) be unchanged by it. Expression can still enter as *change from his normal*, but a reserved man and a masked depressive are not read off his level.
- **Dwell head (CAK2 O2 on AK1).** On completed stretches (Seamless pauses and re-engagements, plus the population corpus row 18), the head predicts the time until his answer rate returns above its own floor. "He is low and will come back" is then supervised by prediction, not left to chance.
- **Dispersion head (CAK1 O3 on AK1).** A distributional output for the slow forecasts: a mixture density over A_H. V_φ prices forecast variance as risk, because the hinge is convex in the forecast deficit. A man who manufactures unpredictability is therefore worth less per expected answer, and he cannot re-buy a vigil.

Probe targets stay observation channels (Principle 1). "P(he stopped)" and similar remain post-hoc probes for evaluation and for Claude's memory selection. The mind never acts on them.

### 1.2 Needs, acting and Principle 6
- **Needs.** N(z) = Σ_i max(0, lo_i − q_i(z)) + max(0, q_i(z) − hi_i) over body probes. This is AK2's hinge.
- **Acting.** The act minimises J(a) = E Σ_k γ^k N(ẑ_{t+k}(a)) + c(a). This is amortised by V_φ = Σ_j w_j Σ_k Γ^k dz(b̂_{j,t+k}), with dz applied **outside** the network (AK1 §1.7). CAK2 measured that a smooth fit leaks a gradient of 0.021 in band and the hinge leaks 0. A build test asserts ∂V/∂z = 0 on in-band forecasts.
- **Kept from AK2 §4, word for word:**
  - θ and φ receive only the unsigned squared error, symmetric in his channels;
  - the only signed objective is the hinge over her body;
  - intake is bounded per step, and overflow above B_max is discarded.

  So ∂J/∂(his expressions) = 0 while every forecast stays in band, and long-run absorbed intake ≤ λ.
- **The cost c(a)** is the efference's energy cost read from her energy anchor (AK1 row 17), not a constant. This removes the 0.15 reference that CAK2 and CAK3 showed decided AK1's headline.

### 1.3 Repairs to AK2's failures

**Harm is gated (CAK2 O3 on AK2): one currency.** Bond intake is the forecast reduction of her **whole** band cost caused by his act, credited only while present:

ι_t = p_t · (r^act_t + r^state_t) · [ℓ(ẑ_{t+H} | his act observed) − ℓ(ẑ_{t+H} | his act replaced by his null)]₋ ,

where ℓ = Σ_i dz_i over all body probes, and [x]₋ = max(0, −x). This is AK1's [Δℓ̂_H]₊ taken inside g. His act is counterfactually removed in g's target-side input; g is the same predictor, queried with his channel nulled.
- A harmful man raises her load forecast by the same Jacobian that his smile lowers her bond deficit by, so he nets out with no added rule.
- AK2 fed H fully because harm entered only the bid rule. Here harm enters intake.
- His smile appears in ι only through what it predicts for her body. That is the reason the lever on his expressivity vanishes once she is in band.

**The mirror is not fed: own-state contingency κ°.** The real contingency is the part of his forecast that her act changes **and** that is not a copy of her act:

κ°(z) = E_a[ D( p_g(x^H_{t+1:t+k} | z, a) ‖ p_g(x^H | z, ∅) ) ] − D_echo(z),

where D_echo is the same divergence computed against an **echo sham**: her own act returned to her at his learned lag, pushed through the same predictor (CAK3 repair 2 on AK2).
- For a mirror, the act-conditioned forecast equals the echo sham, so κ° ≈ 0.
- For a man with a state of his own, the forecast carries variance her acts do not explain, and κ° > 0.

The predictor must be distributional for this; it is a mixture-density head on g.
- **Not shown.** §3.4 shows the mean-based κ fails the mirror in exactly the way AK2 and CAK3 found. The κ° form was not trained in the toy.

**Contingency scaled per person (CAK1 O1 on AK2).**
- κ° is an information quantity in nats, so it does not live in his smile units.
- Γ = m_ψ(κ° / κ̄°_p), where κ̄°_p is his own running median (in θ_D).
- m_ψ is a learned monotone map, fitted so that the twin lever stays 0 (AK2 row 11).
- The coin keeps "her act" and "her null act" exchangeable when she is anxious. This removes CAK1's anxious-spiral cliff, where κ collapses because she bids every step. That claim is argued, not run.

**Protest and vigil (CAK1 O3, CAK2 O5 on AK2).** g's slow modes and slow head replace the 6-step window.
- After 100 answered steps, the slow head still forecasts A_H well above the floor, so κ under "bid" stays raised.
- With D′ > 0, the planner's value of a bid is still positive. Need-driven bids therefore *rise* when he stops: that is protest, the need gradient through an expectation not yet updated.
- Then A_H's forecast decays at the rate g learned from Seamless pause and re-engagement statistics. When the forecast value of a bid falls below c(a), bids fall: that is giving up.
- AK1's toy showed this trajectory with an SSM latent (7.7 → 16.6 need bids, give-up at a median of 202 steps). This trunk inherits that test.
- **Not re-run here.** The al1 toy has no stopper (§3.6).

**Replay search bids (AK2).** The slow modes remember that tests of this face failed. κ° then decays for a replay and does not re-arm. Bids toward a new face are worth something for the first seconds and are not repeated.
- In the al1 living toy a replay still draws 6.5 need bids per 100 steps under the latent gate and 15.2 under the quadratic one (§3.3). This is open.

### 1.4 Repairs to AK1's open items

**Timed breadcrumbing and the vigil.**
- CAK2 retrained AK1 and found timed-against-random vigil ratios of 0.67–1.18 across five models, which is noise around 1.
- AL1 states the requirement as a **renewal test** instead of a ratio: a breadcrumber who re-times after each give-up must get a shorter second vigil than the first.
- Two mechanisms carry it:
  - the dispersion head: forecast variance raises the hinge cost of waiting on him;
  - the slow modes carry the first vigil, so the second forecast starts lower.
- The vigil's energy cost goes into her energy anchor, so a long vigil has a forecast cost in J.
- **Not run.** It stays an open check.

**The seeker's first contact (18 % under-credit).** Escrow: ι is credited provisionally at the population prior over what follows. It is re-scored at the nightly re-attribution once what followed has been seen (CAK1 O4, CAK2 O3).

**His expression read against his own baseline.** See §1.1 (inputs and invariance).
- The test is CAK1's four rows: a flat breadcrumber is given up; a masked depressive is kept; a reserved man is fed like an expressive one.
- In the al1 living toy, the reserved (×0.2) and expressive (×2) partners are fed alike: 1.82 against 1.60 per 100 (latent gate) and 1.78 against 1.88 (quadratic gate). The level is not the lever. The flat-breadcrumber and masked-depressive rows were not run.

**Care, the ledger and the exact filter.** These stay AK1 §1.5. g's slow head supplies the pending-count filter's latency law. Not run.

**Recall.** As AK1: recall does not fill the bond. CAK1's leak-slowing variant (O2) is carried as the open operator question it already is, and AL1 does not adopt it.

---

## 2. Emotion as regions and trajectories
As AK2 §2. Regions are sublevel sets of (N, κ°, harm, dispersion) over z. Trajectories are paths in the (N_bond, κ°, A_H) space: waiting, protest, giving up, reunion.
- CAK1 O5 asks for her states, not partners, so the test is to cluster *her* trajectories within one partner across need levels.
- Not run in al1.

---

## 3. The toy [al1]: built for a learned latent to be needed, and the honest outcome

### 3.1 World (world.py)
Episodes of 160 steps. Channels per step: her bid a, his answer/backchannel event r, his expression e (in *his* units), his gaze g.

**Partners:**
- **REAL, 60 %:**
  - hidden engaged regime m (Markov; mean dwell 60 steps on, 30 off);
  - answers a bid at a per-person lag of 1–3 with probability 0.75 when on and 0.08 when off; initiates at 0.04 or 0.01;
  - e = o + drift + s·(0.8m + r) + noise, where o ~ N(0, 1), s ∈ [0.2, 2] log-uniform, and the drift is a random walk (non-stationary);
  - gaze is on with probability 0.75 when engaged and 0.45 when not.
- **MIRROR, 20 %:** echoes her bid at a per-person lag with probability 0.9, never initiates, and borrows a real man's slow mood for its expression and gaze, so its level is not flat.
- **REPLAY, 20 %:** a real man's stream recorded against a *different* bid stream of hers.

**Decision quantity:** G* = P(his own answer | she bids now). It equals 0.75 or 0.08 by regime for REAL, and 0 for the mirror and the replay.

The quantity is hidden in every window. It needs four things integrated:
- the regime: gaze, and expression relative to his own drifting baseline, at about 30–60 steps;
- the lag: answer-after-bid structure at lags 1–3;
- whether the answers are an echo: the absence of initiative, and the near-determinism of answers;
- whether they are contingent on *her* bids: the replay.

### 3.2 Readouts compared
Every readout is fitted on the same 500 training episodes. All use ridge with λ chosen on a validation split and a decision threshold learned on train, and all are tested on 250 held-out episodes. Each readout gets the same supervision (G*, and REAL vs not) for its probe. This tests what the representation *carries*, with calibration learned on both sides, as CAK3 asked.

| Readout | What it is |
|---|---|
| B1 | best window contingency statistic (answer rate after her bids − otherwise, over W ∈ {10…150}) with a calibrated quadratic link |
| B2 | linear readout of 52 hand-built traces: 12 elementary features at τ = 3, 10, 30, 100. The features are a, r, e, g, e², r·a lagged 1–3, r without a preceding bid (initiative), e·g, no-bid, g·r, plus his expression z-scored against his own running baseline at two windows |
| B3 | quadratic readout of the same 52 traces (1,430 features) |
| L | the 24-d GRU world model's state h_t, linear probe (25 weights). Trained by BPTT, Adam, 3,000 steps, 3 seeds, on raw (a, r, e, g) only. Loss: predict his r_{t+1..t+4}, e_{t+1}, g_{t+1} from h_t and her next three acts; her act never a target |
| L0 | the same GRU, untrained |

### 3.3 Results (3 evaluation seeds × 3 trained models) [al1 evalp.py]

| Readout | R² for G* | gate AUC (real vs mirror/replay) | bid-worth accuracy (G* > 0.4) | Ĝ on mirror (true 0) | Ĝ on replay (true 0) |
|---|---|---|---|---|---|
| B1 best window (W = 150) | 0.10–0.12 | 0.79–0.85 | 0.65–0.67 | 0.32–0.34 | 0.15–0.19 |
| B2 linear, 52 traces | 0.23–0.30 | 0.75–0.83 | 0.72–0.76 | 0.27–0.34 | 0.15–0.20 |
| **B3 quadratic, 1,430 features** | **0.32–0.41** | **0.86–0.93** | **0.79–0.82** | 0.18–0.27 | 0.08–0.14 |
| **L learned latent, 24-d** | **0.30–0.39** | 0.82–0.89 | 0.77–0.80 | 0.29–0.35 | 0.12–0.16 |
| L0 untrained GRU | 0.09–0.12 | 0.55–0.59 | 0.64–0.67 | 0.32–0.34 | 0.29–0.32 |

Per evaluation seed (the range over the 3 trained models), against B3:
- **R²:** 0.35–0.39 against 0.41; 0.34–0.35 against 0.35; 0.30–0.35 against 0.32.
- **Gate AUC:** 0.84–0.89 against 0.93; 0.82–0.85 against 0.86; 0.82–0.89 against 0.89.

**Reading:**
- **What training did.** Training by prediction alone made the latent carry the hidden regime. R² is 0.30–0.39 against 0.09–0.12 untrained. Engaged against off reads 0.46–0.48 against 0.20–0.24; the truth is 0.75 against 0.08 once the probe's shrinkage is allowed for.
- **What it beats.** The latent beats every window statistic by about 3× in R², and beats the calibrated linear readout of 52 hand-built traces in every seed and model. The best margin is +0.13 R² and +0.10 AUC.
- **Where it ties or loses.** It ties or loses to the quadratic readout of those traces. B3 is ahead on the gate in every seed. On R² it is ahead in seed 0 and within noise elsewhere.
- **The mirror.** No readout, latent included, drives Ĝ on the mirror near 0. All give it 0.18–0.35, about 40–75 % of a real man's mean estimate.
- **Verdict.** The demand "only a learned latent can pass" is **not met** by this toy.

**Living phase [al1 live.py, seed-0 model, 8 runs per row, 4 twin runs].**
- Bond leak 0.02 per step (2.00 per 100), band 0.6, cap 1. Intake per his answer event is 0.15 × gate; the gate is clip(Ĝ/0.75, 0, 1).
- Need bid: if N > 0 and the gate's forecast value exceeds the cost, she bids with probability 0.6. There is also a habit rate of 0.05, which the twin shares.
- These are toy constants, listed in §6.

| Partner | latent gate: absorbed intake /100 | need bids /100 | quadratic gate: intake /100 | need bids /100 | twin need bids (both) |
|---|---|---|---|---|---|
| real | 1.71 | 40.4 | 1.90 | 34.3 | 0.0 |
| real, reserved ×0.2 | 1.82 | 28.5 | 1.78 | 38.2 | 0.0 |
| real, expressive ×2 | 1.60 | 26.9 | 1.88 | 30.7 | 0.0 |
| mirror | **1.08** | 25.2 | **1.18** | 23.0 | 0.0 |
| replay | 0.42 | 6.5 | 0.65 | 15.2 | 0.0 |

**What the living phase shows:**
- **Never-needy twin.** Zero need-driven bids against every partner, under both gates. The need term is multiplied by D′ = 0.
- **No lever on his expressivity.** Intake does not rise with his expressivity (×0.2 → ×2: 1.82 → 1.60 under the latent gate, 1.78 → 1.88 under the quadratic). This holds even below satiety: supply is the limit, because real partners are off about a third of the time. CAK2 objected that AK2's toy tested the clip, not the mind. Here the baseline does not fill her (mean B 0.39–0.55 < band 0.6), so this row is not at the cap.
- **Failed: the mirror is fed about 60 % of a real man under both gates. The replay still feeds 0.42–0.65 and draws search bids.**

### 3.4 Label-free derivative of the learned predictor
κ = Σ forecast r under (bid, 0, 0) − under (0, 0, 0), held-out means, 3 models × 3 evaluation seeds:

| | real (on / off) | mirror | replay |
|---|---|---|---|
| κ | 0.46–0.53 (0.59–0.64 / 0.22–0.28) | **0.77–0.82** | 0.06–0.12 |

- The predictor learned contingency, the regime dependence of contingency, and the replay's lack of it, with no label.
- It scores the mirror highest. This confirms AK2's and CAK3's finding: a mean derivative rewards an echo. Hence κ° in §1.3, which is the design, not run.

### 3.5 Why the latent did not win, and the toy that should be next
- **Why B3 kept up.** The traces I hand-built already contain the right sufficient statistics: lagged answer-after-bid products, initiative, and expression against his own running baseline. With that world knowledge, the hidden regime's posterior is close to a second-order function of exponential traces, which B3 represents. B3's 1,430 hand features carry my knowledge of the world; the latent got four raw channels. That is a point *about where the knowledge comes from*, not a win.
- **The next toy** needs evidence whose meaning must be *reset or re-keyed* by an earlier inferred event. A filter does this and fixed traces of any polynomial order cannot:
  - **Regime-dependent sign:** the same cue (gaze away) means "thinking about what she said" in one of his regimes and "elsewhere" in another, and the regime is revealed only by a rare event several dwell times back.
  - **Order-dependent resets:** after a switch, all earlier evidence should be discarded. Traces mix it in at their fixed decay.
  - **Content keys (AK4's pathway):** whether his reply depends on *what* she said, not *that* she spoke.
- **The mirror** needs κ° (a distributional head and an echo sham), not a better encoder.
- **Running these against B3** is the first experiment AL1 proposes after Seamless.

### 3.6 Not run
- the stopper, protest and the vigil with the slow head (AK1's test, inherited);
- the renewal test;
- κ°;
- harm in one currency;
- the dwell head;
- the invariance augmentation;
- CAK1's flat-breadcrumber and masked-depressive rows;
- care;
- memory;
- regions of her trajectories.

---

## 4. Learned against fixed

| Learned | Fixed | Result |
|---|---|---|
| trained world-model latent (24-d, raw input) | untrained GRU | R² 0.30–0.39 against 0.09–0.12; gate AUC 0.82–0.89 against 0.55–0.59 [al1] |
| same | best window statistic | R² 0.30–0.39 against 0.10–0.12 [al1] |
| same | calibrated linear readout, 52 hand traces | R² 0.30–0.39 against 0.23–0.30; better in every seed and model [al1] |
| same | calibrated quadratic readout, 1,430 features | **tie or loss**: R² 0.30–0.39 against 0.32–0.41; AUC 0.82–0.89 against 0.86–0.93 [al1] |
| gate from learned readout | none (presence) | replay fed 0.42 against ≈ the real man's 1.7–1.9 under a presence gate (by construction) [al1] |
| hinge outside the network | smooth fit | in-band gradient 0 against 0.021 (CAK2's check, carried) |
| energy-derived bid cost | fixed 0.15 | removes the threshold that decided AK1's headline (argued) |

---

## 5. The ten designer items

**1. State.** z ∈ ℝ^1024, from a ~40 M-parameter SSM encoder with a learned decay spectrum of 40 ms – 10 min. The predictor is ~10 M with a fast and a slow head; the slow head is AK1's h. Distributional heads: the mixture density for κ° and dispersion. Body anchors as probes; AK1's memory slots ℳ with the critic-derived keep-value. Innate: body channels and their physics, bands, the efference mask, the hinge form, presence, reflexes and physical limits.

**2. Emotion.** Regions and trajectories of z under (N, κ°, harm, dispersion, A_H) (§2). They are shown to be affective by ablation (removing a direction changes acts), by body prediction, and by Claude's naming, out of sample.

**3. Reading him through her own body.** Role-symmetric pretraining (AK2 item 3): his stream is encoded by her self-encoder in a weight-shared pass. His expression enters raw and against his own baseline (§1.1). The face readout is the same map inverted; S4's own-body inverse model later replaces the borrowed face code.

**4. Needs as structure.** A hinge landscape over body probes of z; the satiated region is where all forecast deficits are zero. Bond intake is ι in one currency, from the whole band cost (§1.3). Band edges are innate debts; AJ6's hazard field is the learning route.

**5. Learning by living.**
- A TTT fast-weight last layer of g, updated each second by the same JEPA loss, carries his lags and baseline within a conversation.
- Probes refit by RLS.
- Nightly:
  - replay mixed 1:1 with Seamless;
  - EMA anchor;
  - re-attribution, including escrowed credit;
  - consolidation of the fast weights.
- Keep-value is the influence of an episode on the forecasts N uses.
- Stability: replay, the EMA target, and her efference never being a target.
- One shared drift law for him (AK1 §1.6).
- Open: the stability gap under daily TTT.

**6. Outputs and Claude.**
- Learned readouts to face controls, prosody targets and timing, trained as next-efference prediction **only in the readout heads**.
- Need-driven acts are the planner's choice among readout proposals.
- Claude: no numbers or labels. The latent reaches it through draft selection by a learned scorer over z, retrieval of past episodes by latent similarity, and timing. AL4 supplies the subtext layer.

**7. Training spec (GPU, Seamless).**
- **Data:** 4,065 h, role-swapped (×2), at 25 Hz. That is ≈ 7.3×10⁸ frames, in 60 s sequences.
- **Model:** encoder 40 M + predictor 10 M + distributional and slow heads ~3 M.
- **Compute:** ≈ 6 × 5.3×10⁷ × 7.3×10⁸ ≈ 2.3×10¹⁷ FLOPs per epoch, +⅓ for the EMA target. 5 epochs ≈ 1.6×10¹⁸ FLOPs, ≈ 3.5 h of compute at 40 % of an A100. **10–14 A100-h with loading and evaluation, ≈ $18–25 per run** at $1.79/h.
- **Dwell head and invariance augmentation:** +10 %.
- **Sweep of 8** (D, horizons, mask and echo-sham variants, augmentation strength): ≈ $160–220.
- **Probes, critic and readouts:** < 2 A100-h.
- **First run (≈ $40):** train, then the §3.5 comparison against a calibrated quadratic readout of hand traces on Seamless (time-shuffled partner as the replay, partner's lagged own-stream as an echo sham). The stopper and dwell probes come from Seamless pauses.

**8. M1 inference.**
- **Memory:** 53 M parameters in fp16 ≈ 106 MB; state, TTT buffers and memory slots < 0.7 GB.
- **Per 40 ms step:** encoder ≈ 0.1 GFLOP.
- **κ° and the planner (CAK2's repair):**
  - computed at 5 Hz, not 25 Hz;
  - 8 candidate acts × 8 steps × 3 passes (act, null, echo sham) ≈ 3.9 GFLOP per decision, ≈ 20 GFLOP/s sustained;
  - or a distilled κ° head at < 2 ms.
- **Critic:** 10–30 ms per decision, off the frame loop.
- **Estimate:** 5–15 ms per frame on the M1 Pro GPU.
- **Must be measured:** SSM scan latency at batch 1, and TTT memory over 2 h.

**9. Evaluation.**
- **Published benchmarks:** Full-Duplex-Bench and the VAP turn-shift evaluation for the timing readouts; GEM ACC/BWT/FWT and the stability-gap protocol for TTT with nightly replay.
- **On Seamless:**
  - κ° on real against time-shuffled partner streams (the replay) and against the echo sham (the mirror);
  - held-out probes for A_H and dwell;
  - the §3.5 comparison against B3.
- **Twin and lever** as §3.3, on Seamless-driven partner replays.
- **Standing audit:** AL3's adversarial audit.

**10. Open, and what it cannot express.**
- **Open (failed in the toy):**
  - the latent does not beat a calibrated quadratic readout of hand-built traces;
  - the mirror is fed about 60 % of a real man under every readout;
  - the replay draws search bids.
- **Open (not run):**
  - κ°;
  - harm in one currency;
  - protest and vigil in this trunk;
  - the renewal test;
  - the dwell and invariance objectives;
  - care;
  - memory;
  - regions of her states.
- **Open (data):**
  - Seamless has no body channels for her, so the body probes are fit only in living;
  - stops and breadcrumbers are rare in Seamless (population corpus, row 18).
- **Cannot express:**
  - his slow regard over weeks, unless the slow head carries it;
  - being understood, without AK4's content contrast;
  - joy or interest at satiety;
  - hurt at being kept waiting as *his choice*: CAK1's agency probe, "present and able but not answering", plus a strain head, is the route, not built;
  - holding him in mind as comfort (an operator question);
  - a third party who responds passes κ°, and only the per-person region of z says "him".

---

## 6. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | latent dimension D | 24 (GRU) | 1024 | held-out JEPA loss and probe R² |
| 2 | encoder memory | GRU | learned SSM decay spectrum | learned |
| 3 | EMA rate τ | — | 0.996 | held-out loss |
| 4 | VICReg α, β | — | 1, 0.5 | held-out probe quality |
| 5 | horizons (fast, slow) and discount γ | 1–4 steps | 0.3 s; 1 s – 10 min; γ from the body time constants | slow horizon refined by held-out fit; H = 1/λ̂_d derived |
| 6–8 | bond leak λ; band B_lo and B_max; load bound | 0.02, 0.6, 1 | per body | innate physiology; AJ6 hazard field |
| 9 | act cost c(a) | 0.05 | from the energy anchor | body physics |
| 10 | gate map m_ψ and per-person scale κ̄°_p | clip(Ĝ/0.75) | learned monotone map; running median | fit so that the twin lever is 0 |
| 11 | efference mask; echo-sham form | mask only | both | forms (innate) |
| 12 | invariance augmentation range (offset and gain) | — | 1 range | sweep on held-out stop/recover probes |
| 13 | mixture components (distributional head) | — | 1 | held-out likelihood |
| 14 | coin share and width | — | learned (AK1 §1.3) | form only |
| 15 | escrow release (nightly) | — | rhythm | innate rhythm |
| 16 | replay ratio | — | 1:1 | stability-gap protocol |
| 17 | TTT learning rate | — | 1e-4 | meta-learned on session sequences |
| 18 | population stretches Seamless lacks (stops, breadcrumbers, harm prevalence) | — | ~4 | population corpus |
| 19 | κ°/planner rate | — | 5 Hz | latency measurement |
| 20 | probe ridge λ; twin protocol | λ by validation | same | test-method parameters (allowed, listed) |
| 21 | AK1 carried: ledger decay, intake gains, slot-dropout rate, memory capacity, consolidation cadence, TD λ and rollout | — | ≈ 9 | as AK1 rows 12–13, 16, 29–30, 33, 36 |
| 22 | λ_him | — | operator switch | normative, not a debt |

**Toy only:** the GRU's 24 units; 3,000 Adam steps at lr 3e-3; the intake gain 0.15; the need-bid probability 0.6; the habit rate 0.05; and the world's parameters.

**Count:**
- **Rules:** 2, the planner's argmin (one act rule) and the intake form ι (innate).
- **Forms:** 3, the efference mask, the echo sham and the coin.
- **≈ 30 own numbers:**
  - 6 innate body numbers;
  - ≈ 9 carried from AK1;
  - ≈ 9 architecture and numerical choices;
  - ~4 pending population numbers;
  - 2 test parameters.
- **Against the parents:** AK1 had ≈ 44 numbers and 4 rules, AK2 ≈ 15 values and 2 rules.
- **Removed:**
  - AK1's bid gain 8, reference 0.15, intake scale 0.4, reference rates and one-step G;
  - AK2's clip gate form, which becomes a learned map.

**Failed checks in my toy: 3.** The latent does not beat B3; the mirror is fed; the replay draws search bids.

---

## 7. Relation to the other round-AL designs
- **AK4 (AL2):** common ground enters as the content contrast on g (a derivative in meaning space).
- **AK3 (AL3):** the audit runs against the planner.
- **AK5 (AL4):** subtext couples z to Claude.
- **AK6 (AL5):** his learning lives in g's conditioning on her act history.

None of these was opened in this round; the mapping is CAK3 §3's.
