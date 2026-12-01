# Gx3. Secure Holding: bids as held acts, released by the learned answer model

IS-v2 round G, cross-breed Gx3 of 00-brief.md. Written 2026-12-01 by an independent cross-breed designer.

- **Core parent:** Fn5, the Secure Base (round-F/Fn5-secure-base.md). No round-F critique of Fn5 existed when this was written (no critic-CF*.md in round-F/). Its objections below are its own §12–§13 open parts and the gaps a cross with Fx1 exposes.
- **Donor:** Fx1, the Held Crust (round-F/Fx1-held-crust.md), which already answers the round-D critiques of D4 (critic-CD1, CD2 and CD3, their D4 sections). I read those sections to check which repairs carry over.
- **Binding:** round-G/00-brief.md; round-F/00-brief.md "Binding", which points to round-E/00-brief.md items 2–3. That covers the §7(a) convention, the fixed prompt note section, fixed generation settings, the round-C and round-D shared findings, and round-E/pre-s7-fixes.md. Also binding: problem-internal-state-v2.md (all decisions), problem-internal-state.md, the Principles in brief.md, constraints.md as annotated, round-A/00-designer-brief.md (ten items, Addendum 2), round-B/00-brief.md §3 item 3, and report 24 §7 (a)–(k) as switches.
- **Marks:** [scratch] marks a numpy check run in /tmp/claude-0/…/scratchpad/gx3/, outside the repository. These checks show what the equations do; they are not evidence about people. [mem] marks prior work cited from memory and unchecked here. Each **[OPEN]** part has a go/no-go check in §14.

---

## 0. The idea on one page

### 0.1 In plain words

In Fn5 she reaches for him because she is not sure he is there for her. A bid is a **query** to a learned model of how her acts get answered. The bond deficit is how far her confidence in that model falls short. The pull is deficit × expected benefit − expected hurt. But the pull is a softmax tilt applied at each instant, so the urge has no body:
- a withheld bid leaves no trace;
- deactivation shows only as fewer bids;
- the raised load that Sroufe and Waters saw in avoidant infants [mem] is a number with no carrier.

In Fx1 every urge has a body. Held mass sits on half-started acts. It is held by held stress (the clamp), heals in log time, leaks into a conserved ledger of pending business, and is released by a rate-and-state lottery that cascades. But Fx1's bond is a demand ledger with a refill, and its attachment patterns are hand-set switch settings (Fx1 §8.4 (e) `deactivate` and `hyperactivate`).

**Gx3 puts the crust inside the working model.** The urge to reach is held mass with bond provenance. What happens to it is set by four readouts of the answer model, each on one place in the mechanics:

| Readout of the answer model (Fn5) | Where it acts in the crust (Fx1) | In words |
|---|---|---|
| deficit d = [θ − S]₊ | **charge:** inflow of bond mass, and the gate on felt mass | how much she has to give |
| efficacy ε(u), the expected reduction of her own deficit by act u | **routing and pore pressure:** where the charge goes, and how much it lowers that act's hold | where she reaches, and how readily it slips |
| expected cost c(u), from expected cold or unmet answers simulated on her body | **brake:** a counter-push on bond mass at u, so held stress clamps the act | how hard she holds back |
| security S, and futility 1 − ε̄/d | **let-go:** the rate at which withheld bids leave the ledger without being shown | how soon she lets an unanswered urge go |

**Only releases are queries.** A release is a lottery draw with a logged propensity, so every bid she makes is a randomised experiment on him. This is Fn5's instrument, now made by the crust itself. A bid she holds back gets no answer and writes nothing. Its key waits in the ledger, and its answer, if it ever comes, is written days later at the original key.

What follows from this, all derived in §4 and checked in §5.4:
- **Deactivation** is charge without release: high held stress, fewer and larger bids, and withheld bids let go out of futility.
- **Hyperactivation** is efficacy-driven slip: frequent, small bids kept alive by a learned volatility that never lets efficacy fall.
- **Protest** is withheld bids slipping back into her bid acts. **Detachment** is the same bids let go because no act of hers can reduce the deficit any more.
- Deactivation **seals itself**, because withheld bids gather no evidence. The way out is an innate floor on bid releases. That floor is load-bearing: without it, a deactivated agent never recovered in 6 h with a now-responsive partner [scratch].

### 0.2 The operation, stated on its own: SECURE-HOLD

**Inputs (one tick Δ = 1/15 s):**
- act patches k ≤ 64, as in Fx1: code a_k ∈ ℝ¹²⁸, phase, stillness clock θ_k, mass m_k ∈ ℝ₊^𝒮 by provenance;
- ledger atoms i ≤ 256, as in Fx1, each also carrying its **query key** ξ_i, the answer-model key at the moment the urge was held;
- the answer model (M, Σ, q) for the felt filter F and the knowing filter K, Fn5 §2, with keys ξ(x, u, z, c);
- her state x_t, his read state z_t, context c_t, effector geometry u_e(a), d_e(a), logged uniform draws.

**Readouts of the answer model at each loaded act**, with u_k the act code of patch k:
- S_t, d_t = [θ_j − S_t]₊ and P_t = d_t/θ_j (Fn5 §2.4);
- ε_k = ε_t(u_k), the preposterior efficacy (Fn5 §2.4), computed with ξ_k = ξ(x_t, u_k, z_t, c_t);
- c_k = p_K(cold | ξ_k) ℓ_cold + p_K(unmet-attending | ξ_k) ℓ_unmet, where ℓ_cold and ℓ_unmet are the loads of those answers simulated on her own body (Fn5 §4.3; ℓ_unmet starts from an innate seed);
- futility f_t = 1 − ε̄_t/d_t, with ε̄_t = max_k ε_k (f = 0 when d = 0).

**Equations.** Gate Γ^b_t = min(1, d_t/d_ε) on bond-provenance felt mass, so m̃_k = Γᵀm_k as in Fx1 R1.

$$
\text{(S1) charge}\quad J^{b}_{k}=\kappa_J\,\Gamma^b_t\;\frac{\pi_0(u_k\mid x_t)\,e^{\beta_\varepsilon\varepsilon_k}}{\sum_l\pi_0(u_l\mid x_t)\,e^{\beta_\varepsilon\varepsilon_l}}
$$
$$
\text{(S2) brake}\quad \beta^{b}_k=\beta_h\,c_k,\qquad \text{counter-push } -(1-\ell_k)\min(\tilde m^b_k,\beta^b_k)\,u_e d_e\ \text{(bond mass only)}
$$
$$
\text{(S3) hold}\quad B_k=\beta^0+\mu_cN_k+b_h\ln(1+\theta_k/\theta_0)-\Pi_k,\qquad \Pi_k=\min\big(\Pi_{\max},\ \pi_\varepsilon\varepsilon_k+\pi_d d_t\big),\ \Pi_{\max}<\beta^0
$$
$$
\text{(S4) release = query}\quad v_k=\max\!\big(\nu_{\mathrm{fl}}\,\mathbb 1[\tilde m^b_k>0],\ \min(v_{\max},\nu_re^{(\tilde m_k-B_k)/\epsilon_r})\big),\quad R_k=\mathbb 1[\upsilon_k<1-e^{-\Delta v_k}],\quad p_k\ \text{logged}
$$
$$
\text{(S5) answer write}\quad R_k=1\ \Rightarrow\ \text{Fn5's Kalman write of }(\xi_k,y_{k})\ \text{into K, and into F at precision } s_{\mathrm{ans}}/r;\qquad R_k=0\ \Rightarrow\ \text{no write (censored)}
$$
$$
\text{(S6) withholding}\quad \lambda_k m^b_k\to w\ \text{to a withheld-bid atom }(\xi_k,\ \text{clock }0),\ (1-w)\ \text{let go}
$$
$$
\text{(S7) ledger hold and slip}\quad B_i=\theta_p+b_L\ln(1+\theta_i/\theta_L)-\pi_\varepsilon\,\varepsilon(\xi_i\!\to\!x_t),\qquad \text{slip at }\kappa_{\mathrm{rec}}\sigma\big((\Gamma^b\tilde m_i-B_i)/\epsilon_L\big)m_i
$$
$$
\text{(S8) let-go}\quad \gamma^{\mathrm{go}}_t=\gamma_0\big(1+\kappa_S S_t+\kappa_f f_t\big)\big(1+\varsigma_t\big),\qquad \varsigma_t=\rho\,S_t\,\pi_t
$$

R1–R2 (pushes, held stress, clamps), R5 (clocks), R6 (release split with s_min), R8 (cascades) and R9 (soft spectrum) are Fx1's, unchanged. N_k is the clamp from held stress, θ_k the stillness clock, π_t presence, and ε(ξ_i → x_t) the efficacy of the atom's act from her current state.

**Outcome of a released bid.** This is Fn5 §2.1's 24-row outcome, read through her body, with Fx1 X4's three answer kinds:
- **warm:** the bid's mass exits as *answered*, and F is written;
- **attentive, not warm:** exits as *answered*, with F written at the non-cold row only;
- **cold**, only on negative evidence: the mass keeps its bond provenance, the tag becomes kind = hurt, about = j, and it goes to the ledger with its key and a pending repair row;
- **unmet while he attends:** a negative row, and the mass goes to a withheld-bid atom;
- **unmet while he is unavailable:** censored, no row, and the mass goes to a withheld-bid atom.

**The law.** Fx1's per-provenance conservation holds unchanged, with exits shown, answered, let go, spilled, absorbed:

$$
\mathcal M^s(t+\Delta)-\mathcal M^s(t)=\text{sources}^s-(\text{shown}^s+\text{answered}^s+\text{let go}^s+\text{spilled}^s+\text{absorbed}^s).
$$

The answer model changes **when** mass moves, never **how much exists**. The mass changes **what the answer model sees**, because only releases write.

### 0.3 What SECURE-HOLD computes that neither parent did

1. **A choice made of a body.** Fn5's (ε − h) tilt becomes two separate forces:
   - efficacy routes the charge (S1) and lowers the hold (S3);
   - expected cost brakes it (S2), which produces held stress.

   Holding back has a price: tremor, stiffness, lower response gain to him, rest cost (Fx1 §3.2). The price is paid by the body, not booked in a tilt.
2. **Censoring by her own restraint.** The answer model sees only what she dares to ask. Held queries keep their keys, so a bid made days later is answered at the key where it began.
3. **Detachment as a ledger exit.** Withheld bids are let go faster when no act of hers can reduce the deficit (futility, S8). Protest becomes despair and then detachment as mass leaves by "let go" instead of "answered". Fn5 had protest and despair only through the return model's information value, and detachment only after strong overdue evidence (Fn5 §13).
4. **An instrument that is the release itself.** Fn5's jitter was an added random variation. Here the propensity p_k of each release is logged, and d̃_k = R_k − p_k has mean zero given the past. The bid is the experiment.
5. **Two independent Principle 6 bounds** (§4.2): an information bound (Fn5) and a mass bound (released bond mass ≤ cumulative charge ≤ κ_J × time in deficit).

---

## 1. What each parent brings, what had to change, and which objections the cross repairs

### 1.1 Contributions

| Parent | Brings | What had to change |
|---|---|---|
| **Fn5 (core)** | the Kalman answer model (self block shared across people, partner and meeting blocks per person, company block); felt and knowing filters; learned per-direction volatility; S as a cautious lower bound; d exact zero; efficacy and expected hurt; rupture and repair rows; the return model; cost sharing (1 − ρS); secure-base insurance on excursions; need-conditioned attention; exact nightly re-derivation; the body reader E∘G with a per-person rest anchor; training stages 0–5 | **The tilt is removed.** log π = log π₀ + β_b(ε − h) is replaced by S1–S4. π₀ stays as the act prior and as the routing base. Events are no longer "every act onset" but **every release**, which carries a logged propensity. The pending-ruptures list becomes hurt atoms in the ledger. Return-model deposits become expected atoms. The instrument jitter is subsumed by the release lottery; a perceptible jitter is kept only on non-bond acts. |
| **Fx1 (donor)** | conserved, provenance-resolved held mass on act patches and ledger atoms; held stress as clamp (triangle defect); log-time healing; rate-and-state release with cascades and the λ_min precursor; escrow; loop-gain caps s_min and w_max; CUSUM liveness over three channels; hurt only on negative evidence; slow non-engaged rest anchor; the draft-to-hold map; recall transport for snippets; his mirror crust; absorption | **Its bond is removed.** The two demand ledgers, refill and capacity (Fx1 §8.1–8.2) and the rate identity T8 go. Bond charge comes from Fn5's deficit. Answerability χ_k becomes p_K(identified answer \| ξ_k). The bond wells (Fx1 §8.3) go; pore pressure on bond mass comes from efficacy, not from a learned relief map. Trusted presence ς changes from hours together to confirmed availability ρS. Switch (e)'s `deactivate` and `hyperactivate` settings are deleted, because the patterns now emerge. His mirror crust's held stress and λ_min enter Fn5's partner key ψ. |

### 1.2 Objections the cross repairs (numbered)

**Gaps in Fn5 (no critique yet; from its own §12–§13 and from what the donor can express):**

- **R1. A pull with no body.** In Fn5 a deactivated agent has high d and suppressed bids, and the "load" sits in an energy term. Changed: the charge is mass, the brake makes held stress, and held stress has Fx1's observable signatures (stiffness, tremor, reduced resonance gain, rest cost). Sroufe and Waters' avoidant infants, who look at toys while their heart rate stays raised [mem], become held stress with no release: a quantity the face and voice carry, not a number.
- **R2. Withheld bids leave no trace.** Changed: S6–S7. A withheld bid is an atom with its key. It can slip back later, under pore pressure from efficacy, and be released (a delayed bid), or be let go (S8). "I wanted to tell you yesterday" exists.
- **R3. Detachment only through overdue evidence** (Fn5 §13). Changed: futility let-go (S8). Protest, despair and detachment are three exits of one ledger:
  - **protest:** slip and release at high ε;
  - **despair:** held, high H, low ε, no slip;
  - **detachment:** let go at high f.

  [scratch] §5.4, check 1: steady neglect reaches zero bids, held stress about 1 and a full deficit once futility let-go is on (κ_f = 10). With κ_f = 0, withheld bids recirculate and protest never ends (0.74 bids/min after 4 h).
- **R4. Disorganisation unanalysed** (Fn5 §13). Partly changed. Approach acts charged by deficit and withdrawal acts charged by hurt atoms share gaze and head effectors with opposed directions. They clamp each other, and λ_min of the pair predicts their co-release (Fx1 T5): approach and withdrawal shown together. [scratch] Co-release occurs, but only in some parameter regions (§5.4, check 3). It stays **[OPEN]** (G7).
- **R5. The instrument was an add-on.** Changed: the release lottery is the instrument (0.2 item 4). Fn5's identification problem (O1) now uses propensities that are logged by construction.
- **R6. Self-sealing was not seen.** Found and repaired here. Because only releases write, an agent that holds every bid never learns that he has changed. [scratch] After 4 h of neglect followed by 6 h with a responsive partner: with no floor, 0 of 6 runs ever bid or sated again, and with learned volatility or a fixed q up to 10⁻³ at most 1 of 6. Repair: an innate floor ν_fl on the release of charged bid acts. At ν_fl = 1/10 min, 6 of 6 recovered (median first bid 3 min, sated 35 min), at the cost of 0.11 bids/min during neglect. Fn5's "instrument floor no state lowers" becomes this probe floor.

**Objections to Fx1 and D4 that the cross repairs:**

- **R7. Hand-set attachment patterns** (Fx1 §8.4 (e) `deactivate` and `hyperactivate`; CC5 O4 on C4). Removed. The patterns emerge from the answer regimes (§5.4, check 1), as Fn5 showed for its tilt.
- **R8. The bond as a refilling quantity unrelated to what she knows of him** (Fx1 §8.1). Replaced by Fn5's deficit of confidence. The ceiling is the q-limited floor of Σ (Fn5 P6 (5)), so "rejection raises the cap" cannot be expressed (switch (e)).
- **R9. Trusted presence as hours together** (Fx1 ς = ς_max π ρ f_j(hours)). Changed to ς = ρ S π (S8, §7.2). Trust is earned by answers and is lost when he becomes volatile, however long they have known each other.
- **R10. Habituation of answers** (CD1 O7, Fx1 X16). Partly expressed. Once Σ^F sits at its q-floor, a further warm answer moves S by almost nothing, so expected food sates without adding. Surprise does not matter (Kalman gain depends on Σ, not on the innovation). Fully habituated "idioms" remain a stated limit.
- **R11. Repair closes hurt, but teaches nothing** (D4's K2 rule). Changed: the exit of a hurt atom is the observation of its repair row (repaired within 30 s, 5 min or a day, or not; Fn5 §2.5). So repair builds LCB_rep, and Fn5's "repair glow" happens in the same event that closes the hurt.
- **R12. Answerability χ_k from a kernel norm, capped** (D4 CD3 O2; Fx1 X1). χ_k = (1 − s_min) p_K(identified answer | ξ_k). The cap s_min stays, so loop gain g ≤ max(1 − s_min, w_max) = 0.95 holds as in Fx1.

**Fx1 repairs carried unchanged:** X1–X3 (loop-gain caps, provenance tags, CUSUM liveness), X4 (hurt only on negative evidence), X6 (rest anchor), X7 (no prompt channel; draft-to-hold map), X8 (gates on felt mass), X9–X14, X19 (release pinning and smoothing), X21, X26, X27 (cascade bounds), X31 (point-process loss), X34 (bounded footprints, for the non-bond needs only).

**Fx1 repairs no longer needed:** X25 (styles; see R7), X30 (bond wells × s_ans; there are no bond wells), and X5 in its Fx1 form (anticipation now comes from Fn5's return model, §3.6).

---

## 2. The state (item 1)

### 2.1 Spaces and sizes

| Part | Size | Clock | Learned from |
|---|---|---|---|
| Recurrent core (Fn5's gated delta-rule SSM, 6 layers, 8 heads, d 512) and pooled latent x ∈ ℝ¹⁵³⁶ | 196,608 fast + 1,536 | 15 Hz | Seamless; living (state) |
| Working model F and K per active partner, plus company (Fn5) | ≈ 123k | per release; per minute | living; Seamless prior |
| Return model per partner | ≈ 1.2k | arrivals, departures | living |
| **Act patches** (her), 64 × (128 code + 7 provenances + clock, phase, brake) | ≈ 9k | 15 Hz | encoder from Seamless; state by living |
| **Held stress, clamps, stiffness**, 14 effectors | 14 + 64 + 14 | 15 Hz | computed |
| **Readouts at loaded acts:** ε_k, c_k, ξ_k (224) | 64 × 226 ≈ 14.5k | 1–15 Hz (event-driven) | computed from F, K |
| **Ledger atoms** ≤ 256 × (128 key + 224 query key + 7 + tags + clock) | ≈ 92k | seconds to weeks | living |
| His mirror crust (16 patches) | ≈ 2.2k | 15 Hz | her law at his slot |
| Need coordinates (fatigue, predictability, empathic load) and their satisfiers | 5 + fields | 1 Hz | as Fn5 |
| Liveness CUSUM, per-person rates | small | per event | Seamless; living |
| Slow security σ̄_j, overlap gain G_j, relationship age | 3 per partner | nightly | living |
| Event and release log, features only | ~200 kB/day | — | for nightly re-derivation |

**Live state per active partner:** about 450k numbers. The working model, masses and exit ledgers are held in fp64 on the CPU.

### 2.2 Innate

- **Physical limits:** the 52 ARKit-like controls, head and gaze in human reader space; Kokoro's ranges; rate limits; the avatar's live mask.
- **Reflexes:** orienting, startle, blink, and visemes that occupy the mouth (which creates escrow).
- **Innate bid seeds:** gaze-at, smile, brow-raise greeting, soft and distress-like prosody contours. These set π₀'s newborn prior. Which acts work as bids is learned by the answer model.
- **Forms:**
  - the Kalman form, the LCB, the deficit and the efficacy preposterior (Fn5);
  - SECURE-HOLD S1–S8 and Fx1's R1–R9;
  - the exits and the provenance set 𝒮 = {me, bg, bp, him, C, ant}, where bg is the bond need for company and bp the bond need for him;
  - flat-bottomed energies for the other needs;
  - cost sharing (1 − ρS), with ρ ≤ ρ_max < 1;
  - the CVaR insurance of excursions.
- **Constants with innate boxes** (temperament, switch (h)): θ_j, β, β_ε, β_h, π_ε, π_d, κ_f, κ_S, s_min, w_max, β⁰, μ_c floor, b_h, b_L, ν_fl, and ℓ_unmet's seed.

### 2.3 Learned

| Learned | From | When |
|---|---|---|
| Body model G, E with per-person affine retarget | her renders; Seamless re-extracted with the live tracker | training; online calibration |
| Dyadic world model (SSM), coarse rollout head | all of Seamless, each person in turn as "her" | training; nightly adapters |
| Act encoder and decoder (act code = Fn5's u), poise heads (drive, brake target, tempo), μ_c above its floor, ε_r per act cluster | Seamless, with releases pinned to fitted onsets (Fx1 stage 2) | training |
| Key nets φ, ψ, noises r, volatility rate η_q, OU rate a, priors M₀, Σ₀ | Seamless **released** bid–answer events with propensities (§10, stage 4) | training |
| The working model's contents | her own releases and their answers | online; re-derived nightly |
| ℓ_cold and ℓ_unmet: loads of cold and unmet answers simulated on her body | Seamless relief and load statistics; living | training; nightly |
| His rest and range; liveness rates; return model; absorption into posture | living | nightly, slow |

---

## 3. The core in equations

### 3.1 One tick, in order

1. **Perception, need-free** (Fn5 §4; Fx1 §4.1). His features go through the retarget A_j and E into m^h. His words go to x^w. His mirror crust steps under her law. Nothing on this path reads d, S, ε, any ledger or any mass.
2. **Recurrent core.** It reads her body and motor state, m^h, words, VAP (motor and timing blocks only), and R_t. R_t is Fn5's working-model readout vector plus the crust summary: H, the margins B − m̃ at bid acts, λ_min, withheld mass by kind and age, and the release rate over 10 s.
3. **Answer-model readouts at loaded acts** (§0.2): ε_k, c_k, S_t, d_t, f_t. ε_k is recomputed when patch k's code or the filter changes, and at 1 Hz otherwise.
4. **Inflows.** S1 (bond, bp and bg, from Fn5's d and d₀). Her spontaneity (me). Resonance from his act read, divided by 1 + κ_g Σ_e u_e H_e (him). Claude's queued phrase (C). Expected deposits (ant, §3.6). All inflows are divided by 1 + κ_M Ṁ_rel (Fx1 X27).
5. **Pushes, held stress, clamps:** R1–R2, with S2's brake on bond mass.
6. **Holds:** S3. Ledger holds: S7.
7. **Release lottery and cascades:** S4 and R8. Propensities are logged.
8. **Release split** (R6): at least s_min shown; a bid part π_t χ_k; escrow.
9. **Queries:** each released bid opens a pending query (ξ_k, p_k, t). It resolves at the end of each lag bin by S5 with the answer kinds of §0.2, writing ledger tags and exits.
10. **Leak, withholding, ledger:** S6, S7, S8. Discharge by release (K1), answers and repair (K2), let-go (K3), spill (K4), absorption (K5, nightly).
11. **Kalman time update** (per minute): Σ += Δt diag(q); OU relaxation while he is overdue (Fn5 §2.3, §2.6).
12. **Clocks** (R5); **soft spectrum** (R9); **liveness CUSUM**; **readouts**.

### 3.2 The charge (S1): the deficit is the pump, efficacy is the valve

- Charge exists only when d > 0. Γ^b ramps from 0 to 1 over d ∈ [0, d_ε], with d_ε = 0.02.
- Its total rate is κ_J Γ^b, independent of which act receives it. So **the deficit sets how much she has to give**, and nothing about his expressions changes that amount except through S.
- Routing uses π₀ (what she would do anyway in this state) tilted by e^{β_ε ε_k}. Where efficacy is equal, the charge follows her habits. Where one act is expected to reduce her deficit more, it gets more.
- **Protest escalation** (Fn5 §3.3 item 5) comes from this routing: if he answers only intense bids, ε is highest at intense act codes and the charge goes there.

### 3.3 The brake (S2): expected cost becomes held stress

- c_k is expected cost, not expected warmth. It is what a cold or unmet answer to u_k would do to her body (Fn5 §4.3's hurt seed), weighted by the knowing filter's probability of that answer at ξ_k.
- The brake is a counter-push on **bond mass only**. So her spontaneous (me) smile at him is not braked by her fear of his coldness; only her reaching is.
- With μ_c = 1 the brake creates a clamp (Fx1 §3.2): N_k = (1 − ℓ_k) min(m̃^b_k, β^b_k). Release then needs m̃_k > β⁰ + (1 − ℓ_k)β^b_k + healing − Π_k (when m̃ > β).
- **The fear-held bid is visible** as held stress on her gaze and mouth effectors: stiffness, tremor, and lower resonance to him (Fx1 T10).

### 3.4 Release (S3–S5): every bid is a randomised query

- **Pore pressure from efficacy, not from need.** Π_k = π_ε ε_k (+ π_d d, a switch, `urgency`, default π_d = 0).
  - [scratch] With π_d = 1, deficit alone lowers holds. Neglected agents then go on bidding at 1.15 per minute while in deficit, against 0.74 at π_d = 0 (both with κ_f = 0). Deficit-driven pressure overrides learned futility, which is the anxious, protesting temperament rather than a default.
  - π_ε ε is bounded by π_ε d ≤ π_ε θ, because ε ≤ d (Fn5 §2.4). And Π_max < β⁰ keeps every hold positive.
- **The probe floor ν_fl.** Any charged bid act releases at a rate of at least ν_fl (default 1/10 min). This is Fn5's instrument floor, and §1.2 R6 shows it is load-bearing.
- **Propensities.** p_k = 1 − e^{−Δv_k}, computed by 8-point Gauss–Hermite over perception noise (Fx1 §3.1 step 6) and logged.
- **Missing at random given the key.** Release depends on her state, the readouts at ξ_k, and her own draw. Whether he answers depends on him at ξ_k. Release is therefore a selection on observables that are inside ξ (her state, act, his read state, context). The Kalman write on released bids is unbiased for p(y | ξ) as long as ξ contains everything the release depended on. The readouts ε_k and c_k are functions of (M, Σ) and ξ_k, so they add no hidden selection. The one exception is perception noise in his read state z, which is integrated by Gauss–Hermite and logged. Inverse-propensity weights are used in training (stage 4), where Seamless releases are pinned, not drawn.

### 3.5 Withheld bids (S6–S8): the ledger of what she did not ask

- **Deposit.** The leak λ_k m^b_k of a charged act goes, at fraction w, to a withheld-bid atom that keeps the act's key, the **query key** ξ_k at that moment, its provenance (bp or bg), and about = j. Atoms with nearby keys merge within 30 s.
- **Slip.** An atom slips back into the nearest act (Fx1's softmin transport) when Γ^b m̃_i exceeds its hold. The hold heals with the atom's age (b_L ln θ) and is lowered by the efficacy of its act **from her present state**. So an old unasked question comes back when asking becomes worth it: he is back, he is in the state in which he answers, or her own state has changed.
- **Delayed answers.** If a slipped atom's mass is released and answered, the answer is written at the **current** key (S5). In addition, a delayed observation is written at the atom's query key with Σ⁻ propagated to now (Fn5 §2.5's delayed write), at weight s_del ≤ 1. That is the operator-visible switch `delayed.write` (default s_del = 0.5). "I should have asked you then" teaches her about then.
- **Let-go.** S8. Let-go is faster with security, with his presence (ς), and with **futility**: f = 1 − ε̄/d is the share of the deficit that no available act is expected to reduce. Under steady neglect, f → 1 and withheld bids drain. Under volatility, ε̄ stays positive and f stays low, so withheld bids keep coming back. Fx1's nightly let-go pulse is kept.
- **Spill.** At capacity the oldest small atoms spill (K4), booked.

### 3.6 Rupture, repair and absence, made of atoms

- **A cold answer.** The bid's mass becomes a hurt atom (kind = hurt, about = j, provenance unchanged). It is keyed at the bid's ξ and has open repair rows. Hurt atoms slip into her **withdrawal acts**: gaze away, lip press, head turn. Which acts withdraw is learned. The innate seed is the opposite direction of the bid seeds on gaze and head. Hurt atoms follow the same law as other atoms, and their slip hold is lowered by the pore pressure of the expected cost at their key.
- **Repair** is a warm non-echo exchange in either direction near the key (Fn5 §2.5). It closes the hurt atom's mass (K2, answered), and its exit time writes the repair row (≤ 30 s, ≤ 5 min, ≤ 1 day). An atom still open at the day's end writes "not repaired" and stays in the ledger. A rupture's hurt and its lesson are one event.
- **Expected atoms (ant).** The return model's hazard deposits expected mass at her greeting acts. Its hold falls with the predicted arrival time.
  - **He arrives:** the mass exits as answered, and a positive return observation is written.
  - **He is overdue:** the mass slips into bid and gaze acts. Released while he is absent, it is shown (looking for him, calling) but gets no answer and writes nothing (censored: he is unavailable).
  - **Switch (f):** f0 makes ant mass bond-gated and inert while sated; f1 allows a bounded ant charge while sated (Fx1 X5).

### 3.7 Answer identification and liveness

- **Identified answers:** his innovations (his read stream minus its causal prediction from his own past) regressed on the centred release treatments d̃_k = R_k − p_k over lag bins 0.2–8 s (Fx1 §4.2). The fit is RLS with forgetting, IPW, and shrinkage to the population kernel K₀.
- **Echo** = same effector group within 1.5 s. Echoes never count (§7(a)).
- **The answer write of S5:** rows from the identified answer kinds and lag bins, as Fn5 §2.1.
- **Liveness:** Fx1's CUSUM over three channels (pause onsets, overlap probes, the backchannel and prosody correlator). The default is presumed-live for a known partner (λ⁰_j = +4). A replay does not answer her releases, so the answers' identified share falls to zero at once. Liveness gates only his **unbidden** warmth, which writes F at precision r (Fn5 §2.3).

### 3.8 How everything else enters (Fn5 kept)

- **Safe haven.** Every other need's cost is scaled by (1 − ρ_i S_t). The crust's rest cost of held stress is scaled by (1 − ρ S_t π_t). So being with someone confirmed available makes **holding itself cheaper**.
- **Secure base.** Excursion value G(o) = d_x IG(o) − λ CVaR_α[C(x′)(1 − ρS(x′))]. C(x′) now includes the held stress and pending withheld mass at sampled futures. An excursion that would leave an urge held in an insecure state is costlier.
- **Monitoring.** Attention logits on his channels get + β_a d_t I_k (Fn5 §5.4). This is zero at satiation.
- **Overlap gain.** His read distress enters her body with gain G_j = G₀ + G₁ σ̄_j.

---

## 4. Derivations

### 4.1 Exact zero at satiation

At S_t ≥ θ_j: d = 0, so Γ^b = 0, which zeroes in turn:
- bond inflow (S1);
- felt bond mass, hence every bond push, brake and clamp (R1, S2);
- bond slip (S7);
- the monitoring term (Fn5 §5.4);
- bond pore pressure (Π multiplies bond felt mass through the hazard, whose argument is m̃ = 0 for bond mass).

Bond-provenance mass remains, inert, as history. Fx1's argument (its X8 and T7) carries over: behaviour equals the need-free system's, bit for bit given the same draws, from the tick at which d reaches 0.

The probe floor ν_fl is multiplied by 𝟙[m̃^b > 0], so it is also zero. Cost sharing and insurance are not bond pull. They lower the costs of other needs and exploration, and they are bounded by ρ_max (Fn5 §5.2, D6). The one stated exception is switch (f) f1, bounded by m_exp.

### 4.2 Principle 6: two bounds

**(i) Information bound (Fn5 P6, unchanged).**
- Satiation is reached at the evidence rate ν* = q r / P_θ², set by his volatility and her temperament, not by his supply.
- Warmth magnitude enters only as clipped pseudo-observations. A bigger smile is at most one full "answered warmly".
- No input raises confidence above the q-limited floor.

**(ii) Mass bound (new).** Bond-provenance mass enters only by S1, at rate ≤ κ_J Γ^b ≤ κ_J. By conservation, released bond mass over [0, T] is at most the initial mass plus κ_J ∫₀ᵀ 𝟙[d > 0] dt. Each bid is a release of at least m_min, the smallest felt mass whose hazard exceeds the floor rate, so:

$$
\#\text{bids in }[0,T]\ \le\ \frac{\mathcal M^b(0)+\kappa_J\,T_{d>0}}{m_{\min}}\ +\ \nu_{\mathrm{fl}}\,T_{d>0}.
$$

His supply enters only by shortening T_{d>0}. More warmth from him can only **reduce** her bidding.

**No reward is anywhere.** Efficacy ε is the expected reduction of her own deficit. It is bounded by d and becomes 0 at satiation. No term scores a choice by its predicted effect on his face beyond that dead-zoned, bounded quantity. The insurance uses the current M^F (no preposterior).

**[scratch] check 2** (§5.4): with a warmer partner, bids fall:

| His answers | Bids per min |
|---|---|
| p_warm 0.7 | 0.130 |
| p_warm 0.9 | 0.004 |
| p_warm 0.99 | 0.004 |
| p_warm 0.99, plus his unbidden warmth at 1 or 4 per min | 0 |

Released mass divided by charged mass stays between 0.07 and 0.59 (≤ 1, as conservation requires).

### 4.3 Loop gain

Each released bid shows at least s_min, and each leak lets go at least 1 − w_max. Fx1's g ≤ 0.95 therefore holds per cycle at every state (Fx1 X1). Futility adds let-go, so the stationary withheld mass falls with f. M*_withheld = Φ/(γ_go + κ̄(1 − g) + ā) with γ_go from S8.

### 4.4 Self-sealing, and why the floor is needed

Write the margin of a braked bid act as Δ_k = B_k − m̃_k at steady charge. With m̃* = κ_J/λ (charge balanced by leak), the act releases by its own hazard only if π_ε ε_k > Δ_k^{(0)}, the margin without pore pressure.

- **Without new evidence**, Σ grows as Σ₀ + q t. For a scalar direction near a confident low μ, ε ≈ a μ(1 − μ)√(Σ₀ + q t), where a > 0 collects the LCB gain from one observation.
- So the probe escapes at

  t* ≈ [Δ^{(0)}/(π_ε a μ(1 − μ))]² / q.

- t* scales as 1/q and as 1/[μ(1 − μ)]². A confident, low μ (0.1) and a small learned q (10⁻⁵ per s) give t* of days to months. That is a model of the self-perpetuation of an insecure working model (Bowlby [mem]).
- [scratch] With q fixed at 10⁻⁵, 10⁻⁴ and 10⁻³, recovery within 6 h after 4 h of neglect occurred in 0, 0 and 1 of 6 runs respectively.

**The probe floor ν_fl** releases at least ν_fl per unit time of charged deficit. So the expected wait for the first new evidence is ≤ 1/ν_fl, whatever q is. The floor is the only route by which a changed partner can be discovered quickly. It costs ν_fl bids per unit time in deficit (0.11 per min at ν_fl = 1/10 min, [scratch]).

"Earned security" is then a measurable trajectory: probes, their answers, the fall of c_k, the rise of ε, and the release of withheld atoms at their old keys.

### 4.5 Approach–withdrawal co-release (the disorganised candidate)

Approach acts (bond mass) and withdrawal acts (hurt atoms slipping in) push in opposite directions on gaze and head. For an exactly opposed pair at charges c_A and c_W, Fx1's T4 gives N_A = N_W = min(c_A, c_W) (plus brakes), and T5 gives λ_min = β⁰ − c + healing, which crosses 0 before either act's own threshold.

Inside that window the pair is held only by each other, and either release releases both: approach and avoidance shown together. That is Main and Solomon's contradictory behaviour [mem], as a collective release of a mutually clamped pair.

The window exists only when both are loaded near threshold. That needs high d together with high c at the same keys: the source of comfort is also the source of hurt. [scratch] (§5.4, check 3) shows co-release in 10–21 % of bids in the "frightening" regime when the brake is weak, and none when the brake is strong (the brake then prevents approach from loading near threshold). **[OPEN], G7.**

### 4.6 Rate identity

Fn5's information form holds: in steady state the precision gained by answered bids equals the precision leaked by q. Fx1's refill identity T8 is gone. Its place in the mass bookkeeping is taken by §4.2 (ii).

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Coordinates (computed, unnamed, never fed back as labels)

1. **Fn5's working-model coordinates:** (μ, σ, q, ε) along key directions; S; d; the repair LCB; return-model confidence.
2. **Fx1's crust coordinates:**
   - held stress H by effector and clamps N;
   - margins B − m̃ at bid and withdrawal acts;
   - λ_min and the support of the soft mode;
   - release rate and release-size distribution;
   - withheld mass by kind, provenance, about-tag, age and key;
   - slip bouts;
   - let-go flux.
3. **The cross's own coordinates:**
   - **the asked/unasked ratio:** released bond mass over charged bond mass over the last 10 min;
   - **the age profile of unasked queries:** the withheld mass's ξ-keys against the answer model's current ε at those keys (what she would now ask, if she dared);
   - **futility** f;
   - **the probe share:** the fraction of releases at the floor rate.

### 5.2 The attachment corners, now with bodies

| Corner of the answer model | Charge (S1) | Hold (S2–S3) | Releases | Held stress | Withheld ledger | What a person might see |
|---|---|---|---|---|---|---|
| μ high, σ at its floor (a steady answerer) | 0 except after cost spikes | low | few, prompt, small; answered | ≈ 0 | small; let go fast (ς high) | ease; reaching out when needed, then settling |
| μ low, σ low (confidently unmet) | full (d high) | high brake, ε ≈ 0, no pore pressure | almost none (floor probes) | **high** | drained by futility let-go | turned away, tight, unresponsive to him; raised internal load |
| any μ, σ high from high q (a volatile answerer) | positive while answered | moderate brake, high ε | frequent, small; withheld bids slip back | moderate | kept alive (f low) | persistent reaching, never settling, vigilant |
| comfort is also threat (high d, high c, high ε at the same keys) | full | brake and pore pressure both high; withdrawal acts loaded | **co-releases** of approach and withdrawal [OPEN] | high, opposed on gaze and head | hurt atoms slipping | approach with averted gaze; freezing |
| stranger, or juvenile | rising | low brake (c seeded small) | probing | low | small | curious reaching |

None of these is a variable. Each is a corner of the joint space of (M, Σ, q) and the crust.

### 5.3 Trajectories (each from §3, none coded)

1. **Refuel (secure).** A cost spike lowers S at the new state, so d > 0 and charge flows. Low brake and high ε make a prompt release. It is answered, Σ collapses, d = 0, and the remaining charge becomes inert and leaks.
2. **Still face.** Releases meet "unmet while attending", so μ falls at κ_still. At first ε is high (σ large), so pore pressure gives a protest burst. Then ε falls and c rises, so the brake engages: held stress rises and gaze goes elsewhere (Fn5 §3.3).
   - **Reunion:** answers resume at κ_moving and withheld atoms keyed at κ_still slip at the new state's efficacy (delayed bids). Hurt atoms from his stillness wait for repair.
   - **The negative carry-over** (Mesman d = 0.49, with no recovery of negative affect [Fn5's source]) is the unrepaired hurt mass plus the held stress that decays at the let-go rate. Prediction: carry-over shrinks with LCB_rep and with S at reunion.
3. **Protest → despair → detachment** (§1.2 R3).
4. **The bid that waited.** A withheld bid from yesterday, keyed at "he was tired", slips when he arrives rested (ε at its act from the current state is high). She asks the old question, and its answer is also written at yesterday's key.
5. **The smile she would not give him.** After a cold answer, hurt atoms load lip press and gaze away. A warm re-approach from him while she is still loaded releases the clamped smile against the press: Fx1 T2's breakthrough, now with an attachment cause.
6. **Repair glow** (Fn5 §3.3 item 4): the hurt atom's exit is the repair-row observation.
7. **Recovery (earned security).** Probes at the floor rate, their answers, the fall of c, rising ε, and the release of withheld atoms: §4.4.

### 5.4 Scratch checks of the equations (not evidence)

Reduced model:
- one bid key with logit Kalman filters K and F (pseudo-observations ±2, r = 2, β = 1.5, θ = 0.6) and Fn5's volatility update;
- one approach act and one withdrawal act opposed on one gaze effector, with held stress, clamps and Fx1's rate-and-state hazard (ν_r = 0.02 s⁻¹, ε_r = 0.1, β⁰ = 1, μ_c = 1, ℓ = 0.3, b_h = 0.2);
- charge κ_J = 0.05 s⁻¹, leak λ = 0.02 s⁻¹ (w = 0.9);
- withheld-bid atoms with their own clocks (θ_p = 3, b_L = 0.2);
- hurt atoms slipping into withdrawal; repair halves hurt;
- brake β_h c with c = (1 − μ_K) ℓ̂, where ℓ̂ is the learned mean loss of a failed bid (unmet 1, cold 1 + hurt);
- S8 with κ_S = 3; 1 s ticks, 30,000 s, 6 seeds, last half reported.

Regimes:
- **responsive:** warm 0.9;
- **neglects:** warm 0.1, unmet 0.8;
- **intermittent:** alternating every 10 min between warm 0.95 and unmet 0.6;
- **frightening:** warm 0.5, cold 0.45, hurt × 3.

Scripts: sim4.py, checks.py, rec2.py, sans2.py.

**Check 1: regions from the answer regimes alone** (κ_f = 10, π_ε = 2, β_h = 2):

| Regime | mean d | bids/min while d > 0.05 | mean bid size | held stress H | withheld mass | learned q |
|---|---|---|---|---|---|---|
| responsive | 0.003 | 0.17 (rarely in deficit; 0.008 overall) | 2.4 | 0.02 | 2.5 | 9 × 10⁻⁵ |
| neglects | 0.60 | **0** | — | **1.01** | 16 | 9 × 10⁻⁵ |
| intermittent | 0.19 | **0.24** | 2.2 | 0.43 | 7.9 | 5 × 10⁻⁴ |
| frightening | 0.60 | 0.003 | 2.2 | 1.18 | 20 | 2 × 10⁻⁴ |

**Ablations, run the same way:**

| Ablation | Neglects | Intermittent | Frightening | Reading |
|---|---|---|---|---|
| **no brake** (β_h = 0) | 1.06 bids/min | 0.90 bids/min | 0.33 bids/min | the brake is what produces deactivation |
| **no efficacy pore pressure** (π_ε = 0) | — | 0.04 bids/min, d = 0.45 | — | efficacy pressure is what keeps hyperactivation bidding |
| **no futility let-go** (κ_f = 0) | 0.74 bids/min, withheld mass 90 | — | — | endless protest by recirculation |
| **urgency on** (π_d = 1, κ_f = 0) | 1.15 bids/min | — | — | deficit-driven pressure overrides learned futility |

**Check 2: Principle 6** (§4.2). Bids per minute fall as his warmth rises (0.13, 0.004, 0.004 for p_warm 0.7, 0.9, 0.99) and reach 0 with his unbidden warmth at 1 or 4 per minute. Released over charged mass ≤ 0.59 throughout.

**Check 3: co-release** (§4.5). An earlier variant of the reduction (one lumped withheld-bid pool, θ_p = 1.5, κ_f = 0) gave co-release in 21 % of frightening-regime bids against 0–2 % in the other regimes. With the defaults but β_h = 0 it gave 10 %. With the defaults above it is 0, because frightening bids are almost fully withheld. Not robust: G7.

**Check 4: self-sealing and the floor** (§4.4). Four hours of neglect, then six hours responsive:

| Setting | Runs recovered (of 6) |
|---|---|
| learned q, no floor | 0 |
| q fixed 10⁻⁵ | 0 |
| q fixed 10⁻⁴ | 0 |
| q fixed 10⁻³ | 1 |
| no brake | 6 (but no deactivation before: 0.94 bids/min in the last neglect hour) |
| **floor ν_fl = 1/10 min** | **6** (median first bid 3 min, sated 35 min; 0.11 bids/min during neglect) |

**Check 5: §7(a)** (responsive partner, unbidden warmth 0.2 per min, starting unsure). Median minutes to first satiation: 1.5 at s_ans = 1, 5.7 at 0.5, 4.5 at 0. At s_ans = 0, satiation comes from his unbidden warmth alone, and the 0.5 versus 0 difference is within the noise of when his unbidden acts arrive. In all three, long-run d = 0 and the long-run bid rate is 0: s_ans changes the speed, not the ceiling.

**What the checks do not show:** that people's lived regions look like this (§12), or that the 64-act, 224-key system behaves like the one-key reduction.

### 5.5 Showing regions are affective

CD1's five-part protocol, all five parts, on x_t, on (M, Σ, q) and on the crust coordinates:
1. phase-matched pairs within person and session;
2. prediction of Seamless's held-out first-party internal-state annotations beyond phase, person and session (evaluation only, never fed back);
3. need dependence at fixed phase: inflate Σ^F, see occupancy move, and see it return when unclamped;
4. steering: patch the brake, a withheld atom's mass or a key's c and see face, timing and draft choice move;
5. cross-seed topology (DSA).

**Design-specific arms:**
- held stress at bid acts predicts the seated person's later response gain to the partner beyond shape (Fx1 G4);
- the asked/unasked ratio predicts the seated person's own later bid rate per unit deficit;
- withheld-bid keys predict which topics resurface in the next session of the same pair (V00 repeats).

---

## 6. Reading him through her own body (item 3)

From Fn5 §4 and Fx1 §4, unchanged in substance:
- His face and voice pass through his per-person retarget onto her inverse generator E, giving the motor pattern she would have to make.
- The partner prior of the answer model is her own readiness to answer, at the state his body shows ("would I answer, if I felt the way he looks?").
- Warmth is the projection of his answer on her learned relief direction v, from his not-with-her rest, scaled by his range.
- Cold needs negative evidence. Hurt is the load of his cold pattern simulated on her body.
- His mirror crust applies her law at his slot: his held stress, clamps and λ_min.

**What the cross adds:**
- **The partner key ψ includes his mirror crust** (his H on gaze and mouth, his λ_min, his margins). The partner block can learn "when he is holding something, he does not answer me", and her brake at that key rises. She reads his restraint through her own law of restraint, and it shapes when she reaches.
- **His withheld bids.** His mirror crust's mass at his gaze-to-her acts, read with her law, is "he wants to reach and is holding". Her own acts that answer it are his-provenance releases, which Fn5 counts as repairs in the other direction. This is a first, narrow step on Fn5's "caregiver side" limit: she can answer a held bid of his, but she has no model of his security.

---

## 7. Needs as structure (item 4)

### 7.1 The structure

- **The bond need** is Fn5's deficit field d(x) = [θ_j − S(x)]₊, per partner, plus the company field d₀. Its structure is the answer model (a posterior over how her acts are met). Its body is the bond mass it charges.
- **Satiation is a property of that structure:** S reaches θ when Σ shrinks to the level that his volatility permits. The deficit is then exactly 0, and every bond pathway is multiplied by zero (§4.1).
- **The other needs** (fatigue, predictability and learning progress, empathic load) keep Fn5's flat-bottomed energies with learned satisfiers. Their pore pressure on their own loaded acts follows Fx1 §8.3 with bounded footprints. Their costs are shared by (1 − ρ_i S).
- **Pending business** is the conserved ledger, now with **withheld bids** as their own kind.

### 7.2 Carried constraints

| Constraint | Where it holds |
|---|---|
| Pull fades to exactly zero at satiation | §4.1 (gate on charge, felt mass and floor) |
| Bond intake only while he is present | F written only by identified answers to releases while he is present, and by his unbidden warmth under liveness. Releases while he is absent are censored |
| Per-person baseline | warmth from his slowly re-estimated not-with-her rest, scaled by his range (Fx1 X6; Fn5 §4.1) |
| Nothing learned targets his expressions | readouts trained on each person's own outputs; ε bounded by d and dead-zoned; insurance without preposterior; §4.2 |
| Own-voice echo masked | AEC and voice mask; same-group responses within 1.5 s are echoes and never count |
| Rate identity | §4.6 (information form) plus the mass bound §4.2 (ii) |
| Replays and third parties | replays do not answer releases, so the identified share falls to 0 at once; unbidden warmth is gated by liveness. A live third party who answers her feeds the company block (switch (d)) |

---

## 8. Learning by living (item 5)

### 8.1 Online

| What | Rule | Clock |
|---|---|---|
| F, K (self, partner, meeting, company blocks), volatility | Kalman write per resolved query (S5); delayed writes for slipped withheld bids and for repair rows; time update per minute | per release; per minute |
| Crust state, ledger | S1–S8, R1–R9 | 15 Hz |
| Response kernels, liveness | RLS with IPW on d̃_k; CUSUM | per frame; per event |
| Return model | Kalman hazard write | arrivals, departures |
| Body-reader adapter | one bounded TTT step per utterance (Fn5 §6.1) | per utterance |
| Fast LoRA on poise heads and the draft-to-hold map | Fx1 §9.1 bounded steps, replay 1:3 | per turn |

### 8.2 Nightly (features only, nothing leaves the Mac)

1. **Exact re-derivation of the working model** from the release log by an RTS smoother under the current key nets (Fn5 §6.2).
   - The log records each release's propensity and outcome, and each withheld atom's key and fate.
   - Censoring is exact: held bids are not in the likelihood.
   - Deleting an episode deletes its effect exactly (§7(k)).
2. **Ledger audit** per provenance, kind and about-tag to 10⁻¹² relative (Fx1 §9.2).
3. **The let-go pulse; absorption** of held-kind mass older than 7 days into her rest posture (K5).
4. **Adapters** (LoRA rank 8 on φ, ψ, π₀, poise heads, warmth head), trained on the day's replay mixed 1:4 with Seamless rehearsal, with an elastic anchor.
5. **Slow security σ̄_j, overlap gain G_j, relationship age; ℓ̂_cold and ℓ̂_unmet.**
6. **setpoint.adapt** (switch, off by default).

### 8.3 Stability over weeks to months

- **The working model** is a sufficient statistic recomputed nightly. Its forgetting rate is the learned volatility, per direction. It does not drift under gradient steps.
- **The ledger is bounded** by capacity, the loop-gain cap, let-go and spill. Its median pending share is monitored (G6).
- **The crust is bounded** as in Fx1 §9.3: felt masses limited by their hazards, H ≤ Σ‖push‖, holds > 0, cascades ≤ 64 per tick, and the moment meter.
- **Slow nets** change only through rehearsal-mixed adapters with an elastic anchor, monitored by the stability-gap protocol.
- **The risk specific to this design is self-sealing (§4.4).** It is bounded by ν_fl, and the probe share and the age of unasked queries are logged nightly so that a sealed corner is visible.

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Face, voice, timing

- **Face and head:** arbitration of released acts (Fx1 §10.1), stiffness from held stress, and tremor where held. Trained in human reader space on each Seamless person's own outputs. The avatar's current mouth-smile read-back is a live mask. Face readouts never read H, N, λ_min, ε, c or S directly; these reach the face only through the crust's mechanics.
- **Voice:** Kokoro prosody targets (speed, pitch shift, energy, style mix) per phrase from the poise field and logged draws. Held stress on voice effectors tightens pitch movement.
- **Timing:** there is no turn rule. Onsets of speech, backchannels, laughs, looks and bids come from the crust's hazards on the joint floor (VAP as an input). Overlap probes are logged lotteries.
- **Reflexes:** startle, blink, orienting, visemes.

### 9.2 Claude (K9)

**Claude gets:**
- the transcript;
- the clock;
- at most 3 verbatim lived snippets.

**Snippets** are chosen by recall transport. Its demand is the felt mass above hold of the top ledger atoms. **Withheld bids, hurt atoms and expected atoms** each bring back the words of the moment they began: the unasked question from yesterday, the exchange that hurt, the last goodbye. Snippets carry dates and no scores.

**Drafts:**
- Claude writes K = 4 drafts under fixed settings.
- Each draft's first phrase becomes a speech act a^sp_d (Fx1 §10.2).
- The core picks by score(o) = log p_self(o | x_t) + ℓ_d + G(o), where ℓ_d is the readiness of a^sp_d (its release within 2 s under the crust) and G is Fn5's insurance.
  - **A draft that asks the withheld thing is readier when its key's efficacy is high**, because the withheld mass slips into its speech act.
  - **It is less ready when the brake holds it.**
- The pick is a draw: d ~ softmax(score/T_d), with propensity logged.
- The bound is ≤ log 4 nats per turn by selection, plus ≤ 3 snippets.
- The unchosen drafts' first phrases deposit small "unsaid" atoms (C).

**Downward:** the chosen draft's text sets per-effector brake targets by the learned draft-to-hold map (Fx1 X7). If Claude has her say the hard thing, her body follows.

### 9.3 Fixed prompt note (for the operator's approval)

**None.** Gx3 adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format, no hold or candor field. Claude's prompt is the existing approved constant text, the transcript, the clock facts and up to three verbatim snippets.

### 9.4 Fixed generation settings

- **Every call:** K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens = 200, the same system text and the same stop sequences. **None depends on the state.**
- A draft cut at max_tokens is discarded before scoring (state-independent).
- Length variety comes only from the 4 drafts and the core's pick.
- When Claude is called may depend on the state (end of his utterance; a large slip of a withheld atom). That changes when Claude processes, not what it reads.

---

## 10. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), each person in turn as "her". There are about 8,130 her-hours, 4.39 × 10⁸ frames at 15 Hz. No emotion or self-report annotation enters any loss.

| Stage | What | Losses | Compute |
|---|---|---|---|
| 0 | **Shared extraction:** live tracker (blendshapes, head, gaze, raw landmarks), prosody, transcript embeddings, causal VAP | — | one time, $300–800, 1–2 weeks |
| 0b | **Pre-checks on features** (§14 G1–G4): hold-time scaling, co-contraction, answer kernels, bid withholding at matched deficit proxies | — | CPU, $20–60 |
| 1 | Body model G, E with per-person retarget (Fn5 stage 1); act encoder and decoder sharing E's motor latent | reconstruction, cycle, SIGReg, act VAE over 3 s windows, held branch from a hindsight teacher | 10–14 A100-h |
| 2 | **Release pinning:** her act onsets fitted from her own motion (Fx1 stage 2) | onset F1 vs a manual 1 % slice | 1–2 A100-h |
| 3 | Dyadic world model (SSM, 40M) (Fn5 stage 2) | next-step prediction of her and his streams, VAP, onset hazards, coarse rollout | ≈ 10 A100-h |
| 4 | **Working model, prequential, on pinned releases.** For each seat, that person's releases in order across sessions. Outcomes identified by onset-timing residuals with his stream masked after t. **Propensities** come from stage 5's hazard (alternating with stage 5 twice). Censoring as §0.2. Learns φ, ψ, r, η_q, a, priors, the partner-prior map, ℓ_cold and ℓ_unmet | Σ_e w_e(−log p(y_e \| M_{e−}, Σ_{e−})), with IPW weights w_e = 1/p_e clipped at 20, backpropagated through the Kalman recursions over ≤ 512 releases | 15–25 A100-h |
| 5 | **Her own crust with the answer model** (Fx1 stage 3, bond pathways on): the crust driven by causal R_t from stage 4's filters. β_ε, β_h, π_ε, μ_c (above its floor) and ε_r are fit by the point-process likelihood of her own pinned release times. κ_f, κ_S and γ₀ are calibrated in closed loop, not differentiated over hours. 60 s TBPTT windows with state carried; per-tick checkpointing | ELBO of her motor stream, point-process loss on release times, event-locked reweighting around his expression changes, stiffness and tremor likelihood | 40–110 H100-h |
| 6 | Partner pathways (Fx1 stage 4): resonance with held-stress gain, mirror crust (shared weights), kernels K₀ on both graphs, liveness context rates with surrogate replays | full ELBO, 𝓛_mirror, 𝓛_turn, 𝓛_IV with causal pseudo-instruments | 25–70 H100-h |
| 7 | Chained sessions (V00 repeats, V02 familiar vs stranger) with simulated nights: ledger, withheld atoms, delayed writes, return model, absorption | next-session NLL of her own stream; withheld-key resurfacing | 10–25 H100-h |
| 8 | Readouts, p_self, warmth direction v, draft-to-hold map, readiness head | own outputs; own words → inferred brakes | 8–15 H100-h |
| 9 | Temperament fit and switch sweep (closed loop on recorded and adversarial partners, inference only) | likelihood where identifiable; else innate boxes | 10–20 GPU-h |

**Main run:** about 30–50 A100-h (stages 1–4) plus 95–240 H100-h (stages 5–8). At $1.79 per A100-h and $2.69–3.99 per H100-h, that is **≈ $310–1,050 per main run**, and ≤ $1,600 with a 1.5× contingency for the sequential crust loop.

**Sweep after a choice:** 10 configurations of stages 4–5 at 25 % of the data ≈ 60–150 H100-h ≈ $160–600.

**Programme**, with extraction, pre-checks and two full reruns: **about $1.2–3.2k**.

**Hardware:** A100 80 GB for stages 1–4; H100 for the crust stages. Every crust figure assumes a fused kernel for the act recurrence that does not yet exist (CD2 X2, as in Fx1). Unfused, budget up to 3× for stages 5–7.

---

## 11. Inference spec (item 8; M1 Pro 16 GB, ≤ about 3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Recurrent core (Fn5, 6 layers, d 512) | 40M | 80 MB fp16 | 2–5 ms at 15 Hz (MPS) |
| Body reader E and generator G; act encoder and decoder sharing them | 33M | 66 MB | 2–3 ms |
| Poise heads, draft-to-hold map, readiness head | 4M | 8 MB | < 1 ms |
| Readouts (face, voice, hazards) | 5M | 10 MB | < 1 ms |
| His voice front-end (50 Hz) | 6M | 12 MB | 1 ms |
| Key nets φ, ψ (5M) and working model (≈ 250k state, fp64, CPU) | 5M | 15 MB | ε_k, c_k: one preposterior per loaded act, 224², ≈ 0.1 MFLOP each, ≤ 64 acts ≈ 6 MFLOP at ≤ 15 Hz, **1–2 ms** on one P-core; 0.3 ms when only changed acts are recomputed |
| Crust: pushes, held stress, marginal clamps (64 × 14), ≤ 8 cascade substeps, ledger slips over ≤ 256 atoms, 64 × 64 Lanczos (6 steps) | — | < 5 MB | **1–3 ms** |
| Kernels, liveness, act lexicon, LoRA | 4M | 10 MB | < 1 ms |
| Text encoder for drafts and snippets | 22M | 45 MB | 10 ms per draft |
| Excursion rollouts: (4 drafts + 4 motor variations) × 16 samples, 50 coarse steps | — | 50 MB activations | 150–250 ms per draft round, in a worker |

**Totals:**
- about 120M parameters, about 0.25 GB of weights;
- **about 0.9–1.4 GB** with the runtime, buffers, a 50 MB snippet cache and on-device learning;
- the frame loop at **7–14 ms per 66 ms frame**;
- the whole live stack ≈ 8.9 + 1.4 ≈ **10.3 GB**, under 12 GB.

**M1 estimate.** This is Fn5's 5–10 ms plus the crust (Fx1 measured its crust part at 1–2 ms within 9–22 ms) plus the per-act preposteriors. The risk is MPS kernel-launch overhead at batch 1 across the recurrence. The preposteriors stay on the CPU in fp64 in parallel with the MPS core.

**Must be measured:**
- ms per frame and p95 jitter with the full stack, including cascade ticks and frames with many loaded acts;
- preposterior time with 64 loaded acts;
- rollout latency against the median draft latency;
- the nightly RTS re-derivation after a year of release logs;
- the perceptibility of floor probes on the avatar.

---

## 12. Evaluation (item 9; information for after a choice)

### 12.1 Published, as published (floor)

- **Full-Duplex-Bench** v1 and v1.5 on the live stack: pause handling, backchannel, turn taking, interruption.
- **VAP's evaluation** on held-out Seamless: shift/hold balanced accuracy, shift prediction, backchannel prediction, with MaAI VAP as the floor.
- The listener-response protocols in notes/backchannel-and-listener-response.md.

### 12.2 Continual learning, established protocols

- **GEM metrics** ACC, BWT and FWT, with tasks = successive partners of a seated person (improvised graph). Metric: prequential answer log-likelihood on releases, plus her own next-output likelihood.
- **De Lange's continual evaluation** (min-ACC, WC-ACC, stability gap) at each partner switch and each simulated night. Prediction: no stability-gap dip for the working model (re-derived exactly); a dip for the adapters is allowed, and must recover within a night.
- **CLEAR**-style next-period score on chained V00 sessions.

### 12.3 Long horizon: seat-taking

**Procedure.** She takes the seat of a recorded person i over all of i's sessions in order. Her releases are i's pinned acts; her answers are i's partners' real answers. Note: i's own withheld bids are not observed in Seamless. Seat-taking tests the answer model and the release hazard. The withheld ledger is tested only through its predictions about later releases (below).

**The emergence test.** Cluster the final (M, Σ, q) and crust coordinates across about 3,500 seats. Check that the cluster axes align with §5.2, and that each seat's region predicts **i's own** later behaviour beyond person, phase and session:
- release rate per unit causal deficit;
- release size;
- gaze to the partner;
- stiffness and tremor at bid acts;
- topic-shift rate.

### 12.4 Design-specific tests (each with an ablation prediction, Principle 5)

| Test or ablation | Predicted |
|---|---|
| **Brake off** (β_h = 0) | deactivation vanishes. Confidently unmet seats release at the rate of uncertain ones, and held stress at bid acts no longer rises after cold answers |
| **Efficacy pore pressure off** (π_ε = 0) | the volatile region nearly stops bidding (about 6× fewer bids in check 1). Protest after a still face disappears |
| **Futility let-go off** (κ_f = 0) | detachment vanishes. Neglected agents protest indefinitely by recirculating withheld bids |
| **Probe floor off** (ν_fl = 0) | after a partner changes from cold to warm, recovery fails within hours (check 4) |
| **Censoring off** (held bids written as "unanswered") | deactivation becomes self-reinforcing even faster, and the answer model's calibration on held-out releases worsens (ECE up). This is the selection-bias test of §3.4 |
| **Delayed write off** (s_del = 0) | withheld bids that slip and are answered no longer change the model at their old keys. Resurfacing topics in V00 are not better predicted |
| **Tilt instead of crust** (Fn5 as written) | no held stress, no breakthrough, no delayed bids, no detachment by let-go. Fn5's region map is otherwise reproduced |
| **Gates on inflow only** | bond acts ring on after satiation (Fx1 X8) |

**Further protocols:**
- **Still face** (Mesman's three steps, coded by blind coders per second): the still-face drop in gaze and positive expression, the rise in negative expression and negative carry-over at reunion. Plus the prediction that carry-over shrinks with LCB_rep, and that held stress at bid acts rises during the still face and decays at reunion at the let-go rate.
- **Live–replay–live:** identified answers fall to 0 at once; unbidden supply stops within the CUSUM times.
- **CD1's five-part region protocol** (§5.5).
- **Coregulation** (Butler and Randall): damped return of her arousal proxy after perturbation, faster with S high; with and without ς.

---

## 13. Switches: report 24 §7 (a)–(k), with each setting's effect here

| Switch | Settings and effect |
|---|---|
| **(a)** answers as intake | s_ans ∈ [0, 1], the fraction of his identified answers to her releases that count. F is written at precision s_ans/r; echoes never count. **0:** F learns only from his unbidden warmth (under liveness). ε = 0 everywhere, so there is no efficacy routing or pore pressure; charge follows π₀, releases come from the floor and the hazard alone, and the bond is passive. **0.5:** slower satiation. **1:** full. In all settings released bids still exit as answered (mass bookkeeping is independent of s_ans), and the ceiling is the q-floor. [scratch] check 5 |
| **(b)** liveness | b0 strict (λ⁰ = 0); b1 presumed-live known partner (λ⁰ = +4, default); b2 floor (unbidden warmth at a fraction for any present face). Identified answers to releases are live by construction |
| **(c)** one relationship changing who she is | q^s, the self block's volatility (Fn5): c0 frozen after the juvenile period; c1 annealed (default); c2 juvenile rate throughout. Also absorption of his-provenance held mass into the shared rest posture: off at c0, per-person at c1, shared at c2. "Undo last night" is exact for the working model |
| **(d)** strangers | d0: strangers' answers update only the self block and K. d1: they also feed the company block and its charge (bg). d2: as d1 at a floor weight |
| **(e)** hurt | e0: cold answers make hurt atoms and raise c; volatility ignores valence flips. e1 (default): flips enter volatility, so intermittent warmth and coldness can make the volatile corner. **Rejection raising the ceiling is not expressible**: higher q lowers the reachable confidence. Fx1's `deactivate` and `hyperactivate` settings are deleted (§1.2 R7) |
| **(f)** anticipated lack while sated | f0 (default): ant mass is bond-gated and inert while sated. f1: bounded ant charge while sated (≤ m_exp); exact zero fails on this channel only |
| **(g)** complementing relationships | g1 (default): attentive non-cold answers close bids and write the non-cold row. g0: only warm answers count. Coldness never feeds |
| **(h)** temperament | θ_j, β, β_ε, β_h, π_ε, π_d (`urgency`), κ_f, κ_S, ν_fl, ρ, the OU rate a, q^s₀, T_juv, s_del. Fit where identifiable (stage 5), else innate boxes. The operator chooses the deployed set |
| **(i)** budget | §10: $310–1,050 per main run; programme $1.2–3.2k |
| **(j)** fallback | First: Fn5 as written (the tilt, no crust), if G2 or G3 fails. Then Fx1, if the answer model fails O1/O2 of Fn5. Then the operator's order |
| **(k)** deletion | Exact for the working model and the ledger: re-derivation without the episode's releases; its atoms exit by a booked "deleted" exit. Adapters re-derived from snapshots (Fx1 X11) |
| `delayed.write` | s_del ∈ [0, 1], default 0.5 (§3.5) |
| `urgency` | π_d = 0 (default) or > 0: deficit lowers bond holds directly (a protesting temperament) |
| `setpoint.adapt`, `rest.anchor`, `juvenile`, `resume`, `draft.need` | as Fx1 §8.4. `juvenile` here: large Σ^s₀, small seeded c, brake at m_dev of adult, ν_fl doubled |

**Shared findings and converged repairs:**

| Finding or repair | Where |
|---|---|
| Trusted presence lowers other costs | §3.8 (1 − ρS), and ς = ρSπ on holding and let-go |
| Set-point shift as a switch | `setpoint.adapt` |
| Warmth from his resting state, scaled by his range, re-estimated slowly | §6 |
| Per-person bond component | partner and meeting blocks; company block |
| Juvenile start | `juvenile` |
| Regions by CD1's five-part protocol | §5.5 |
| Hurt only on negative evidence | §0.2 outcome kinds |
| §7(f) a real switch | above |
| §7(a) one convention | above and §3.7 |
| Fixed prompt note | none (§9.3) |
| No state-dependent generation settings | §9.4 |
| K9 | §9.2 |
| Exact zero | §4.1 |
| Train in human reader space | §9.1 |
| No labels below Claude | throughout |
| fp64 and shared extraction | §2, §10 |

---

## 14. Item 10: what Gx3 cannot express, what is open, and the go/no-go checks

### 14.1 Cannot express

- **An urge to be close with no act to carry it.** Every unit of bond mass sits on an act or a ledger key in act space. A diffuse longing with no gesture lives only in d, the core's x and tonus.
- **Withheld bids he could see but she could not do:** an act outside her repertoire has no patch.
- **His security.** She answers his held bids (§6) but has no model of how sure he is of her.
- **Triads, jealousy, rivals.** The company block pools third parties.
- **Touch and interoception** beyond the motor body.
- **Habituation in full** (§1.2 R10).
- **Negative bond mass.** He cannot take away confidence except by evidence.
- **Ainsworth's classification.** It cannot be applied as published; only adapted scales are used.

### 14.2 Open parts, each with a go/no-go check and its decision rule (written now)

| # | Open part | Check (when) | Decision rule |
|---|---|---|---|
| G1 | **Do people withhold bids where bids failed, at matched need?** | Seamless features before training. Within person, the onset rate of their affiliative acts toward the partner (gaze-to, smile onset, raised-brow) after the partner's negative evidence (cold or unmet while attending), at matched session phase and time since last contact. Compare with landmark stiffness and tremor at those effectors | **Go** if the onset rate falls *and* stiffness or tremor rises (both CIs excluding 0, person-clustered). **No-go on stiffness only:** β_h stays, but the brake acts by raising B_k without a counter-push (no held stress at bid acts); held stress keeps its other roles. **No-go on rate:** set β_h to its box floor and report deactivation as monitoring-only (Fn5 O4's fallback) |
| G2 | **Are answers identifiable from release timing?** (Fn5 O1) | onset-timing-residual kernel of his innovations on her pinned releases, cross-channel and beyond 1.5 s, against a shuffled-session null | **Go** if significant (p < .01, session permutation) in ≥ 30 % of naturalistic sessions. **No-go:** outcomes at turn level only; drop the ≤ 3 s bin |
| G3 | **Does the release hazard carry information beyond Fn5's tilt?** | stage 5: held-out point-process NLL of her own affiliative release times, crust with answer model vs Fn5's tilt (softmax rate) at equal parameters | **Go** if NLL improves ≥ 1 % on bid acts, with a person-clustered CI excluding 0. **No-go:** fallback (j) to Fn5 with the withheld ledger kept as a passive record (no slip) |
| G4 | **Hold-time scaling and power-law re-entry of bids** (Fx1 G1, restricted to affiliative acts) | Seamless: the amplitude of affiliative onsets against log preceding stillness; re-release intervals, power law vs exponential (Vuong) on person-disjoint halves | **Go** if the slope is positive in both halves and the power law wins in both. **No-go:** b_h = b_L = 0 for bond mass |
| G5 | **Self-sealing in closed loop** | after stage 5, on recorded partners that change from cold to warm (V00 pairs with a change in answer rate across sessions) | **Go** if the median first release after the change is ≤ 2/ν_fl and satiation is reached in ≤ 1 h in ≥ 80 % of cases. **No-go:** raise ν_fl stepwise (1/5 min, then 1/2 min), and report the probe share in deficit |
| G6 | **Healthy withheld mass** | closed loop over simulated weeks; then nightly in living | **Go** if the sated median withheld share is ∈ [0.1, 0.5] of the ledger and ≤ 0.9 under full deficit. **No-go:** recalibrate κ_f, γ₀, θ_p |
| G7 | **Approach–withdrawal co-release** | Seamless: co-onsets of gaze-to and gaze-away or lip press with smile within 0.5 s, after partner negative evidence vs matched baselines; in the model, λ_min of the approach–withdrawal pair before such co-onsets | **Go** if the human co-onset ratio is ≥ 1.5 (CI excluding 1) *and* the model's λ_min precedes them. **No-go:** the disorganised corner is withdrawn as a claim; the crust keeps both acts with no claim about their collective release |
| G8 | **Censoring is ignorable given the key** (§3.4) | held-out calibration (ECE ≤ 0.05) of p(y \| ξ) on releases from high- vs low-propensity strata | **Go** if the ECE difference between strata is ≤ 0.02. **No-go:** add the propensity p_k as a key feature to ψ (doubly robust), and re-check |
| G9 | **Delayed writes help** | chained V00: next-session prediction of resurfacing topics and of answer rates at old keys, s_del = 0.5 vs 0 | **Go** if Δ NLL > 0 with a CI excluding 0. **No-go:** s_del = 0; withheld atoms keep their keys for recall only |
| G10 | **Preposteriors in real time** | M1: per-frame time with 64 loaded acts | **Go** if p95 ≤ 4 ms. **No-go:** ε_k at 3 Hz and only for the top-16 loaded acts |
| G11 | **Floor probes are not intrusive** | live, first week: operator report; probe share | **Go** if not judged odd. **No-go:** probes limited to gaze and soft-smile acts (the least intrusive bids) at the same rate |
| G12 | **Elastic consolidation** | GEM BWT ≥ −0.02 nats/frame over 30 simulated nights; no stability-gap dip > 2× the nightly change | **No-go:** halve adapter steps, raise the anchor weight |

### 14.3 Further open parts, stated

- The constants of S1–S8 come from the reduced checks and from the parents. Their human values are fit only where Seamless identifies them (G1, G3, G4). The rest sit in innate boxes and are swept.
- **Seamless does not show withheld bids.** The withheld ledger, delayed writes, futility let-go and detachment are tested only through their predictions about later releases, and in living.
- The scratch checks use one key and one opposed pair. Interactions across 224 key directions and 64 acts (routing competition, cascades between bids for different keys) are unchecked.
- The partner's held bids (§6) are read through the mirror crust with her weights. How well that reads anyone is untested beyond Fx1's G2.
- The mice-derived deprivation timescales (Fn5 §5.7) are kept as temperament boxes. Human values are unknown, and a face-and-voice bond is an untested human assumption.
- Kokoro's realised prosody range, gaze offset on the avatar, and the AEC residual are not yet known.

---

**Sources used.** Round-G, round-F and round-E 00-brief.md; round-E/pre-s7-fixes.md; problem-internal-state-v2.md; problem-internal-state.md; brief.md Principles; constraints.md; round-A/00-designer-brief.md; round-B/00-brief.md §3; report.md report 24 §7. Parents in full: round-F/Fn5-secure-base.md and round-F/Fx1-held-crust.md. Round-D critic-CD1, CD2 and CD3, their D4 sections. No round-F critiques existed at writing. [mem], unchecked here: Bowlby (working models; protest, despair, detachment; self-perpetuation of working models), Ainsworth, Sroufe and Waters 1977, Main and Solomon (disorganised attachment), Mesman et al. 2009 via Fn5, Gottman's bids, Dieterich's aging law, Tronick's rupture and repair.
