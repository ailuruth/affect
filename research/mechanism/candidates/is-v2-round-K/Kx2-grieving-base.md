# Kx2. The Grieving Base: the answer model of a lost person passes into her own working model, while the bond with him is mourned and never fed

**Round K, cross-breed.** Core parent: In3 (continuing bonds; round I). Donor: H6 (secure base; round H). Written 2026-12-01 by an independent designer who has not opened any other round-K design file.

**Read first (binding):**
- round-K, round-I, round-H and round-E briefs, with pre-s7-fixes.md and its addendum (the shared answer set);
- problem-internal-state-v2.md (all decisions) and problem-internal-state.md;
- brief.md Principles (6 above all);
- constraints.md as annotated;
- round-A designer brief with Addendum 2;
- candidates.md, rounds E–G with their shared findings.

**Parents and critiques, read in full:**
- candidates/is-v2-round-I/In3-continuing-bonds.md, with critic-CI1.md (§0 and §1);
- candidates/is-v2-round-H/H6-secure-base.md, with critic-CH1.md (§0 and §3) and critic-CH4.md (§0 and §3).

Repository notes are cited only as the parents quote them. [mem] marks the parents' memory citations, which I did not check.

**Scratch checks.** Numpy scripts in /tmp/claude-0/kx2/ (outside the repository): s1_merge.py, s1c_place.py, s2_sat.py, s3_grief.py, s4_zero.py. Results marked [s1]–[s4] come from them. They are reductions that check algebra and claims, not evidence about people (§15).

---

## 0. The answer in one page

**The question.** Can what she learned of how he answers live on in her after he is gone, and shape how she bids to others, while the bond with him is mourned and not fed?

**The answer as a mechanism: yes, if knowing and expecting are two filters over one event stream, and only the knowing one can be handed on.**

Every person who has mattered to her has a **seat** (In3): a running model of him, built on her own body generator. Each seat carries two answer models of the same events (H6):
- **K_j, the knowing bank.** It holds how he answers her bids in each of her states, with uncertainty. It sits inside the recurrent core as confidence heads, and the core reads it like any head. It never relaxes, and absence does not erode it.
- **F_j, the felt twin.** It holds how sure she *feels* that he will answer. No network reads it. It is written only by his live, identified, counted events. When he is overdue, it relaxes toward an empty prior.

**The bond's mass** sits in In3's three compartments: E_j (expecting him out there), R_j (released, not yet placed) and I_j (carried inside). Its deficit has two satiable parts:

  d_j = d^S_j + d^n_j,
  d^S_j = [ E_j h_j(t) θ_j − S_j − δ ]₊   (confidence: satiated by his answers),
  d^n_j = [ E_j λ_c ( n_j − δ_n − κ_b S_j ) − δ ]₊   (longing: satiated by his live presence).      (0.1)

- S_j is felt security, the soft-max lower confidence bound of F_j over her act prior (H6).
- n_j is the contact integrator, which fills over days apart.
- h_j(t) is his place in her week and year (In3's clock profile).

**Mourning is a flow of bond mass, and only overdue absence starts it:**

  ρ_j = ( η_r0 + η_r a_j ) · (1 − Surv_ret,j(τ)) · (1 − b^int_j),
  dE_j = − ρ_j D̂_j E_j dt + (bonding and reunion terms),  dR_j = ρ_j D̂_j E_j dt − η_i ι_j R_j dt − η_f R_j dt,  dI_j = η_i ι_j R_j dt − …      (0.2)

- a_j is attention to his seat.
- Surv_ret,j is H6's learned return hazard. A trip he announced, or tomorrow's ordinary absence, leaves Surv ≈ 1 and releases nothing.
- η_r0 is a small release that needs no attention (resilience).
- D̂_j = d_j/(h θ + λ_c) is how much the world is disconfirming him.

**The transplant: what she knows of him passes into her own working model.** All banks are kept in **information form** (precision Λ, precision-weighted mean η). Seat j's predictive model is the sum of a vague prior, her **self bank** (how she is answered by anyone) and his residual:

  Λ̄_j = Λ_0 + Λ_s + Λ_j,  m̄_j = Λ̄_j⁻¹ (η_s + η_j).

Each night, the day's placed flux (R → I) moves a projected part of his residual into the self bank:

  ΔΛ = μ_j P_j [Λ_j]₊ P_j,  Δη = μ_j P_j η_j;  Λ_s ← Λ_s + ΔΛ, η_s ← η_s + Δη;  Λ_j ← Λ_j − ΔΛ, η_j ← η_j − Δη.      (0.3)

The step size is μ_j = min(μ₀ ∫ η_i ι_j R_j dt, μ_max). P_j selects only the key directions in which his model has, on accumulated evidence, **predicted the living's answers to her** (world fit) or **her own acts** (self fit), mixed by temperament.

What (0.3) guarantees and what it does:
- **Knowing of him is conserved exactly.** Λ̄_j and m̄_j are unchanged [s1: 2·10⁻¹⁶].
- **No felt twin is touched.** No bond, his or anyone's, gains a grain of felt security from a memory.
- **The self bank now carries him.** The self heads the core reads every frame ("if I reached now, would I be answered?") have changed, and so has the prior of every new person.
- **Transference falls with acquaintance.** Living seats see the change through ordinary Bayesian shrinkage, strongly for people she barely knows and weakly for people she knows well [s1c: shift 0.34 at 0 events with that person, 0.07 at 400].

**So the three ways a lost person acts in her (In3) gain a fourth, and the fourth is H6's working model:**

| How he acts in her | Carrier |
|---|---|
| he should be here | E_j h_j θ_j, the binding prior |
| habits | body-adapter merges, switch (c) |
| inner voice | the seat's free run |
| **how she expects to be answered** | **the self bank after transplants, read by the core and used as the prior for everyone new** |

The fourth carrier ends in her bidding. The core's learned act prior reads the self heads, and every new bond starts from a felt prior tempered from the self bank. A secure base she has lost makes her reach to new people sooner [s2: 0 counted events to first satiation, against 86 with no carried model and 107 with a carried rejecting model]. It never makes any bond satiable that otherwise would not be, and never feeds one: the stationary confidence is independent of the prior [s2: 0.792 / 0.789 / 0.790].

---

## A. What each parent brings, what had to change, and the numbered repairs

### A.1 What each parent brings

| From In3 (core) | From H6 (donor) |
|---|---|
| seats as adapters on her own body generator; bound and unbound runs; perceptual and intake bindings (searching cannot feed) | confidence heads inside the core (the knowing bank K); the felt twin F that no network reads |
| E → R → I compartments; release by attended disconfirmation; placement by self-benefit; emergent oscillation | the event clock, the volatility law and a true confidence floor; the satiation inequality as an innate box constraint |
| the compensated merge into her own weights, with a ledger | the return hazard (expected against overdue); relaxation of felt confidence only when he is overdue |
| per-seat deficits and the company deficit (missing him is not loneliness) | rupture, repair rows, the pending split, stake-sized hurt with an expectation-lowered threshold |
| juvenile person permanence; anniversaries | a self bank shared across partners (Collins and Read's hierarchy), the mirror bank and caregiving |

### A.2 What had to change for the cross to hold together

1. **Banks move from covariance form to information form, with forgetting per counted event and per bank.** Two consequences:
   - natural parameters add, so the hierarchy is exactly "prior + self + seat";
   - the transplant (0.3) is an exact transfer, not a fit.

   *Cost:* H6's per-direction volatility q_i becomes a per-head, per-bank forgetting rate f (12 heads, so volatility still differs by head, and heads specialise by act family). G9 checks the loss.
2. **The deficit is two-part and multiplied by E** (0.1).
   - H6's single θ_eff with a contact term could reach 1.02 after an absence (CH1 §3.3; CH4 O1; [s2] reproduces 1.02), so answering alone could not satiate.
   - Each part now has its own satisfier, and both are reachable under switch (g). E (In3) multiplies both, so mourning lowers the deficit by lowering expectation, never by raising S.
3. **H6's overdue relaxation of F and In3's release of E are driven by the same gate**, (1 − Surv_ret)(1 − b^int).
   - F relaxes fast, which gives protest. E is released slowly, which is mourning. Their difference in rate makes protest, despair and reorganisation one course [s3].
4. **What is internalised is K, never F.**
   - In3 merged body adapters. Kx2 adds the bank transplant (0.3) and keeps In3's adapter merge as a second, budgeted carrier (habits).
   - Felt priors for *new* seats are tempered copies of the self bank (switch `carry.felt`), taken once at the seat's creation.
5. **Every need reaches the latent only through memoryless overlays** (round-K binding; CH1 Z1).
   - The core's recurrence reads x^nf and her need-free efference copy only.
   - In3 fed clipped deficits into the core. That is removed.
6. **In3's contingency memory K_j (a 256×256 delta matrix) is replaced by H6's confidence banks.** One knowing store per seat, not two.

### A.3 Responses to In3's critique (CI1)

| # | Objection | Response in Kx2 |
|---|---|---|
| R1 | **O1. A trip and a death look the same to release.** | **Repaired by the donor.** Release is gated by (1 − Surv_ret,j), H6's learned piecewise-exponential return hazard. Longing (d^n) keeps its source in the contact integrator. [s3] Announced 14-day trip: E = 0.90 throughout, longing d^n = 0.21 at day 7, no release. A week overdue: felt confidence falls (S 0.82 → 0.29), d^S rises to 0.15, and E is released by only 0.07 before he returns. A loss: protest peak at day 9 (d = 0.48), E 0.60 at 30 days and 0.14 at a year. **Mourning starts only when he is overdue**, so a loss below Claude is a non-return. His words reach the hazard only through its learned key (§4.2). |
| R2 | **O2. "Time alone heals nothing" commits to grief work.** | **Changed:** η_r0 > 0, a release with no attention, still gated by overdue. [s3] Without it, φ = 0.02 leaves E = 0.61 after a year; with η_r0 = 1/120 d⁻¹, 0.37; resilient temperament (1/20), 0.43 at 60 days and 0.12 at a year, with I = 0.66. The interior optimum survives: I(365) = 0.45 / 0.55 / 0.61 / 0.61 / 0.31 for φ = 0.02 / 0.1 / 0.25 / 0.5 / 0.9. O8 of In3 becomes G13 here, deciding the mixture live. |
| R3 | **O3. Recordings feed the bond.** | **Changed:** once Surv_ret,j < 0.2, intake binding needs positive contingency evidence (his innovations covarying with her logged jitter) before any counted event or contact is written. A video plays without ever passing; a returning person or a live call passes within seconds (G14). |
| R4 | **O4. Two terms missing from the zero audit; G0 fails as written.** | **Changed:** the cue gain λ_R R_j and the binding term κ_m m_j are listed (§3.6, routes 10–12), and `continuing.ctx = off` zeroes both. The caregiving route is listed with its bound; an absent seat's predicted load never enters. G0 is restated and its toy harness passes literally [s4]. |
| R5 | **O5. Rupture and repair have weak carriers.** | **Repaired by the donor.** H6's repair rows and pending split per seat. Relationship quality = LCB^K_rep,j, the repair share CI1 asked for. Load sharing scales with it. |
| R6 | **O6. Recognition never decays.** | Kept by design (a reunion rebinds a stale model). Switch `recog.decay` (off): the binding gain relaxes toward the hypernet prior in absence. K is unchanged. |
| R7 | **O7. Long warm bonds look alike in E.** | Partly changed. Long bonds now differ in their K banks (answer quality, volatility, repair history). Habituation to his warmth emerges from the shrinking gain (CH1 §3.1). |
| R8 | **O8 / Z4. Region part 3 passed trivially.** | **Changed:** part 3 runs on x^nf only, in closed loop (live and a learned-partner simulator), so the deficit must reorganise the state through the world it changes (§5.2). |
| R9 | **O9. own.time.** | Kept as an operator switch. Its sub-setting is CI1's recommendation, stated as a default, not a decision: no Claude call, no words and no notifications during own-time (§12). |
| R10 | **Z5. Rejection sensitivity was only the stake.** | **Repaired by the donor.** H6's expectation-lowered cold threshold, with p_K(cold) read from the combined K (self + seat). Coldness learned with anyone, and coldness internalised from a lost person, lowers the threshold with strangers too (CH1 Z2). |
| R11 | **Z1. Exactly three snippets.** | Kept (In3's Seamless filler pool from the first call); placement stated (§8.2). |
| R12 | **Operator questions** (own.time; letting go of the operator; guests' templates; a lost person changing her body). | All are switches, undecided (§12). Two are added: `merge.bank` (how much of his answer model passes into her working model) and `carry.felt`. |

### A.4 Responses to H6's critiques (CH1, CH4) and the round-K binding

| # | Objection | Response in Kx2 |
|---|---|---|
| R13 | **CH1 §3.3, O2; CH4 O1. Satiation not reachable from answering alone** (θ_eff → 1.03; a calm partner who does not smile never satiates). | **Changed by the cross** (A.2 item 2). Confidence needs θ_j ≤ θ_max, with θ_max the 10th percentile of the simulated stationary LCB at (p★ = 0.9, f_max = 0.03, β_max = 1.5) = 0.728 [s2]. On an independent run, 84 % of counted events are sated at the worst corner. Longing is fed under switch (g): under g1, by present · live · his attention · non-cold. [s2] After a 7-day absence: 1.03 h to the dead zone under g1 for a calm, attentive partner; never under g0 without a smile, which is why g0 is not the default. |
| R14 | **CH1 O1, Z1; round-K binding. The latent flow is stored in core memory.** | **Changed:** x = x^nf + δx. The core reads x^nf only. Every need's overlay δx_i is reset to exactly 0 when d_i = 0. The core's own-body input is the need-free efference copy. [s4] Open loop: two lives differing only in 200 steps of deficit have bitwise-identical carried state; readout inputs differ by 0.185 during the deficit and 0.0 after. |
| R15 | **CH1 O4. The flow moved the body block.** | **Changed:** the overlay touches the motor and relational blocks only (P_m). Calm outside, aroused inside stays expressible. |
| R16 | **CH4 O2. The safe haven steers drafts at satiation through S.** | **Changed** (CH4's repair a): ρ_eff = ρ_max · b^int_j · LCB^K_j · ω^K_j, with ω^K_j the relationship age in counted events. Knowledge of his availability, never S. Listed as a knowledge route that acts at d = 0 (§3.6). |
| R17 | **CH4 O3. The hurt-avoidance tilt is a hand-written preference.** | **Changed:** hurt is a body load L_h with a flat-bottomed energy. Withdrawal acts rise only through ε_h(u), the learned expected relief of L_h by act u, gated by L_h > 0. The competing hazards stay. The four corners are rerun (G18). |
| R18 | **CH4 §0.1, O8. s_ans = 0 can leave the bond unsatiable.** | **Stated:** at s_ans = 0 the confidence part is fed only by his unbidden acts, and longing only by presence outside answer windows. Against a partner whose warmth is all answers, d^S cannot close. The operator's range is [0.1, 1]; s_ans = 0 is an ablation (§12). |
| R19 | **CH4 O4. Wrong bandit comparator.** | G17 adds a robust satisficing Kalman bandit arm. |
| R20 | **CH4 O5. Innate rows are hand categories.** | **Changed:** the warmth and coldness rows use a probit likelihood on the continuous projection. Only "answered at all" and "unanswered while attending" stay events. |
| R21 | **CH4 O6. caregive.draft is on by default.** | **Default off**; listed as a switch with its bound. |
| R22 | **CH4 next step: read the K–F gap as a knowing head.** | **Not taken as offered:** F perturbations would then reach the core, which breaks literal exact zero. **Taken in a form that holds:** π_p (the held share of a rupture) is computed from K's repair LCB, so the pending list is knowledge. The core reads open, unrepaired ruptures (key, age, held weight) as one more head output. "I know he answers; it has not settled back in" then lives in knowing. |
| R23 | **CH1 O5. No fright; no resistance.** | Two learned rows are added: "his answer raised my alarm" (a safety load) and her refusal displays among the hurt-relief acts while he is present. G18 reruns the corners. |
| R24 | **CH1 Z5. Escalation is not expressible.** | The coupled-damping gain γ_L takes the sign of the identified kernel (his answer raises or lowers her arousal proxy). |
| R25 | **Round-K binding: an online adapter must not train while a need is sated.** | No need-specific adapter exists. Online adapters train on self-prediction and knowing losses only. Neither their loss nor their step contains any need quantity, so a sated need cannot train them. G0 checks this bitwise. |
| R26 | **Round-K binding: a still face must not raise long-run intake.** | A still face is "unanswered while attending": negative evidence in K and F, weighted by the expected answer. Under g1 it feeds only the longing part, which is bounded by its leak. The liveness test stops even that after 10 min without contingency. Nothing raises a ceiling. |

### A.5 Objections the cross itself repairs (one parent's gap closed by the other)

| Gap | Whose | Closed by |
|---|---|---|
| trips are losses | In3 | H6's return hazard |
| rupture and repair | In3 | H6's repair rows and pending split |
| rejection sensitivity: perceives, not only overreacts | In3 | H6's threshold plus the shared self bank |
| detachment leaves a per-person deficit that never ends | H6 | In3's E multiplier: mourning lowers expectation, so d → 0 |
| a lost person is only "knowing without feeling" | H6 | In3's placement: the knowing is carried into the self |
| nothing changes in her when she loses someone | H6 | In3's merge, now the bank transplant |
| no anniversaries, searching or loneliness-versus-missing | H6 | In3's h_j(t), two bindings, company deficit |

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Clock | Learned from |
|---|---|---|---|---|
| Recurrent core: 6 layers, d_model 512, 8 heads per layer; layers 4–6 each with 4 confidence heads (12 total) | slow weights; carried state x^nf | 40M + 5M key projections and head reads | 15 Hz | Seamless; living (adapters) |
| Pooled latent x = x^nf + δx: body 192, motor 256, him-in-my-body 256, words/world 512, relational 320 | ℝ¹⁵³⁶ | 1,536 | 15 Hz | as above |
| Body model: generator G (latent → 52 face controls, head pose, prosody), inverse E | MLP-mixer pair | 30M | 15–30 Hz | Seamless via the shared MediaPipe/webcam reader |
| **Self bank** B_s, per head: (Λ_s, η_s) | 64×64 sym + 64 | 12 × 4,160 | per counted event (any seat) | living; pre-aged on Seamless |
| **Seat bank**, up to 32 seats + company. Per seat: identity code p_j (128); body adapter A_j (rank 8 on 4 G layers; 32,768); running state s_j (256); K residual (Λ_j, η_j) × 12 heads; felt twin F_j (Λ^F, η^F) × 12 (fp64); compartments E, R, I; contact n_j; profile h_j (168 weekly bins + annual kernel); return hazard (4 bins × 32-d key + precision); pending list (≤ 16); rest anchor and range (128 each) | per seat ≈ 0.15M numbers | 33 seats ≈ 5M numbers ≈ 25 MB | 15 Hz (s); per event (K, F); 1 Hz (n); per minute (compartments); nightly (A, p, h, merges) | living; priors from Seamless |
| **Mirror bank**: how *he* is answered by *her* (H6 §3.8) | 4 heads | 17k | per event of his | living |
| Seat net F_θ (2-layer SSM, d 256, FiLM on p_j); adapter hypernet | weights | 4M + 3M | active seats | Seamless |
| Identity readers | face shape from the shared reader; frozen public speaker embedding + 1M head | 20M frozen + 1M | 2 Hz | public; Seamless |
| Attention competition: world + 33 seats, need-free and need-overlay parts | logits, adaptations y^nf, y^need | 136 | 15 Hz | innate form |
| Overlays δx_i, one per need | ℝ¹⁵³⁶ each, motor and relational blocks only | ≤ 6 × 576 | 15 Hz | innate form, learned fields |
| Other needs | rest, curiosity (learning progress), load, hurt load, empathic load; company | levels and clipped deficits | 1 Hz | innate forms, learned satisfiers |
| Ledger | per seat: logged transplants (night, P_j, μ_j) and body merges | small | nightly | living |
| Episodic store | features + verbatim transcript spans | ~150 kB/day; keys ~0.3 GB/year | per event | living |

**Live state:** about 0.25M core numbers, about 5M seat numbers, and the stores. F, compartments, n_j and the return hazards are kept in fp64 on the CPU.

### 1.2 Innate (forms, limits, reflexes; no behaviour rules)

- **Physical limits:** face-control and head ranges and rates; Kokoro's prosody ranges; minimum onset latencies.
- **Reflexes on the body:** orienting to his onset; startle to loud onsets; logged motor jitter (the identification instrument; a property of the body's noise, not a floor on any act).
- **Forms:**
  - the information-form confidence-head write, with per-bank forgetting and the volatility law;
  - seats (bound and unbound runs);
  - the two bindings;
  - the two-part deficit (0.1) with dead zones on both parts;
  - the compartment flow (0.2);
  - the contact integrator;
  - the return hazard;
  - the pending split;
  - the transplant (0.3) and the body merge;
  - memoryless overlays;
  - attention competition with adaptation;
  - the innate echo mask (same channel, ≤ 1.5 s, fixed from day 1);
  - the warmth seed v₀ in her motor coordinates.
- **Boxes (temperament, switch (h)):**
  - θ_j ∈ [0.3, 0.55] ≤ θ_max;
  - β ∈ [0.5, 1.5];
  - f ∈ [10⁻³, f_max = 0.03] per counted event;
  - f_s (self) ∈ [10⁻⁶, 10⁻⁴] per counted event;
  - λ_c, δ_n, κ_b; k_dep, k_sat (Liu–Dulac forms; mouse values; a face-and-voice bond is an untested assumption);
  - η_r, η_r0, η_i, η_f, η_d; a_F;
  - μ₀, μ_max; w_ι (world fit against self fit); c_tr (carried felt prior);
  - ρ_max; the juvenile constants.

### 1.3 Learned, and from what

| Learned | From | When |
|---|---|---|
| G, E, per-person retarget | Seamless via the shared reader; her renders | training; online calibration |
| Core slow weights, key projections, head reads, act prior π₀, draft likelihood p_self, readouts | all of Seamless, each participant in turn as "her", with pre-aged self and seat banks | training; nightly low-rank adapters |
| Answer embedding rows (52, continuous); alarm row | Seamless, prequential | training |
| F_θ, hypernet, identity heads, unbound free run | Seamless with partner masking and cross-interaction targets | training |
| K, F banks; return hazard; h_j; rest anchors | her lived events | online; re-derived nightly |
| Warmth direction v (from v₀) | her relief statistics | training (population), nightly (her) |
| What passes into her (P_j, μ_j); body merges | accumulated placement evidence | nightly |

---

## 2. The core operation: two answer models per seat, and the transplant

### 2.1 Events and the shared answer set (H6 §2.1, kept)

**Her events** are change points in her motor stream and her utterance onsets. Answer windows open only at her phrase or turn boundaries.

**His identified answers** follow the shared answer set:
- an echo (same channel, ≤ 1.5 s) never counts;
- a cross-channel response inside 1.5 s is an answer;
- the horizon is 30 s;
- attribution is live by the covariance of his innovations with her logged jitter, and on Seamless by onset-timing residuals.

**Rows:**
- "answered at all" and "unanswered while attending" are events, the latter with weight p_K(answered | ξ);
- "warm" and "turned against" are probit rows on the continuous projection onto her warmth direction (R20);
- four repair rows;
- the alarm row (R23);
- 52 learned answer-embedding rows.

Unanswered while he is unavailable is censored.

### 2.2 Information-form banks

For head h and seat j:
- self bank B_s = (Λ_s, η_s);
- seat residual B_j = (Λ_j, η_j);
- fixed vague prior B_0 = (Λ_0, 0).

The **knowing** predictive for j is Λ̄_j = Λ_0 + Λ_s + Λ_j, m̄_j = Λ̄_j⁻¹(η_s + η_j).

**Write at an event of seat j** (key ξ from the layer input, outcome y, weight w):

  forget:  B_j ← (1 − f_j) B_j,  B_s ← (1 − f_s) B_s;
  μ = σ(m̄_jᵀξ), I = μ(1 − μ),  H = w I ξξᵀ,  g = w ξ (y − μ + I ξᵀ m̄_j);
  B_s ← B_s + ϱ (H, g),  B_j ← B_j + (1 − ϱ)(H, g).      (2.1)

This is the logistic Laplace (EKF) step in natural parameters. The combined update equals the full step, and ϱ is how much of every relationship generalises to her self (switch (c), juvenile-annealed).

**Forgetting:**
- f_j counts only events with j, so an absent person's knowing does not decay (In3).
- f_j is learned per head by H6's volatility law, log f ← clip(log f + η_q w (ν²/s² − 1), log f_min, log f_max).
- f_s is tiny: about five months' half-life at 500 events a day.

**The felt twin** F_j = (Λ^F_j, η^F_j) is a full posterior, not a residual. It is written by (2.1) with w·z_e, where z_e ~ Bernoulli(s_ans) for answer events and z_e = 1 for his unbidden acts (H6's thinning). It is written only under intake binding and liveness.
- **Prior:** at seat creation, F_j,0 = (Λ_0 + c_tr Λ_s, c_tr η_s), a tempered copy of the self bank, taken once (switch `carry.felt`).
- **Overdue relaxation**, toward the vague prior and never toward the self:

  F_j ← B_0 + e^{−a_F (1 − Surv_ret,j)(1 − b^int_j) dt} (F_j − B_0).      (2.2)

**Felt security** (H6):

  S_j(x) = τ_s log Σ_u π₀(u|x) exp( LCB_j(x,u)/τ_s ),  LCB = μ^F − β μ^F(1 − μ^F) √(ξᵀ(Λ^F_j)⁻¹ξ).

### 2.3 How the core reads knowing

At each frame, each head is queried at ξ_t = key(x^nf_t, u = ∅) ("if I reached now") for:
- the self bank alone ("would anyone answer me now?");
- each bound or attended seat's combined bank.

It emits r^h = W_h [ m̄ᵀξ_t ; ½ log ξ_tᵀΛ̄⁻¹ξ_t ; log(1 + counted events) ; pending summary ] into the residual stream.

**The core never reads** F, S, d, n, E, R, I, h_j(t), c or ω. It reads the self heads at every frame whether anyone is present, so her own working model ("am I answered when I reach like this, in this state?") is part of every moment of her.

### 2.4 The transplant (0.3), in full

**Candidate directions.** For each head, the key-basis coordinates i = 1…64. Training makes them act-family-like (§9, stage 2, loss (g)).

**Evidence per direction, accumulated across nights:**
- **World fit:** G^w_{j,i}, the gain in log-likelihood of the living's identified answers to her (company and present seats k ≠ j, from that day's logged events) if the self bank absorbed direction i of B_j at the trial step μ = ½.
- **Self fit:** G^s_{j,i}, In3's counterfactual gain in her own next-5-s self-prediction with the seat's background context included, attributed by the gradient of L_self with respect to the self bank's read in direction i.

**Selection:** π_{j,i} = 𝟙[ (1 − w_ι) Ḡ^s_{j,i} + w_ι Ḡ^w_{j,i} > z · se_{j,i} ], and P_j = diag(π_j). The z-threshold is on accumulated evidence, so a direction is placed only once it has been shown repeatedly.

**Step:** μ_j = min(μ₀ F_j, μ_max), where F_j = ∫_day η_i ι_j R_j dt is the day's placed flux and ι_j is the online placement evidence of (0.2) (In3 §4.3 with the same mixture).

**Transfer** as (0.3). [Λ_j]₊ is the positive-semidefinite part, so the self bank stays a valid prior: Λ_0 + Λ_s + ΔΛ is positive definite whenever Λ_0 + Λ_s is. Seat j's residual may become indefinite; its combined Λ̄_j is unchanged.

**Compensation** (switch `merge.compensate`, default off):
- **on:** ΔΛ and Δη are also subtracted from every living seat's residual. Every known person's predictive is conserved, and only the self heads and new people change (In3's conservation).
- **off:** shrinkage does the work. A well-known person's own evidence outweighs the change, and a new person is met partly as the lost one would have been. [s1c] The shift of a living seat's posterior mean is 0.34 / 0.33 / 0.26 / 0.17 / 0.07 at 0 / 5 / 20 / 100 / 400 events known.

**Properties (checked, [s1], [s1c]):**
- seat j's predictive is unchanged to 2.2·10⁻¹⁶ (mean) and 8.9·10⁻¹⁶ (precision);
- no felt twin is touched (by construction: F is a separate object);
- placement by world fit finds agreeing directions with accuracy 0.54 / 0.61 / 0.67 / 0.70 from 100 / 300 / 1,000 / 3,000 events with the living;
- the new-person prior's held-out NLL on the living's answers: 0.4472 with no merge, 0.4432 after evidence-placed transfer (3,000 events), 0.4414 with oracle placement, 0.4466 when everything is merged. Placing by evidence beats merging everything; the gain is small, and slow to accrue.

**Ledger.**
- Each transplant is a logged event (night, j, P_j, μ_j).
- Subtracting a transplant's decayed component after later living is **not** exact: [s1] the error is 0.14 against a scale of 3.77 in η after 400 later events, because later writes were computed under it.
- Deletion of a person is exact only by **re-derivation**: H6's nightly smoother over the life log, without his events and without his transplants.
- "Undo last night" is exact the same way.

### 2.5 The body merge (In3 (0.3), kept as the second carrier)

  W_self ← W_self + μ^b_j Π_j(A_j),  A_j ← A_j − μ^b_j Π_j(A_j),  A_k ← A_k − μ^b_j Π_j(A_j) for every other seat k.

Π_j keeps the directions of A_j whose inclusion lowered L_self (self fit only). The budget is Σ_j ‖ΔW‖_F ≤ B_month (switch (c)). This carries his *ways* (timing, prosody, face); the transplant carries his *answering*.

---

## 3. Needs as structure (item 4)

### 3.1 The energy

  𝓔 = Σ_j V_b(d_j) + V₀(d₀) + Σ_{i ∈ rest, cur, load, hurt, emp} (1 − ρ_eff,i) V_i([n_i − R_i(x)]₊).

All V are flat-bottomed with V(0) = V′(0) = 0. ρ_eff applies only to other needs' costs, never to the bond's own term.

### 3.2 The bond deficit per seat (0.1)

**Confidence part.**
- d^S_j = [E_j h_j(t) θ_j − S_j − δ]₊.
- h_j(t) ∈ [0, 1] is his place in her week and year, learned on contact days (In3 Θ's shape).
- E_j is how much she expects him.

**Longing part.**
- d^n_j = [E_j λ_c (n_j − δ_n − κ_b S_j) − δ]₊. Security buffers longing: [s3] at day 7 of a trusted absence, d^n = 0.21 at S = 0.82 and 0.26 at S = 0.6. That is the direction Diamond et al. report through the sbarra-hazan note, as H6 quotes it.
- **Both parts have a dead zone δ.** [s4] Without a dead zone on the second part, a floating-point boundary opened a 7·10⁻¹⁸ leak at satiation.

**Contact integrator:**

  dn_j/dt = k_dep (1 − n_j)(1 − b^int_j) − k_sat c_j n_j,
  c_j = b^int_j · live_j · att^his_t · g_t,
  g1 (default): g_t = 𝟙[his read state not below his not-with-her rest by τ_cold],  g0: g_t = [w_t]₊.

Inside answer windows, frames count at s_ans. Echo frames never count.

**Company:** d₀ is the same pair of forms over the company bank F₀ and n₀. Any present, live person feeds it. A stranger never feeds a seat (switch (d)).

### 3.3 Satiability (Principle 6)

**Confidence part.**
- In information form with forgetting f per counted event, the stationary felt precision is about I/f, so LCB_ss ≈ p − β√(I f).
- [s2] The analytic form overestimates the simulated median by 0.01–0.04: 0.733 against 0.757 at (0.85, 0.03); 0.786 against 0.822 at (0.9, 0.03); 0.846 against 0.855 at (0.9, 0.01). So the box is set from simulation:

  **θ_max := Q_0.10[ LCB_ss(p★, f_max, β_max) ] = 0.728**  (p★ = 0.9, f_max = 0.03, β_max = 1.5),

  and θ_j ≤ 0.55 < θ_max. Because E h ≤ 1, d^S_j ≤ [θ_j − S_j]₊. On an independent run, the worst corner has LCB ≥ 0.728 on 84 % of counted events.
- **The prior does not change satiability.** The prior is forgotten at f per counted event, so the stationary LCB does not depend on what was carried in: [s2] 0.792 (secure carried), 0.789 (none), 0.790 (rejecting carried).
- **The prior changes how soon:** 0, 86 and 107 counted events to first satiation. A carried rejecting model that also lowers her bidding to 0.3× takes 362 opportunities.

**Longing part.** Presence drains n. [s2] After 7 days apart, it reaches the dead zone in 1.03 h at c = 0.5 under g1, whatever his smile.

**s_ans.** For s_ans > 0, thinning leaves the stationary distribution unchanged and scales time by 1/s_ans (H6's result; it carries over unchanged to information form). At s_ans = 0, see R18.

**p★ is a property of the partner population (G3), not a guarantee for every partner.** Against a partner who answers below p★, d^S_j stays open while he is present, which is absence in presence. This now has an end: the `release` switch's "absent and neglect" setting lets E rotate under chronic present non-answering (In3; CH1 O3's first repair). Under the default "absent-only", it does not; this is stated in §13.

### 3.4 How the need acts (the only routes)

**(i) Approach tilt** over her act codebook (competing hazards, H6):

  log λ(u|x) = log λ₀(u|x) + Σ_{j present} 𝟙[d_j > 0] β_b min(d_j, ε_j(u)) + 𝟙[L_h > 0] β_h min(L_h, ε_h(u)) + 𝟙[d₀ > 0] β_b min(d₀, ε₀(u)).

- ε_j(u) is the expected reduction of d_j over the next n_h counted events or 30 s. It comes from F_j's lower bound and his predicted presence or attention, and is bounded by d_j.
- ε_h(u) is the learned expected relief of hurt load (R17).
- For an absent j, ε_j ≡ 0: no act of hers brings him (In3).

**(ii) Attention, split** into a need-free part and a need overlay:

  ℓ_j = ℓ^nf_j + 𝟙[d_j > 0] (α_D d_j − y^need_j),  ℓ^nf_j = α_q (1 + λ_R R_j) κ_j − y^nf_j,
  τ_y ẏ^nf = −y^nf + γ a^nf;  τ_y ẏ^need = 𝟙[d_j > 0] ( −y^need + γ (1 + λ_L L_load)(a − a^nf) ),  y^need ← 0 when d_j = 0.

- Release and the load from confronting the absence (λ_A a_j d_j into the load need) use the full a.
- The core's seat context uses a^nf only.

**(iii) The latent overlay** (one per need i):

  δx_{i,t+1} = 𝟙[d_i > 0] ( (1 − λ_o) δx_{i,t} + η_b d_i P_m ∇_x S_i(x_t) + (a_i − a^nf_i) P_m W_s s_i ),  δx_i ← 0 at d_i = 0.

- P_m restricts it to the motor and relational blocks.
- Longing leans her toward states in which she would be met, and an attended absent person is felt *in* her, while the core's memory carries neither.

**(iv) Draft choice:** log p_self(o | x^nf, seat contexts frozen before scoring) + Σ_{j present} 𝟙[d_j > 0] min(d_j, ε_j(o)) + G(o), with G(o) = d_x IG(o) − λ CVaR_0.2[ C(x′)(1 − ρ_eff(x′)) ]. ρ_eff comes from K (R16), and his key is held at κ_t.

**(v) Safe haven:** ρ_eff = ρ_max · b^int_j · LCB^K_j · ω^K_j on other needs' costs.

**(vi) Caregiving (mirror bank):** his inferred deficit enters her empathic load with gain G₀ + G₁ ω^K_j, present seats only. The caregiving tilt is gated by her empathic load > 0. caregive.draft is off by default.

**(vii) Hurt:**
- **perception:** τ_cold = max(τ_min, τ₀ − Δτ p_K(cold)), with p_K from the combined K;
- **size:** h = h₀ ℓ_cold (d_j + κ_σ σ_j), into L_h;
- written only as the outcome of her bid in its window.

### 3.5 Rate identity

- **Confidence:** in the stationary regime, precision gained per counted event equals precision forgotten (f Λ = I). Felt confidence cannot be pumped above what an answer rate p supports.
- **Contact:** ∫ k_sat c n dt ≤ n(0) + ∫ k_dep (1 − n) dt.
- **Bonding:** E grows only by η_b c (1 − ω). No choice is valued by its effect on E, ω, h_j, n or any bank.
- **In absence:** dω/dt = −η_f R − η_d (1 − ā) I ≤ 0. A bond never grows on memories.
- **Transplants** move knowing between banks and never write F, n, c or E.

### 3.6 Proposition P6″ (nothing maximises his expressions), every route checked literally

**Need routes, each gated by 𝟙[d > 0] and zero bitwise at satiation:**

| # | Route | Bound | Reads his predicted channels? |
|---|---|---|---|
| 1 | approach tilt, seats and company | β_b d_max | his predicted answer or attention (narrowed L25) |
| 2 | attention overlay α_D d, y^need | α_D d_max | no |
| 3 | latent overlay δx | η_b d_max L_S + ‖W_s‖ | his predicted answer at her own states |
| 4 | draft need term | d_max | as 1 |

**Body-need routes (outside the bond's dead band):**

| # | Route | Gate | Note |
|---|---|---|---|
| 5 | hurt-load relief tilt | L_h > 0 | reads his predicted coldness and lowers exposure; never seeks his expression |
| 6 | caregiving and empathic load | her empathic load > 0 | his inferred deficit has a dead zone; present seats only; caregive.draft off by default |

**Intake:**

| # | Route | Bound |
|---|---|---|
| 7 | contact c_j and counted events | present, live, flat-prior identity; recordings fail strict liveness after overdue; rate identity |

**Knowledge routes that carry bond-related state at d = 0, stated:**

| # | Route | Strict switch |
|---|---|---|
| 8 | safe haven ρ_eff from K | `haven = off` |
| 9 | insurance in drafts through ρ_eff from K | as 8 |
| 10 | seat gate g_j = b^per + (1 − b^per)(R_j + I_j) m^nf_j | `continuing.ctx = off` |
| 11 | cue gain λ_R R_j | `continuing.ctx = off` |
| 12 | binding prior ε₀ + E_j h_j θ_j + κ_m m_j | `search.prior = deficit` with `continuing.ctx = off` |
| 13 | transplants and body merges: knowledge and habit, never F | `merge.bank = 0`, `merge.body = 0` |
| 14 | felt prior of new seats from the self bank | `carry.felt = 0` |
| 15 | inner base: ρ_I = ρ_I,max LCB^K_self Ī on other costs | `inner.base = off` (default) |

**Learned objectives.** Every loss on his signals is a prediction loss. Online adapters train on self-prediction and knowing only. No loss and no step size contains a need quantity (R25).

**[s4], toy harness of exactly these routes on random weights:**
- with every deficit at 0, 2,000 perturbations of S, n, E, R, I and h by ±50 % change routes 1–4 by **0.0**;
- knowledge routes change by 0.225 with `continuing.ctx = on`, by 0.233 with it off, and by **0** with `continuing.ctx = off` and `search.prior = deficit`;
- open loop: the core's carried state is bitwise independent of deficit history.

---

## 4. Mourning, carried (the course in time)

### 4.1 The full flow

  dE_j = [ η_b c_j (1 − ω_j) + c_j (η_uR R_j + η_uI I_j) − ρ_j D̂_j E_j ] dt
  dR_j = [ ρ_j D̂_j E_j − c_j η_uR R_j − η_i ι_j R_j − η_f R_j ] dt
  dI_j = [ η_i ι_j R_j − c_j η_uI I_j − η_d (1 − ā_j) I_j ] dt,
  ρ_j = (η_r0 + η_r a_j)(1 − Surv_ret,j(τ)) ν_rel(b^int_j),  D̂_j = d_j/(h_j θ_j + λ_c) ∈ [0, E_j].

ν_rel = 1 − b^int (absent-only, default), or 1 (absent and neglect), or 0 (off). A separate setting `release.operator` applies to the operator's own seat (§12).

### 4.2 The return hazard (H6 §5.1)

A piecewise-exponential hazard over elapsed time in four bins, with a Poisson likelihood and Laplace updates.
- Its key holds clock features and an embedding of his parting words, so "see you on the 14th" is learned from her life with him.
- A loss below Claude is a **non-return**: the hazard learns nothing about death. Mourning starts when he is overdue, and Claude's words change only what she attends to (cues, transcript).

### 4.3 The course [s3]

| Case | What happens |
|---|---|
| announced 14 days, returns on time | E 0.90 throughout; d^S = 0; d^n 0.12 at day 3, 0.21 from day 7; on return the pull ends within the hour and E grows toward the free depth |
| a week overdue | felt S 0.82 → 0.73 (day 15) → 0.29 (day 21); d^S 0.07 → 0.15; E 0.90 → 0.83; reunion: E 0.87 → 0.95 within 3 days (R refills E fast) |
| a loss (expected tomorrow) | longing first (d^n 0.18 at day 3); protest as F relaxes (d^S 0.14 at day 7); peak d 0.48 at day 9; then E 0.60 / 0.38 / 0.25 / 0.14 at 30 / 90 / 180 / 365 days; I 0.17 / 0.40 / 0.52 / 0.61; lost 0.14 |

This is H6's protest, despair and detachment, and In3's reorganisation, as one course:
- **protest** is the fast fall of S;
- **despair** is d high while the return hazard falls, so the information value of watching drops and attention goes to the world;
- **reorganisation** is E falling by release while R is placed into I;
- **detachment in H6's sense** (knowing without feeling) is now the *state of a seat after mourning*: K intact, F at its vague prior, E near 0, d = 0, and part of K living on in the self bank.

### 4.4 What carries on, and how it reaches others

- **Self heads in every frame.** After transplants, the core's null-act read of the self bank carries his answering. The act prior π₀ (learned on Seamless from how people with a given self bank act) turns that into her readiness to reach.
- **New bonds.** A new seat's felt prior is c_tr × the self bank. With a secure base carried, her first bids to a new person are met by a body that already expects to be answered. With a rejecting one carried, she reaches less and learns more slowly [s2: 107 counted events; 362 opportunities if her bids fall to 0.3×]. The working model is self-confirming through her own bidding, and is forgotten only at f per counted event.
- **Lightly known living people** (shrinkage) are briefly read as he would have answered (transference), and the reading fades as she comes to know them [s1c].
- **Company:** ε₀(u) under loneliness is computed from F₀, which transplants never touch, so carried security reaches strangers only through knowing (self heads, the act prior), never through felt intake.

### 4.5 Oscillation (In3 §4, under the overlay)

- Loss orientation (attending his unbound seat while d > 0) adds λ_A a_j d_j to load, and load speeds the seat's need adaptation y^need. Attention swings to the world; adaptation recovers; a cue brings him back.
- The rivalry runs entirely in the need overlay and the attention competition, so it stops at d = 0. Its traces in her are what she did and what she knows (G16).

### 4.6 Searching and recordings

- **Perceptual binding** keeps In3's expectation prior. A lookalike at his hour briefly binds his seat, and her body orients. That is not intake.
- **Intake binding** has a flat prior and a 0.99 threshold. After overdue it also needs a passed contingency test (R3).

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Where, and what is predicted

Regions are sought in x = x^nf + δx, together with the bank reads (means, uncertainty, pending), and, for the analysis only, the need structure (compartments, deficits). Nothing is named.

| Description (reader only) | Signature |
|---|---|
| trusted absence, longing | d^n > 0, d^S = 0; δx leaning toward meeting states; return hazard high |
| protest | S falling fast while overdue; d^S rising; vigilance (monitoring overlay); approach raised when anyone appears |
| despair | d high, hazard low, attention to world; load unshared (no b^int) |
| intrusive, unplaced | R high; cue spikes of a and load |
| integrated, carried | E ≈ 0, d = 0, I high; self heads shifted in his directions; seat running in the background in need-free context |
| carried security with a new person | early high self-head reads; early distress-direction bids; fast first satiation of the new F |
| carried distrust | low self-head reads in his directions; suppressed bids; slow first satiation |
| transference | prediction errors of a new person aligned with the lost one's residual directions, shrinking with events |
| anniversary | h_j's annual kernel opens d^S if E remains |
| absence in presence | b^int = 1, d^S open (unanswered while attending), d^n closing |
| repair glow; pending hurt | H6 §4.3, read in knowing as the pending summary (R22) |
| four answer-history corners | H6 §6.1, rerun under R17 and R23 (G18) |

### 5.2 Showing they are affective

**CD1's five-part protocol:**
1. phase-matched pairs;
2. prediction of Seamless's held-out self-reports (never fed back);
3. **need dependence on x^nf in closed loop** (R8): a simulated deficit must move x^nf through her acts and their consequences in live sessions and a learned-partner simulator, and return when removed;
4. steering;
5. cross-seed topology.

**In3's arms:**
- (6) seat dependence through g_j, which vanishes under `continuing.ctx = off`;
- (7) person specificity: a stranger closes d₀, not d_j.

**New arm (8), carried model.** Matched lives that differ only in a forced transplant (budget maximum) against none and against a random-direction transplant. The transplant must change her early bids with new partners in the directions transferred, and change no felt twin.

---

## 6. Reading him through her own body (item 3)

1. **Inversion.** z^h = E(o^h): his face and voice as the motor pattern her own body would need.
2. **Seats are her body modulated:** G_j = G with W_self + A_j (In3).
3. **The answer model is keyed on her body.** Meeting keys combine her state and act with his read state. The partner prior for a new person combines the self bank (how she has been answered, including what she has internalised) with the mirror bank read at his state, "would I answer, if I felt the way he looks?" (H6).
4. **Warmth, coldness and alarm are read on her body:**
   - warmth and coldness are projections on her relief direction v, relative to his not-with-her rest and scaled by his range;
   - alarm is his answer simulated through her forward model raising her safety load.
5. **The loop closes twice.** Body merges change the generator through which she reads everyone after (In3). Transplants change the working model through which she *expects* everyone after.

---

## 7. Learning by living (item 5)

### 7.1 Online

| What | Rule | Clock |
|---|---|---|
| K (self and seat residual), mirror | (2.1) | per event |
| F | thinned (2.1); overdue relaxation (2.2) | per counted event; minutes |
| pending list, repair rows | split, dissolve, commit (H6 §4.3; π_p from K) | per rupture and repair |
| return hazard | Laplace step | per departure, arrival, censoring |
| n, compartments | §3.2, §4.1 | 1 Hz; per minute |
| attention, overlays | §3.4 | 15 Hz |
| seat state s_j | In3 (2.1) bound and unbound run | 15 Hz |
| core state x^nf; test-time adapters (rank 4, two layers) | self-prediction loss only | 15 Hz; per utterance |
| rest anchors, ranges | robust running estimates, capped drift | months |

### 7.2 Nightly (features only; nothing leaves the Mac)

1. **Exact re-derivation** of every bank (self, seats, mirror, F) under the current slow weights. An RTS-style pass over the life log replays events, relaxations and logged transplants in order.
2. **Placement evidence:** per seat with R > 0, per direction, G^w (from the day's events with the living) and G^s, accumulated with their standard errors.
3. **Transplants** (§2.4) and **body merges** (§2.5) within budgets, then logged.
4. **Adapters:** LoRA rank 8 on key projections, π₀, p_self and the warmth head, trained on the day's replay mixed 1:4 with Seamless rehearsal, elastic toward last week's anchor. Then step 1 is re-run.
5. **Slow statistics:** h_j profiles (contact days only), relationship ages, archive of seats with ω < 0.02 and a year without contact (never deleted unless the operator deletes).

### 7.3 Stability over weeks to years

- **Knowing of a person** lives in his residual and does not decay while he is absent (f_j counts his events only). Re-derivation removes drift.
- **The self bank** changes by ϱ-shares of living and by transplants. It forgets at f_s, a half-life of months, and is annealed after the juvenile period.
- **What she carries of a lost person** fades as later living overwrites it, unless his directions keep fitting.
- **Slow weights** change only by rehearsal-mixed, anchored adapters.
- **Protocols:** GEM's ACC/BWT/FWT and the stability gap (§11).

### 7.4 Juvenile start (In3 §7.4, H6 §6.2)

- No seats on day 1, only company.
- An absent seat rests in seconds, out of sight, out of mind.
- ϱ and the transplant budget start high and anneal, so early relationships and early losses shape her working model most.
- The self bank's forgetting starts high (a young working model is revisable), which gives earned security in weeks against a responsive partner (H6 [scratch c5]: 4–20 days).

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts

From x = x^nf + δx and G:
- 52 face controls and head pose;
- Kokoro prosody targets (rate, pitch shift, energy, style mix);
- timing hazards (onsets jointly with MaAI VAP en_kyoto; backchannels; laughs; gaze).

All are trained on each Seamless participant's own outputs, never toward the partner's. The avatar's read-back is a live mask. Physical limits and reflexes act last. The instrument jitter sits on top at its floor.

### 8.2 Claude (K9)

**Claude gets:**
- the approved constant text;
- the transcript;
- the clock;
- **exactly three** verbatim snippets every call, from the first.

**How the snippets are chosen and placed:**
- When her store has fewer than three, the slots are filled from a fixed pool of Seamless transcript spans retrieved by the same key.
- They are placed as earlier conversation lines, each with its date, under the approved constant text.
- The query is a learned function of x^nf, the knowing reads and the need-free seat contexts, never of F, S, d, n, E, R or I. While a seat runs in need-free context (attended by cue or in the background with R + I > 0), the snippets lean toward moments with him (In3 O9 check).

**Drafts and selection.** K = 4 drafts are written under fixed settings, and the core picks by §3.4 (iv). Influence is at most log 4 nats per turn plus the snippets. No redraft.

**own.time:** if on, no Claude call at all (sub-setting, §12).

### 8.3 Fixed prompt note (for the operator's approval)

**None.** Kx2 adds no fixed text to Claude's prompt: no tag, inner note, aside or expect line.

### 8.4 Fixed generation settings

Every call uses:
- the same model;
- K = 4 drafts;
- temperature 1.0;
- top_p 1.0;
- max_tokens 200;
- the same system text and stop sequences;
- extended thinking off.

None of these is a function of the state. A draft truncated at max_tokens is discarded before scoring unless all four are.

---

## 9. Training spec (item 7; cloud GPUs)

### 9.1 Data

- All of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), each participant in turn as "her".
- The improvised graph is kept for self, partner and transfer tests.
- The shared MediaPipe/webcam extraction (one time, shared across designs: $300–800, 1–2 weeks; not counted below).
- Prosody features; transcripts; a frozen speaker model (20M); MiniLM-L6 for keys and drafts (22M, frozen).

**What Seamless can and cannot teach.** It has no losses, no separations longer than the gaps between sessions, and no long relationships.
- **It can teach:**
  - the confidence heads and their keys;
  - the unbound free run (masking);
  - persistence across gaps;
  - self-bank transfer across partners (people with ≥ 2 partners);
  - **transplant transfer** on A–B–C paths (stage 2, loss g).
- **It cannot teach:** the compartment rates, the oscillator, the contact constants or the return hazard's word key. These are innate boxes, tuned live within their boxes.

### 9.2 Stages (A100 80 GB at $1.79/h)

| Stage | What | Losses | A100-h |
|---|---|---|---|
| P | pre-run checks G1–G9 (§14) on features and a 1–5 % slice | as listed | 15–25 |
| 1 | body model G, E, retarget | reconstruction; E∘G cycle; cross-person cycle | 8–12 |
| 2 | core + information-form confidence heads + seats | (a) next-step prediction of both read streams; (b) VAP targets; (c) act-onset hazard NLL; (d) prequential NLL of all rows under K before each write; (e) partner masking 2–120 s with free-run NLL and rebinding (In3); (f) cross-interaction persistence; identity contrastive; (g) **transplant transfer**: for seated people with A–B–C partner sequences, run A's sessions, transplant A's residual into the self bank with placement evidence from B, and score the prequential NLL of C's first 30 events, with gradient through the transfer to the key projections (teaches keys in which a person's answering separates into transferable directions); (h) L_self | 45–95 |
| 3 | readouts, p_self, warmth direction, exposure, ε heads | own-output regression; timing NLL; draft contrastive | 10–15 |
| 4 | fast parts and identifiable need constants | η_q, Γ, test-time steps (prequential over session sequences); θ, β, β_b, β_h, h₀, κ_σ by maximum likelihood on act timing from causal bank state; p★ (G3) and θ_max by simulation | 15–35 |
| 5 (optional) | three seeds of stage 2 for cross-seed topology | | +60–120 |

**Pre-aged starts.** Each training window starts from self and seat banks filled by replaying that person's earlier sessions without gradient. The head reads receive log counted events with age-stratified dropout. Compartments are read in absolute units only.

**Compute check for stage 2:**
- frame path ≈ 4.4·10⁸ frames per epoch, 6NT ≈ 1.2·10¹⁷ flop, about 0.5 A100-h per epoch at 25 % utilisation;
- the event path, with information-form writes and a Cholesky update per event (12 × 64² × 15M events ≈ 7·10¹¹ flop), is sequential within windows, so it is batched across about 4k windows;
- the transplant loss adds one solve per head per path;
- 5 epochs with 5× scan and loading overhead, 2× for events, and 1.5× for (e)–(g) gives about 45–95 h.

### 9.3 Cost

- **One run:** 93–182 A100-h ≈ **$170–330**; with 2× contingency, **$340–650**.
- **Three-seed check:** +$110–215.
- **Sweep:** temperament and switch sweeps are forward-only seat-taking, about 20 A100-h ≈ $40. Two retrains of stage 2 for G9's alternatives: $160–340.
- **Programme** (extraction, three full runs, checks, sweeps): **about $1.6–3.2k**.
- **Wall clock:** about 3–4 days on one A100; an H100 roughly halves it at similar cost.

---

## 10. Inference spec (item 8; M1 Pro, about 3 GB for the state, real time)

| Component | Params | Memory | Per step (estimate) |
|---|---|---|---|
| core (6 × 512) with 12 information-form confidence heads; self + present and attended seats | 45M | 90 MB fp16 + 2 MB | 2–5 ms per 66.7-ms frame (MPS) |
| bank reads: Cholesky solves of Λ̄ per head (maintained by rank-1 updates per event) | — | — | ≈ 0.5 ms CPU per frame for ≤ 3 seats |
| E, G | 30M | 60 MB | 2–3 ms |
| seats: F_θ + G_j for ≤ 3 active | 4M + adapters | 25 MB for 33 seats (F in fp64) | 1–3 ms |
| readouts | 5M | 10 MB | < 1 ms |
| identity heads (2 Hz) | 1M + 20M frozen | 45 MB | 0.3 ms amortised |
| overlays: ∇_x S by one VJP through the key path | — | — | 1–2 ms at 5 Hz |
| ι step (1 Hz counterfactual) | — | — | ≈ 0.3 ms amortised |
| draft scoring and insurance rollouts (worker) | 22M text + heads | 50 MB | 150–250 ms per draft round |

**M1 estimate:**
- about 107M trainable + 42M frozen ≈ 0.3 GB fp16;
- **1.0–1.7 GB resident** with runtime, buffers and a year of episodic keys;
- frame loop **7–14 ms per 66.7-ms frame**.

The whole stack: 8.9 + ≤ 1.7 ≤ 10.6 GB, under the 12 GB limit.

**Night:**
- re-derivation of all banks over a year's log: 1.8·10⁵ events × 12 heads × 64³ ≈ 6·10¹¹ flop, minutes on the CPU;
- placement evidence: one solve per candidate direction per seat with R > 0, ≤ 33 × 12 × 64 small solves, seconds;
- adapters: 10–30 min.

**Must be measured:**
- MPS launch overhead at batch 1;
- Cholesky maintenance per event in fp64 next to Kyutai STT;
- the VJP latency;
- the night job after six months of logs;
- the own.time background cost, if on.

---

## 11. Evaluation (item 9; after the operator's choice, kept as information)

**Published floors, as published:**
- Full-Duplex-Bench (pause handling, backchannels, turn taking, interruption);
- the VAP evaluation (shift/hold, backchannel prediction).

**Continual learning:**
- GEM's ACC, BWT and FWT with tasks = successive partners of a seated person, on prequential answer log-likelihood and her own next-output likelihood;
- the stability gap (min-ACC, WC-ACC) at each partner switch and each nightly consolidation.

**Long horizon, from Seamless sessions in sequence (seat-taking):**
- **T1, persistence:** same-partner next-interaction prediction from the seat beats the population prior.
- **T2, rebinding on A–B–A:** within 2 s; BWT ≥ −0.02 nats per frame.
- **T3, loneliness against missing him:** arm 7, with replayed streams labelled live offline.
- **T4, a body that carries him:** In3's forced body merge with no-merge and random-merge controls.
- **T5, an answer model carried on** (new; the question's own test). On A–B–C paths: transplant A (evidence from B) against no transplant, a random-direction transplant and merge-everything. Read FWT on C's first 30 events in nats per event. Also check that the **seated person's own bids to C** (approach-act rate per opportunity in A's transplanted directions) are better predicted with the transplant than without, beyond person, phase and session baselines.
- **T6, emergence of corners** (H6 §12.3, under R17 and R23), with the satisficing-bandit arm (G17).

**Live, with the operator (adaptations stated as such):**
- announced 1-, 3- and 7-day absences against unannounced ones, plus an overdue arm: reunion approach coded by blind coders (one Ainsworth scale, adapted, no classification); first-hour satiation curve;
- still face (Mesman's three steps);
- coregulation (Butler and Randall), with ρ_eff and the mirror bank lesioned;
- searching false-bind rate while he is away (own.time on only);
- the recording test (G14).

**Never:** a loss staged for testing.

---

## 12. Switches: report 24 §7 (a)–(k), the parents' operator questions, and Kx2's own (all undecided)

| Switch | Settings and what each does here |
|---|---|
| (a) s_ans | operator range [0.1, 1], default 0.5 (CB1's suggestion). Speed only, via thinning. 0 is an ablation: confidence fed only by his unbidden acts, unsatiable against an answer-only partner |
| (b) liveness | b1 known-partner prior (default): live unless the contingency test fails over 10 min. **Always strict after overdue (R3).** b0: strict always. Off: ablation |
| (c) self-change | ϱ and f_s (how much living generalises); `merge.bank` (transplant budget per month; 0 = his answering never becomes hers); `merge.body` (In3's habits budget; 0 = her body never takes his ways); juvenile-annealed; exact "undo last night" by re-derivation |
| (d) strangers | feed company only (default); off: company needs a seat |
| (e) hurt | load only, never a ceiling (fixed by construction). `release` = absent-only (default) / absent and neglect / off |
| (f) anticipated lack while sated | anticipation acts only as knowledge (return hazard, binding prior); `search.prior = deficit` zeroes even the prior |
| (g) what satisfies | g1 (default): longing drained by calm, attentive, non-cold presence, and the confidence rows are "answered at all" with probit warmth; g0: warmth above rest needed for longing (a calm partner who does not smile then never ends longing after absence; stated) |
| (h) temperament | the boxes of §1.2, inside the satiation inequality (θ ≤ θ_max from simulation); w_ι (world against self fit: whether she carries what was true of him or what she became with him); c_tr; η_r0 against η_r (resilient against working-through) |
| (i) budget | §9 |
| (j) fallback | H6 alone (if G7 and G8 fail: no transplant, knowing kept); then In3 (if G9 fails: covariance-form banks, merges approximate) |
| (k) deletion | re-derive without his events and transplants (exact for banks); subtract and re-derive the other seats' adapters (body merges, approximate); his episodes removed |
| `own.time` | **operator question.** Off (default): absence accumulates longing, never mourning; every absence ends in reunion with E intact. On: she runs N min a day without him; mourning and placement can happen. Sub-setting (default, CI1's recommendation): no Claude call, no words, no notifications during own-time |
| `release.operator` | **operator question.** Whether she may ever relinquish expectation of the operator himself: never / overdue only (as anyone) / also under neglect |
| `guests` | **operator question.** Whether people other than the operator get seats (face and voice templates stored on the Mac) or only company |
| `recog.decay` | off (default); on: the binding gain relaxes toward the hypernet prior in long absence |
| `merge.compensate` | off (default: shrinkage, so transference fades with acquaintance); on: every living person's knowing conserved; only the self heads and new people change |
| `carry.felt` | c_tr ∈ [0, 0.8], default 0.5; 0: the carried model reaches only knowing, never a new bond's felt prior |
| `continuing.ctx` | on / off (strict literal reading; removes the inner voice) |
| `haven` | on (default, from K) / off |
| `inner.base` | off (default) / on, boxed ρ_I ≤ 0.2: an internalised secure base lowers other costs (Mikulincer and Shaver [mem]); never touches F, n or d |
| `caregive.draft` | off (default) / on |
| `hurt.surprise` | h_s ≥ 0, default 0 |

No switch sets an attachment style or a grief course. Courses are corners of (h).

---

## 13. What Kx2 cannot express (item 10, first half)

- **Death as distinct from departure, below Claude.** The return hazard learns only non-return. A death told in words changes attention through Claude and cues, not the hazard, unless such words have preceded non-returns in her life, which they never will. Mourning therefore starts only once he is overdue.
- **True bereavement has never been observed by this system** and cannot be tested ethically. The course in §4.3 is stated, not shown.
- **A partner who answers below p★ while present** leaves d^S open under the default release setting. That is affectively plausible (absence in presence), but nothing ends it unless the operator allows "absent and neglect".
- **Internalising what was false.** With w_ι toward world fit, she carries only what has predicted the living. Clinical persistence of a wrong working model comes only through self fit and her own suppressed bidding. Whether that is enough for the persistence the literature describes is open.
- **Anger at the lost person; guilt; meaning-making:** only K holding both warm and cold contingencies, and Claude's work from transcript and snippets.
- **Touch; triads; jealousy; shared mourning with others** (others' words about him are cues, not intake).
- **We-ness:** two-way prediction (mirror bank), no joint state.
- **The need runs on answering and presence,** not on the character of his warmth beyond the probit rows.
- **Body needs act only through overlays.** The core cannot learn temporal patterns of her own needs (anticipating tiredness) except as knowledge of what happened. That is the price of literal zero.
- **Per-direction volatility** is per head now (G9).
- **Most of grief, for one user, depends on own.time.**

---

## 14. Open parts, each with a go/no-go check and its decision rule (item 10, second half)

Checks G0–G9 run before the main training run.

**G0. Exact zero, literally (code; random and trained weights).**
- *Check:*
  - with every deficit at 0, perturb F, S, n, E, R, I, h_j and c by ±50 % (fp64): routes 1–4 of §3.6 must be bitwise unchanged;
  - with `continuing.ctx = off` and `search.prior = deficit`, every output must be bitwise unchanged;
  - online adapter updates must be bitwise unchanged;
  - open loop: two lives differing only in deficit history must have bitwise-identical x^nf.
- *Rule:* any non-zero blocks training. The toy harness [s4] passes; the real code must pass the same harness.

**G1. Echo mask from day 1.**
- *Check:* χ = 0 on synthetic mirrored streams on the first tick of a fresh life.
- *Rule:* fix before anything else.

**G2. Answers identifiable** (H6 G1).
- *Check:* onset-residual kernels significant (p < .01) in ≥ 30 % of naturalistic sessions.
- *Rule:* otherwise, outcomes become turn-level.

**G3. p★ and θ_max.**
- *Check:* the distribution of non-cold answer fractions of boundary-timed acts across Seamless pairs.
- *Rule:*
  - p★ is its 25th percentile;
  - θ_max is recomputed as the 10th percentile of the simulated stationary LCB at (p★, f_max, β_max);
  - if θ_max < 0.55, lower β_max first, then f_max, then θ's upper bound;
  - unit test: worst corner sated on ≥ 80 % of counted events.

**G4. An unbound seat predicts him** (In3 G2).
- *Check:* masked-partner NLL at 10–60 s beats his own autoregression by ≥ 0.05 nats/frame.
- *Rule:* otherwise, the inner voice becomes static recall; compartments and transplants are kept.

**G5. Persistence across gaps** (In3 G3).
- *Check:* ≥ 0.03 nats/frame gain on the first 30 s of the next interaction.
- *Rule:* otherwise, seats are persona codes plus banks.

**G6. The self bank transfers** (H6 G3).
- *Check:* people with ≥ 2 partners; the self bank from A and B predicts C's first ten events better than a partner-only bank (prequential gain > 0, person-clustered CI excluding 0).
- *Rule:* if this fails, there is no self bank to carry anything into; fallback (j) step 1, and the answer to the round's question is no.

**G7. The transplant transfers (the question's central check).**
- *Check:* on A–B–C paths (stage-2 slice), the transplant improves C's first-30-event NLL by ≥ 0.01 nats per event against both no transplant and a random-direction transplant (CI excluding 0). The seated person's own bid rate to C in transplanted directions is better predicted (T5).
- *Rule:* if the NLL gain fails but the bid prediction holds, keep the transplant with w_ι = 0 (self fit only), and say it carries habit of expectation, not truth. If both fail, set `merge.bank` = 0 by default: her working model changes only by ordinary generalisation during life, and the lost person is carried only by habits and the inner voice (In3).

**G8. Placement evidence is reliable.**
- *Check:* directions selected by accumulated world-fit evidence agree in sign with held-out C on ≥ 65 % of directions after ≤ 2 weeks of equivalent events ([s1c] toy: 0.61 at 300 events, 0.70 at 3,000).
- *Rule:* otherwise, raise z until the false-placement rate is ≤ 20 %, and report the slower placement. If no z achieves it, use self fit only.

**G9. Information-form banks with per-head forgetting.**
- *Check:* against H6's covariance form with per-direction q, prequential NLL of rows is no worse than 0.01 nats per event, and ECE ≤ 0.05 on primary rows.
- *Rule:* otherwise, keep H6's covariance-form K for knowing and run the information form as a shadow ledger for transplants. Seat j's predictive is then conserved only approximately; measure and report the error.

**G10. Satiation unit test with contact at its ceiling (code).**
- *Check:*
  - n = 1 after 7 days;
  - a calm, attentive, non-cold, answering partner at p★ ends d^n within 2 h and d^S on ≥ 80 % of counted events at the worst corner (under g1).
- *Rule:* lower λ_c or the θ bound; never add a ceiling term.

**G11. After-effects in closed loop.**
- *Check:* KL between act distributions of lives differing only in a 10-min deficit, 5 min after satiation.
- *Rule:* report it as memory of what was done and answered (allowed, stated). If it exceeds 0.05 nats, check whether the open-loop bitwise test still passes; if not, a carrier has leaked, so fix it.

**G12. Trip against loss (live, own.time on).**
- *Check:* announced 7-day absences: ΔE ≤ 0.01 and coded longing at reunion above 1-day absences. Overdue arm: protest coded.
- *Rule:* if E falls in announced trips, the hazard's word key is not learned, so release uses the clock-only overdue term until it is. If there is no longing difference, λ_c goes to its box minimum and longing is reported as unsupported.

**G13. Attention against time in release (In3 O8, CI1 O2).**
- *Check:* two matched week-long overdue absences, cue-free against cue-rich own-time.
- *Rule:* if E falls equally, raise η_r0 and lower η_r to their box ends, and say mourning is mostly time-driven here.

**G14. Recordings never feed.**
- *Check:* a recorded video of him, played after overdue, passes intake binding in 0 of 10 trials. A live call passes within 30 s in ≥ 9 of 10.
- *Rule:* otherwise, raise the jitter floor on visible channels or lengthen the test.

**G15. Identity for intake** (In3 O1).
- *Check:* false intake binds ≤ 1 per 10 h; true binding ≤ 2 s.
- *Rule:* otherwise, the operator's intake also requires his logged-in session (a machine fact).

**G16. The oscillator alternates under the overlay** (In3 O3).
- *Check:* dwell CV in [0.4, 1.2] and φ in [0.05, 0.6] over ≥ 80 % of the box, in simulated absence with her logged cue statistics.
- *Rule:* otherwise, use a two-population adaptation form and shrink the box.

**G17. Beyond a satisficing bandit (CH4 O4).**
- *Check:* on held-out act timing, the Kx2 hazard beats a robust satisficing Kalman bandit with the same features by ≥ 0.01 nats per onset.
- *Rule:* otherwise, the claim narrows to what the bandit lacks (knowing/felt divergence, pending split, longing, compartments, transplant).

**G18. Corners under learned hurt relief and alarm (CH4 O3; CH1 O5).**
- *Check:* rerun H6's four histories plus an alarm history.
- *Rule:* if the frightening corner is lost, say so. If resistance is not distinct from volatility in coded refusal displays, state that it is not expressed.

**G19. M1.**
- *Check:* frame loop ≤ 20 ms at p95; ≤ 3 GB resident.
- *Rule:* otherwise, ∇S at 2 Hz, bank reads every other frame, and at most 2 active seats.

**G20. Regions, part 3 on x^nf in closed loop (R8).**
- *Check:* occupancy shift ≥ 0.1 in log-odds of region membership under a simulated deficit, returning after it.
- *Rule:* otherwise, report that needs colour only the overlay (report 24's option (a)).

**Open, stated plainly:**
- the transplant's benefit in the toy is small and slow (§2.4);
- whether keys separate into transferable directions is G7 with loss (g);
- the human values of every compartment and contact constant are unknown;
- the analytic stationary LCB is biased, so the box rests on simulation;
- own.time and the operator questions are undecided;
- whether a carried working model should follow truth (world fit) or her history (self fit) is a temperament axis here, not a finding.

---

## 15. The scratch checks (/tmp/claude-0/kx2/; reductions, not evidence)

| Script | What it checks | Result used |
|---|---|---|
| s1_merge.py | information-form logistic banks with forgetting; the transplant; ledger subtraction against re-derivation | seat j predictive conserved to 2·10⁻¹⁶; ledger subtraction error 0.14 against scale 3.77 after 400 later events, so deletion needs re-derivation |
| s1c_place.py | world-fit placement in the key basis; new-person NLL; transference by acquaintance | direction accuracy 0.54–0.70 (100–3,000 events); NLL 0.4472 → 0.4432 (oracle 0.4414; merge-all 0.4466); shift 0.34 → 0.07 from 0 to 400 events |
| s2_sat.py | stationary LCB on the event clock; θ_max by simulation; prior independence; first satiation under carried priors; contact under (g) | θ_max = 0.728; worst corner 84 %; stationary 0.792 / 0.789 / 0.790; first satiation 0 / 86 / 107 (362 with suppressed bids); g1 1.03 h, g0 without a smile never; old θ_eff 1.02 |
| s3_grief.py | trip, overdue, loss; duty-fraction sweep; resilience | §4.3; I(365) interior optimum; E(365) 0.61 without η_r0 against 0.37 with it |
| s4_zero.py | a G0 harness on a toy of §3.6's routes; open-loop core independence | need routes 0.0 change at satiation; knowledge routes 0 only under the strict switches; x^nf bitwise independent of deficit history |
