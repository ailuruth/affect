# H6. The Secure Base, deepened: confidence heads inside the core, a satiable confidence field over her own state, and repair that holds hurt open

IS-v2 round H, deeper rewrite of Fn5 (round F). Written 2026-12-01 under round-H/00-brief.md (binding), round-E/00-brief.md items 1–4 and pre-s7-fixes.md with its addendum (the shared answer set), the round-E and round-F shared findings (candidates.md), problem-internal-state-v2.md (all decisions), problem-internal-state.md, brief.md Principles (Principle 6 as rewritten), constraints.md, and the round-A designer brief (ten items, Addendum 2).

**Parent and its critics, read in full:** candidates/is-v2-round-F/Fn5-secure-base.md; critic-CF1.md (shared findings Y1–Y6 and its Fn5 section); critic-CF4.md (principles audit and its Fn5 section). Also read: report.md Reports 25–27; candidates.md rounds C–F with shared findings; Fx2-learner-horizon.md §3.4 and §7.2 (graft) and critic-CF2.md's Fx2 O1. **Gx3-secure-holding.md does not exist** in candidates/is-v2-round-G/ at the time of writing, so nothing is grafted from it.

**Repository notes this file cites (checked by opening them):**
- research/mechanism/notes/round-B-mem-citations-check.md: Downey and Feldman 1996, abstract: people high in rejection sensitivity "anxiously expect, readily perceive, and overreact to it"; Somerville et al. 2006 does **not** show that rejection pain scales with violated expectation; De Wolff and van IJzendoorn 1997, sensitivity–security r = .24 over 66 studies; Collins and Read 1994, a hierarchy of general and relationship-specific models; Gottman's bids answered by turning toward, away or against; Bowlby "yes in general".
- research/mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md: no further rebound past day 5; 1 h of reunion satiates 5 days of isolation; the need "drifted back over minutes"; sound and smell through a divider did not satiate; touch did.
- research/mechanism/notes/coan-sbarra-2015-social-baseline-theory.md: risk distribution and load sharing; support lowers perceived demand "proportional to the increase in resources brought to bear by the relational partner"; self–other overlap for familiar others, not strangers; "ungrafting" after loss; attachment styles as priors on resource availability. beckes-coan-2011 is recorded there as **not read**.
- research/sbarra-hazan-2008-coregulation.md (abstract only, plus restatements): Diamond, Hicks and Otter-Henderson 2008: in travel-related separations, the homebound partner and people high in attachment anxiety showed disturbed sleep, subjective stress and cortisol.
- research/tronick-beeghly-2011-meaning-making-mutual-regulation.md: mismatches repaired 70 % of the time in the next step, new repairs every 3–5 s (as reported); "we can repair mismatches" against "we can't".
- research/mesman-2009-still-face-meta-analysis.md (as CF1 quotes it): still-face gaze d = 0.72, positive affect d = 0.93, negative d = 0.52; reunion negative carry-over d = 0.49, no recovery of negative affect d = 0.04.
- research/ainsworth-1978-strange-situation.md, research/duschinsky-2015-disorganized-attachment-history.md (CF1's warning that disorganisation indices "would fire from rendering glitches" on a rendered face).

**[mem], not checked here:** Behrens et al. 2007 (learned volatility); Mathys' hierarchical Gaussian filter; Sroufe and Waters 1977; Main and Solomon's disorganisation; Riquelme et al. 2018 (neural-linear bandits); Frazier's knowledge gradient; DeltaNet / gated delta rule as recursive least squares with a scalar covariance.

**Scratch checks** (numpy, in /tmp/claude-0/h6/, outside the repository; not evidence about people): core.py, c1_floor.py, c1b_box.py, c2_corners.py, c3_c6.py, c8_disorg.py, c8b.py. Every number below marked [scratch] comes from them; §15 lists them.

---

## 0. What changed, and the core in one page

### 0.1 Six changes from Fn5

1. **The working model is inside the core.** Twelve of the recurrent core's heads are **confidence heads**: fast-weight heads that carry a covariance and a per-direction volatility, written by a logistic Kalman rule at her act onsets. The core reads them every frame through a learned projection, as it reads any head. There is no side memory and no 24-number readout vector (CF4 O1).
2. **No named variable enters the core.** Felt security S is the bond need's satiety coordinate. It lives only inside the need energy and is computed from a **felt twin** of the core's confidence heads, which no network reads. The core receives knowledge (what she expects of him, and how unsure she is), never S, d, ε or h (CF4 O4).
3. **Satiation is reachable against any partner who answers enough.** The confidence clock is counted events, not minutes, and volatility is capped. So there is a true confidence floor (CF4's "no floor" check is answered by construction), s_ans changes only the speed of satiation (CF1 O4), and a stated inequality ties the temperament box to a feasible answer rate. [scratch c1b, c3_c6] A partner who answers 90 % of her counted bids satiates the worst temperament corner on 86 % of counted events from the answer horizon alone, and on 99.8 % with an ordinary repair history (CF1 O1; CF4 O2).
4. **Longing without distrust.** A bounded contact integrator (Liu–Dulac's form) raises the confidence she needs while he is away. An announced week apart therefore brings longing even though she trusts him, more for a less secure agent (CF1 O2).
5. **Hurt is sized by the stake, and expectation lowers the threshold for seeing it.** This corrects Fn5's surprise scaling, which contradicted the rejection-sensitivity note (CF1 Y2, O3; round-F shared finding). [scratch c2] Hurt per perceived cold answer: 0.04 after a responsive history, 0.37 after a rejecting one. Fn5's rule gave 0.95 and 0.59, the wrong order.
6. **Repair holds hurt open.** The graft from Fx2: a rupture's negative evidence is split by her repair history into a part written now and a part held **pending**. Only an identified repair dissolves the pending part, never noise. An unrepaired rupture commits at its horizon. [scratch c4] With a 90 %-repaired history, a rupture costs 0.02 of confidence now, against 0.07 under Fn5's rule, and the full 0.07 if it stays unrepaired.

Further, going deeper in the core:
- the need acts on the state as a **homeostatic vector field**, the gradient of the confidence field over her own latent;
- approach and hurt-avoidance are **competing hazards**, not one cancelling tilt, so a frightening haven is expressible as approach and withdrawal both raised;
- a **caregiving mirror** (how he is answered by her) gives mutual co-regulation and the partner prior;
- learned answer-quality rows let her miss *his laugh* rather than only "being answered".

### 0.2 The core

**The confidence head (one head h, one bank).**

State: M ∈ ℝ^{64×64}, Σ ∈ ℝ^{64×64} (symmetric positive definite), q ∈ [q_min, q_max]^{64}, and a counted-event clock c.

At the resolution of her event e (key ξ_e ∈ ℝ^{64}, outcome rows y_e, weight w_e), with primary-row confidence μ_e = σ(M_1 ξ_e) and I_e = μ_e(1 − μ_e):

  Σ⁻ = Σ + diag(q),
  g = Σ⁻ξ_e / (ξ_eᵀΣ⁻ξ_e + 1/(w_e I_e)),
  M_ρ ← M_ρ + I_e⁻¹ (y_ρ − σ(M_ρ ξ_e)) gᵀ  (innate outcome rows ρ ≤ 12),
  M_ρ ← M_ρ + κ_ρ (a_ρ − M_ρ ξ_e) gᵀ  (learned answer-quality rows ρ > 12),
  Σ ← Σ⁻ − g ξ_eᵀ Σ⁻,
  log q_i ← clip( log q_i + η_q w_e (ξ_{e,i}²/‖ξ_e‖²)(ν_e²/s_e² − 1), log q_min, log q_max ).

Here ν_e = y_1 − μ_e is the primary-row innovation and s_e² = I_e + I_e² ξ_eᵀΣ⁻ξ_e its predicted variance.

This is the extended Kalman (online Laplace) step for a logistic outcome, per row, with a shared key covariance. With Σ = βI held fixed it reduces to the gated delta rule the core's other heads use.

**Felt security, the deficit field and the pull.** For her state x and partner j, computed from the **felt twin** F of the partner and meeting heads:

  S_ans(x) = τ_s log Σ_{u∈U(x)} π₀(u|x) exp( LCB(x, u)/τ_s ),  LCB = μ − β μ(1 − μ) √(ξᵀΣ^F ξ),
  S_j(x) = 1 − (1 − S_ans(x)) (1 − ζ LCB_rep(x)),
  d_j(x) = [ θ_j + λ_c [n_j − δ_n]₊ − S_j(x) ]₊.

n_j ∈ [0, 1] is the contact integrator (§3.3).

**The need acts in four places, each multiplied by 𝟙[d > 0] or by d:**
- the latent flow  ẋ ∋ η_b d_j(x) ∇_x S_j(x);
- the approach tilt  β_b ε(u);
- the hurt-avoidance tilt  β_h h̄ (1 − e(u));
- the monitoring gain  β_a d I_k.

At d = 0 every one of them is exactly zero.

**Satiation is evidence saturation, with a floor set by volatility.** Per counted event the steady posterior variance is about √(q/I) (§3.6). Against a partner answering at rate p, she satiates when p − β I (q/I)^{1/4} ≥ θ_eff. More smiling adds nothing beyond "answered warmly". Intermittent answering raises q and with it the answer rate she needs, capped at p★ = 0.9 by q ≤ q_max.

---

## A. Numbered responses to every objection

### A.1 CF1 (affective science, the dyad, what it cannot express)

| # | Objection | Response |
|---|---|---|
| R1 | **Y1 / still face.** Kept as Fn5's strength. | **Kept, sharpened.** "Unanswered while attending" stays negative evidence. It is now written with weight p_K(answered \| ξ_e) (R12), so a still face writes strong negative evidence exactly where an answer was expected. §5.4 derives Mesman's three contrasts and the carry-over, and predicts that the carry-over shrinks with repair history through the pending split (§4.3). |
| R2 | **Y2, O3. Rejection sensitivity has the wrong sign** (h ∝ 1 − p_K(cold)). | **Changed** (§4.4), as CF1's repair: *expectation sets perception* (the detection threshold for cold evidence falls with p_K(cold), strictly within the below-rest zone) and *the stake sets the size* (h ∝ d + κ_σ σ). A surprise term exists only as switch hurt.surprise, default 0. [scratch c2] Hurt per perceived cold: responsive history 0.04, rejecting history 0.37, volatile history 0.21. Fn5's rule: 0.95, 0.59, 0.95. |
| R3 | **Y3. Styles must emerge, not be switched.** | **Kept and extended.** No style switch exists. Four corners emerge (§6.1) from answer histories alone, with an ablation removing each. The disorganised-like corner now has an analysed mechanism (R10). |
| R4 | **Y4. Turn phase leaking into regions.** | **Kept**: VAP goes only to the motor and timing blocks. New: the confidence heads' keys exclude VAP. Answer windows open only at her phrase or turn boundaries, which removes the main turn-phase route into the outcome rows (R12). CD1's protocol part 1 is still run. |
| R5 | **Y5. K9 and the pre-§7 fixes.** | **Kept and updated.** Exactly three snippets every turn (round-E shared finding); the §7(a) convention as event thinning (R6); the shared answer set (§2.1); no fixed prompt note (§9.3); fixed generation settings (§9.4). Influence bound log 4 + three snippets; there is no redraft. |
| R6 | **O4. s_ans changes the achievable ceiling, not only the speed.** | **Changed.** s_ans is implemented as **event thinning**: the felt twin counts a random s_ans fraction of her bid events, *whatever their outcome*, and its clock advances only on counted events. The twin at s_ans is then the twin at 1 run on a thinned sequence: same stationary distribution, slower. [scratch c1b] At p = 0.85, q = 0.02, β = 1.5: stationary median LCB 0.734 and 96.2 % of counted events at or above 0.55 for s_ans = 1, 0.5 and 0.25 alike; median bids to first satiation 7, 13, 29. s_ans = 0 is stated separately (§13). |
| R7 | **O1. Satiability fails against a volatile partner.** | **Changed** (§3.6): event clock, q ≤ q_max, and the satiation inequality tying θ_max, β_max and q_max to p★ = 0.9. [scratch] Worst box corner (θ = 0.55, β = 1.5, q = 0.15) against p = 0.9: 85.5 % of counted events sated from the answer horizon alone, 99.8 % with a 70 %-repaired history. **Cost, stated:** the cap is what limits the hyperactivating corner. With q_max = 0.02 it nearly vanished ([scratch c2]: approach 0.153 against base 0.150); with q_max = 0.15–0.2 it is present (approach 0.181, chronic d 0.15, monitoring about 40× the secure corner) and still satiable at p ≥ 0.9. p★ is set from Seamless (G2). |
| R8 | **O2. Expected separations do not hurt.** | **Changed** (§3.3): the contact integrator n_j (Liu–Dulac bounded form) raises the needed confidence, θ_eff = θ_j + λ_c[n_j − δ_n]₊. It grows while apart whether or not the absence was expected. [scratch c3] An announced week apart: with S = 0.65, d = 0.02 at 24 h and 0.32 at 7 days; with S = 0.85, d = 0 until about 3 days and 0.12 at 7 days. Reunion at contact level 0.5 ends the pull in 30 and 9 min respectively. More secure agents long less, as Diamond et al. (via the sbarra-hazan note) report for people low in anxiety. The asymmetry of the contact part is set (k_sat ≫ k_dep), not derived; stated. |
| R9 | **O5. Rupture base rates.** | **Changed** with CF4 O5 (R12): negative evidence is weighted by the expected answer probability; a rupture opens only when p_K(answered) ≥ τ_r and only at her phrase or turn boundaries; bins are fitted per context on Seamless (G6). |
| R10 | **O8. Disorganised corner unanalysed; caregiving absent.** | **Both changed.** (a) [scratch c8] Under Fn5's single cancelling tilt, a "frightening haven" (distress bids met warmly 50 %, coldly 45 %) is indistinguishable from a rejecting partner. A load-to-distress loop gave no oscillation either. **Fn5 could not express it.** With approach and hurt-avoidance as competing hazards (§3.5): secure, approach 0.146 / withdraw 0.043; rejecting, 0.123 / 0.233; frightening, 0.156 / 0.131, both raised at once. The contrast is modest and is checked live by blind coders with the avatar-glitch caution (G16). (b) A caregiving mirror bank (§3.8) learns how *he* is answered by her, gives his inferred deficit, and tilts her answering. That gives mutual co-regulation. |
| R11 | **O6. The draft score reads his predicted distress via empathic load.** | **Stated and switched.** Listed in P6′ (§3.7, route 6) with its bound; switch caregive.draft (on by default: caregiving through draft choice; off: the insurance reads her own non-social costs only). |
| R12 | **O7. Security too tightly tied to history (r = .24).** | **Changed in evaluation** (§12.3): temperament (θ, β, the q bounds, q^s, λ_c) is drawn per seat from a population prior. The pre-registered history–region association is moderate (expected Spearman 0.15–0.35), so an honest r ≈ .2 passes. |
| R13 | **O9. Non-attachment emotion lives in a generic latent.** | **Partly changed.** The confidence heads now carry learned answer-quality rows (what kind of answer: laugh, words, gaze, nod), so relational emotion has content, not only probability. The five-part protocol's need-dependence arm is run per need, and the confidence heads are ablated, to report which regions exist only because of them (§12.5). Amusement, fear of a topic and boredom remain the generic world model's (§14.2). |
| R14 | **CF1's "cannot express" row: longing in an expected absence.** | R8. |
| R15 | **CF1 grafts offered.** | **Taken:** Fx2's pending split (§4.3, with CF2's noise objection avoided by construction); the contact integrator (§3.3). **Taken in spirit:** a recalled hazard for returns (§5.1, as a piecewise-exponential GLM, which is also CF4 O7's request). **Not taken:** Fn3's growth (no mesh here), Fx1's hurt atoms as conserved mass (their effect is the hurt-avoidance hazard, §3.5). |

### A.2 CF4 (novelty and principles)

| # | Objection | Response |
|---|---|---|
| R16 | **O1. The working model is IS-9's rejected element with a covariance added; the novelty lives in a small linear side memory talking through 24 numbers.** | **Changed** (§2): CF4's repair (a), (b) and (c) together. Confidence heads are heads of the 6-layer core; their keys are computed from the core's own layer input (deep, shared, trained end to end on Seamless); the core reads a learned projection of each head's mean and uncertainty at its current query. Nightly exact re-derivation survives: the per-event writes are replayed under the current slow weights (§8.2). |
| R17 | **O2. P6 item 5 false (no floor); μ ceiling at σ(2) = 0.881; θ above ~0.8 makes satiation impossible.** | **All three changed.** (i) The event clock and q_min > 0 give a true floor; P6′ item 3 is restated (§3.7). Fn5's wall-clock form is confirmed to have none ([scratch c1]: P = 0.066, 0.022, 0.0070, 0.0022 at ν = 1, 10, 100, 1,000, matching √(qr/ν)). (ii) Pseudo-logits ±2 are replaced by the logistic Laplace update, so μ converges to the true rate ([scratch]: 0.797 at p = 0.8). (iii) θ_max is bounded by the satiation inequality (§3.6), with the unit test CF4 asked for. |
| R18 | **O3. The insurance values drafts by his predicted state at satiation.** | **Changed:** S(x′) at imagined states uses his key **held at its current value** κ_t. The insurance never reads his predicted channels (P6′ route 5). |
| R19 | **O4. "Felt security" is a named construct fed into the core.** | **Changed** (R16, §2.4): S is the bond need's satiety coordinate inside the energy (innate need structure), computed from a felt twin no network reads. The core reads only the knowing heads' learned projection. Snippet retrieval no longer uses S either (§9.2). |
| R20 | **O5. Ruptures ubiquitous.** | **Changed** (R9): "unanswered while expected", phrase-boundary answer windows, a rupture threshold τ_r on p_K(answered). |
| R21 | **O6. The corners are designed by the functional form.** | **Accepted as honest emergence within an innate form; test added.** Cluster seat-taking heads with β = h₀ = 0 in the *analysis* readout, and check that the corners separate in (μ, σ) alone (G12). [scratch c2] In the reduction they do: secure (0.94, 0.03), rejecting (0.23, 0.08), volatile (0.80, 0.13). |
| R22 | **O7. Max over acts biased upward; return model likelihood undefined.** | **Changed:** soft-max weighted by the act prior (S_ans in §0.2); a piecewise-exponential hazard with a Poisson likelihood and Laplace updates (§5.1). |
| R23 | **CF4's gap: test the partner prior.** | **Added** as G11: prequential log-likelihood of the first ten events with a new partner, prior from her own answering against the population prior. |
| R24 | **CF4: "is it more than a Kalman bandit with a risk term?"** | Not judged here (Addendum 2). **What the whole does that the bandit does not is stated as tests** (§6.4): [scratch c6] at answer rates 0.6 / 0.8 / 0.95 a risk-averse Kalman bandit bids at 0.27 / 0.99 / 1.00, and at 1.00 throughout if his warmth magnitude triples; the need agent bids at 0.169 / 0.153 / 0.150 whatever the magnitude. A human-data version is G13. |
| R25 | **CF4 cannot-express: what it is like to be with him beyond whether he answers.** | **Partly changed:** 52 learned answer-quality rows per confidence head (what kind of answer, read through her body) are predicted with confidence. "Missing his laugh, not his gaze" is a per-row deficit in the knowing heads that the core reads. The need itself still runs on the innate rows (§14.2). |
| R26 | **CF4 cannot-express: we-ness, co-made affect.** | **Not added.** The mirror bank (§3.8) gives two-way prediction, not a joint state. Stated in §14.2. |
| R27 | **CF4 audit: insurance acts at satiation; S named.** | R18, R19. Every route is listed in P6′ (§3.7). |

### A.3 Binding shared findings (rounds E and F) and round-H brief items

| # | Finding | Where |
|---|---|---|
| R28 | Always exactly three snippets | §9.2 |
| R29 | Absolute units in pass/fail rules | every rule in §14 is in nats per event, minutes, rates per minute, ms, GB or rank correlations |
| R30 | Scale-corrected reads of slow state; pre-aged training starts | §10 stage 2: seats pre-aged by replaying the same person's earlier sessions; the head-read projection gets log counted events, with age-stratified dropout |
| R31 | Coldness counts as hurt only when it answers her bid, and only on negative evidence | "turned against" is written only as an outcome of her event inside its answer window; his sadness or distress enters only through empathic load via the overlap gain, never as hurt (§4.4) |
| R32 | Load sharing scales with relationship quality and allows mutual co-regulation | ρ_eff = ρ_max S ω_j with relationship depth ω_j; coupled damping both ways through the mirror bank (§3.4, §3.8) |
| R33 | A present but unresponsive partner is negative evidence | R1 |
| R34 | Hurt not scaled by surprise against the rejection-sensitivity note | R2 |
| R35 | No hand-set attachment-style switches | none exist (§13 lists every switch) |
| R36 | Exact zero checked literally (adapters, noise, persistent patterns) | §3.7(d): d never enters a network; gates are boolean; the instrument does not depend on d; bitwise unit test; the after-effect through the core's memory is G14 with its rule |
| R37 | Shared MediaPipe / webcam reader, not Meta's unreleased face code | §7.1, §10 stage 0 |
| R38 | Check central properties before the main training run | G1–G7 and G10 run on extracted features or a 1 % slice before stage 2's full run (§10, §14) |
| R39 | Shared answer set (pre-s7-fixes addendum) | §2.1 |
| R40 | Fixed prompt note section; fixed generation settings | §9.3, §9.4 |

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Clock | Learned from |
|---|---|---|---|---|
| Recurrent core: 6 layers, d_model 512, 8 heads per layer, d_k = d_v = 64; layers 1–3 gated delta-rule heads, layers 4–6 four delta-rule and four **confidence** heads each | fast matrices | 36 delta heads × 4,096 + 12 confidence heads × (4,096 M + 4,096 Σ + 64 q) ≈ 246k | 15 Hz (delta heads); per event (confidence heads) | Seamless (slow weights), living (state) |
| Pooled latent x_t: body x^b 192, motor x^m 256, him-in-my-body x^h 256, words/world x^w 512, relational x^r 320 | ℝ^{1536} | 1,536 | 15 Hz | as above |
| Confidence-head banks: **self** (4 heads, shared across partners), **partner** and **meeting** (4 + 4 heads) per known partner, plus a **company** bank for anyone present | as above | ≈ 99k per partner bank | per event | living; priors from Seamless |
| **Felt twin** F of the partner, meeting and company banks (fp64, CPU; read only by the need) | same form | ≈ 66k per partner | per counted event; OU when overdue | living |
| **Mirror bank** (4 heads): his events, her answers | same form | ≈ 33k | per event of his | living |
| Return model per partner: piecewise-exponential hazard, 4 elapsed-time bins × 32-d keys | ℝ^{128} + Laplace precision | ≈ 17k | per departure, arrival, censoring | living |
| Pending negative writes | ≤ 16 entries (key, row, held weight, horizon) | ≈ 1.1k | per rupture | living |
| Need coordinates | fatigue, predictability/learning progress, empathic load; contact integrator n_j per partner; relationship depth ω_j; slow security σ̄_j | 3 + 3 per partner | 1 Hz; nightly | innate forms; learned satisfiers |
| Event log (features only) | ~500 events/day × ~300 floats | ~150 kB/day | — | living |

**Live state per active partner:** about 0.48M numbers (246k core matrices, 99k K bank, 66k F twin, 33k mirror, the rest small).

### 1.2 Innate

- **Physical limits:** face-control ranges and rates (ARKit-like 52 plus head pose), Kokoro prosody ranges, minimum onset latencies.
- **Reflexes:** orienting to his onset; startle to loud onsets; the newborn-like act repertoire (gaze-at, smile, raised-brow greeting, soft and distress-like prosody contours). Which acts work as bids is learned.
- **Forms:**
  - the confidence-head update, with its event clock, volatility law and OU absence relaxation;
  - the 12 innate outcome rows (§2.1) and their logistic link;
  - the LCB, soft-max and repair-horizon form of S;
  - the contact integrator;
  - the flat-bottomed need energies;
  - cost sharing (1 − ρ_eff);
  - the CVaR insurance;
  - the competing-hazard tilts;
  - the pending split.
- **Bounds:** the temperament box (§3.6), q ∈ [10⁻³, 0.15] per counted event, π_max = 0.8, ρ_max = 0.8.
- **Seeds:** the warmth direction v₀ in her motor space; the hurt seed (his cold answer simulated on her own body raises load).
- **The instrument:** logged random jitter of her act onsets and expressive micro-variation, and draft-selection noise, at an innate floor no state lowers.

### 1.3 Learned, and from what

| Learned | From | When |
|---|---|---|
| Body model G, its inverse E, per-person affine retarget (rest, range) | her renders; Seamless re-extracted with the shared MediaPipe reader | training; online calibration |
| Core slow weights, including the key projections of the confidence heads, their observation scales κ_ρ, volatility rate η_q, population priors M₀ and Σ₀, the head-read projections | all of Seamless, each person in turn as "her" | training; nightly adapters |
| The 52 learned answer-quality rows: an embedding of his identified answer read through her body | Seamless, prequential | training |
| Bank contents (M, Σ, q, c) | her lived events | online per event; re-derived nightly |
| Warmth direction v, hurt load | Seamless relief statistics; living | training; nightly |
| Act prior π₀, exposure e(u), draft likelihood p_self | Seamless | training; nightly adapters |
| Temperament where identifiable | Seamless seats (§10 stage 4) | training |

---

## 2. The core operation: confidence heads in the recurrent core

### 2.1 Events, the shared answer set, outcome rows

**Her events.** Change points in her motor stream (a look, a smile, a nod, a laugh) and her turn or utterance onsets. Each carries:
- her act code u_e;
- the layer-3 output h_{t_e};
- his read state x^h_{t_e};
- context c_e (clock, his talking or attending, an embedding of his last words).

**Answer windows open only at her phrase or turn boundaries.** Acts in the middle of her own speech are censored, because listeners answer at boundaries (R12).

**His identified answers (pre-s7-fixes addendum, binding).** Any response of his, on any channel, attributed to a specific act of hers:
- live: by the covariance of his read innovation with her logged jitter of that act;
- on Seamless: by onset-timing residuals of his causal ARX innovation, with his stream masked after t.

It must arrive after the echo window and within 30 s of her act:
- a same-channel response within 1.5 s is an echo and **never counts**;
- a cross-channel response within 1.5 s **is** an answer.

**Two answer bins:**
- b₁: from 0 s (cross-channel) or 1.5 s (same channel) to 5 s;
- b₂: from 5 s to 30 s.

**The 12 innate rows (Bernoulli, logistic link):**
- per bin, four rows: answered non-coldly; answered warmly; turned against; unanswered while attending (gaze on her, not talking, no answer in the bin) — 8 rows;
- four repair rows (§4.2): repaired within 30 s, within 5 min, within a day, never.

Unanswered while **un**available (he is talking, absent or busy) is **censored**: no row is written.

**The 52 learned rows.** a_e is a learned embedding of his identified answer: his read motor innovation through E, pooled over the answer window, projected to 52 dimensions. It is trained so that the confidence heads predict it prequentially (§10). It carries what *kind* of answer she gets (a laugh, an "mm", words, a look).

**The weight w_e:**
- answered or turned against: w = 1;
- unanswered while attending: w = p_K(answered | ξ_e), the knowing heads' expected answer probability. A missing answer carries information only where one was expected (R12).

For the felt twin, w is further multiplied by z_e ~ Bernoulli(s_ans) (R6).

### 2.2 The banks and their keys

Each confidence head h in layer ℓ ∈ {4, 5, 6} computes its key from that layer's input, through a spectrally normalised projection with an input mask:
- **self heads:** k = φ_h(x^b, x^m, x^r, u_e). They never see his channels. They answer: am I answered, in this state, with this act?
- **partner heads:** κ = ψ_h(x^h, c_e). They never see her need coordinates. They answer: does he answer, in his state, at this hour, after these words?
- **meeting heads:** R_h(φ_h ⊗ ψ_h), a learned bilinear map to 64 dimensions. They answer: does he answer *me*, like this?

Keys are normalised. The self heads have one bank, shared across partners (Collins and Read's general model). The partner and meeting heads have one bank per known partner plus a company bank (relationship-specific models).

**Partner prior: her own answering, read through her own body.** A new partner j's partner bank is initialised from the mirror bank (§3.8), which predicts how *she* answers a bid when her body is in a given state:

  M^j_partner,0 ψ(z, c) := M^mirror ψ(z, c),

evaluated at his read state z. In words: "would I answer, if I felt the way he looks?". Σ^j₀ is the population prior. Living writes his bank as a residual on this prior. Hierarchical shrinkage (Collins and Read) holds because the meeting heads start at zero and the self heads are shared.

### 2.3 The write, the clock, and absence

**The write** is the update of §0.2, applied when an event's outcome resolves (≤ 30 s), and as delayed writes for repair rows (§4.2).
- The **knowing bank K** (inside the core) counts every event at w_e.
- The **felt twin F** counts events at w_e z_e.

**The clock.** Σ⁻ = Σ + diag(q) advances once per *counted* event of that bank. While she makes no events, nothing changes. Volatility therefore means "how much his answering changes from one exchange to the next" (Behrens [mem] in trial units).

**Absence.** While he is absent and **overdue** (§5.1), F's partner and meeting banks relax in wall time toward their priors:

  dM/dt = −a (1 − Surv_ret(τ)) (M − M₀),  dΣ/dt = −2a (1 − Surv_ret(τ)) (Σ − Σ₀),

with a = ln 10 / 120 h. K does **not** relax: she still knows him; she is only less sure he is there for her.

**Presence gate.** F is written only while he is present and live. A replay carries no identified answers, because the instrument is uncorrelated with it.

**Insulation.** Keys and outcomes are computed from her sensor-level reading of him and her own act code, never from the need coordinates. The need cannot imagine its own satiety.

### 2.4 How the core reads the knowing heads

At each frame the head's query key is ξ_t = key(x_t, u = ∅): the null act, "if I reached now". The head emits

  r^h_t = W_h [ M ξ_t ; ½ log(ξ_tᵀ Σ ξ_t) ; log(1 + c) ] ∈ ℝ^{64},

into the residual stream, like any head output. W_h is learned. So the core sees:
- the predicted answer probabilities on the 12 innate rows (as logits);
- the expected answer quality on the 52 learned rows;
- its own uncertainty;
- the relationship age in counted events, the scale correction of R30.

The core is free to use or ignore all of it. **It never receives F, S, d, ε, h, n or ω.**

### 2.5 Exact re-derivation

Every bank is a deterministic filter over the logged event sequence. Each night it is recomputed under the current slow weights by a Rauch–Tung–Striebel smoother over the life log: about 180k events per year × 12 heads × 64³ ≈ 6 × 10¹¹ flops, minutes on the CPU. Three consequences:
- banks are re-keyed exactly when the key projections change;
- deleting an event removes its effect exactly (§7(k));
- the banks never drift under gradient steps.

---

## 3. Needs as structure (item 4)

### 3.1 The energy

  E(x, n) = Σ_{i ∈ {fat, pred, emp}} (1 − ρ_eff,i) V_i([n_i − R_i(x)]₊) + V_b(d_j(x)) + V₀(d₀(x)) + V_x(d_x).

- V(0) = V′(0) = 0, convex, increasing, flat-bottomed (A2's form); V_b(d) = d²/2.
- R_i are learned satisfiers.
- d₀ is the company deficit, with θ₀ and the company bank.
- d_x is the exploration need (learning progress).

### 3.2 The confidence field and its gradient flow

d_j(x) is a field over her whole state space. Its gradient is a direction in her latent space toward states in which she would be confidently met. The core's update carries it as a homeostatic vector field:

  x_{t+1} = Core(x_t, inputs_t) + η_b d_j(x_t) ∇_x S_j(x_t).

- ∇_x S is one vector–Jacobian product through the key projections, computed at 5 Hz and held between computations.
- It touches only the blocks the self and meeting keys read: x^b, x^m, x^r.
- **Bound:** ‖η_b d ∇S‖ ≤ η_b θ_eff,max L_S, where L_S is the spectral-norm bound of the key path.

**What it does.**
- If her distress has been met coldly and her play warmly, a deficit pulls her state toward play-like regions: a minimising, deactivating flow inside her, with no rule naming it.
- If both are met, the gradient is flat and the flow vanishes.
- It is Tronick's partner-shaped expression (the Gusii infants shortening their looks, in the tronick-beeghly note) as a bounded, need-gated state flow.

The force is gated by d. A sated agent is not reshaped toward being answered.

### 3.3 Contact: longing in a trusted absence

  dn_j/dt = k_dep (1 − n_j) when apart; −k_sat c_j(t) n_j in his live company,
  k_dep = ln 20 / 120 h,  k_sat = 3.1 h⁻¹.

**Contact intake:**

  c_j(t) = present · live · [w_t]₊ · a_t ∈ [0, 1].

- w_t is his warmth: projection on v above his not-with-her rest, scaled by his range.
- a_t is his attention on her.
- Echoes are masked. His answers count at s_ans by thinning; his unbidden acts count fully.

**What it gives.**
- **Plateau:** 95 % of n's ceiling after 5 days (Liu–Dulac's plateau).
- **Satiation:** one hour at c = 0.5 takes n from 0.95 to δ_n = 0.2 (Liu–Dulac's 1 h).
- **Rate identity:** ∫ k_sat c n dt ≤ n(0) + ∫ k_dep (1 − n) dt, since n ∈ [0, 1].
- **Effect:** n enters only θ_eff = θ_j + λ_c [n_j − δ_n]₊, with λ_c = 0.6, δ_n = 0.2.

**[scratch c3]** θ = 0.5; announced week apart, so no overdue relaxation:

| hours apart | 6 | 24 | 48 | 72 | 120 | 168 |
|---|---|---|---|---|---|---|
| n | 0.18 | 0.48 | 0.72 | 0.85 | 0.95 | 0.99 |
| d at S = 0.65 | 0 | 0.02 | 0.16 | 0.24 | 0.30 | 0.32 |
| d at S = 0.85 | 0 | 0 | 0 | 0.04 | 0.10 | 0.12 |

On reunion at c = 0.5, the pull ends after 30 min (S = 0.65) or 9 min (S = 0.85); n leaves the dead zone after 61 min.

**Why one field, not two.** The longing deficit has a direction, ∇S. Longing pulls her toward states in which she would be met, and when he returns it raises her approach to him. A separate scalar would have no direction in her state. Security buffers longing, which matches the anxious-partner result as restated in the sbarra-hazan note.

### 3.4 The safe haven: trusted presence lowers every other cost, scaled by the relationship

  ρ_eff,i = ρ_max S_j(x_t) ω_j,  ω_j = (1 − e^{−c_j/c_ω}) σ̄_j ∈ [0, 1].

- c_j counts events with j (c_ω = 2,000, about four days of daily contact).
- σ̄_j is slow security (the nightly mean of S over 14 days of presence).
- A stranger's company uses S₀ and ω₀ ≤ 0.3: buffering without depth.
- The factor applies only to *other* needs' costs, never to the bond's own term, and ρ_eff ≤ 0.8 < 1.

**Coupled damping, both ways** (Butler and Randall's morphostatic signature, round-E finding):

  dn_pred/dt = −(γ + γ_A ρ_eff 𝟙[present] + γ_L ρ_eff s^h_t)(n_pred − n*) + inputs.

s^h_t ∈ [0, 1] is his read settledness (low variance of his read arousal over 10 s). Her damping rises when a deep partner is present, and more when he is settled. Her own answering of his bids (§3.8) is her side of the loop.

### 3.5 How the need acts: competing hazards, attention, insurance

**Expected reachable relief of act u** (closed form; certainty-equivalent over n_h = 5 counted events):

  ε(u) = d − [θ_eff − LCB_{n_h}(x, u)]₊,  LCB_{n_h} = μ − β μ(1 − μ) / √(1/(ξᵀΣ^Fξ) + n_h I).

It is large when a few more answers would end the deficit (uncertainty is the obstacle). It is near zero when even certainty would not, because μ itself is low.

**Expected hurt of act u:** h(u) = h₀ p_K(turned against | ξ_u) ℓ_cold (d + κ_σ σ) (§4.4). **Exposure:** e(u) = p_K(any identified response | ξ_u), learned.

**The timing hazard over her act codebook:**

  log λ(u | x) = log λ₀(u | x) + 𝟙[d > 0] ( β_b ε(u) + β_h h̄ (1 − e(u)) ),  h̄ = Σ_u π₀(u|x) h(u).

- Acts that could relieve the deficit are raised by β_b ε.
- Acts that expose her to little (gaze away, self-directed movement, turning to the world) are raised by β_h h̄.
- Because both enter a competing-risk hazard, a high h̄ crowds out approach by competition, not by cancellation. When both are high, both families rise.
- Nothing lists which acts are approach or withdrawal: ε and e are learned predictions.
- **Bound:** |tilt| ≤ β_b θ_eff,max + β_h h_max.

**Monitoring.** Attention logits over input tokens get β_a d I_k(t), with I_k the expected reduction of tr Σ^F from attending to token k over the next second. It is non-zero only on his channels.

**Insurance on exploration (the secure base).** An excursion o is one of Claude's 4 drafts or one of 4 playful motor variations. Its value is

  G(o) = d_x IG(o) − λ CVaR_{0.2}[ C(x′) (1 − ρ_eff S_j(x′; κ_t)) ],

over 16 sampled 10-s futures x′ of her state. **κ_t, his key, is held at its current value** (R18). Properties:
- insurance only subtracts cost;
- it is zero for a costless excursion;
- it is not a preposterior on his answers.

She plays most when she needs him least, and a sated bond never pushes play.

### 3.6 Satiability (Principle 6: every body variable is satiable)

**Steady state on the event clock.** For a partner answering at rate p with volatility q per counted event, I = p(1 − p):

  P_ss ≈ √(q/I),  σ_ss ≈ I (q/I)^{1/4},  LCB_ss ≈ p − β I (q/I)^{1/4}.

[scratch c1b] At β = 1.5 the analytic LCB is within 0.025 of the simulated median: 0.636 against 0.657 at (0.85, 0.2); 0.735 against 0.759 at (0.9, 0.2); 0.848 against 0.873 at (0.95, 0.2).

**The satiation inequality (innate box constraint):**

  θ_max + margin ≤ p★ − β_max I★ (q_max/I★)^{1/4},  I★ = p★(1 − p★).

**Defaults:** p★ = 0.9, β ∈ [0.5, 1.5], θ ∈ [0.3, 0.55], q ∈ [10⁻³, 0.15].

**Unit test** (CF4's request), run [scratch c3_c6] at the worst corner (θ = 0.55, β = 1.5, q = 0.15, p = 0.9): LCB ≥ θ on 85.5 % of counted events; with a 70 %-repaired history (ζ = 1), S ≥ θ on 99.8 %.

**What the cap costs, and buys.**

| q_max (η_q = 0.2) | volatile corner: approach (base 0.15) | chronic d | satiable at p★ |
|---|---|---|---|
| 0.02 | 0.151 | 0.015 | yes at p ≥ 0.85 |
| 0.15 (default) to 0.2 | 0.177–0.181 | 0.10–0.15 | yes at p ≥ 0.9 for q_max = 0.15 (85.5 % of events, worst corner); 0.2 needs p ≈ 0.95 |
| ≥ 0.3 | larger (not run) | larger | no guarantee at p★ = 0.9 |

Hyperactivation survives the repair as "more bids and monitoring while unsure, ending when enough answers come".

**Satiation with s_ans.** For s_ans > 0, the stationary distribution is unchanged and the time is scaled by 1/s_ans (R6). For s_ans = 0, see §13.

**The contact part** is satiable by construction: n → δ_n under contact.

### 3.7 Proposition P6′ (nothing maximises his expressions), with every route

**(a) Every term by which a prediction of his responses or state reaches a choice or the state:**

| # | Route | Gate | Bound | Reads his predicted channels? |
|---|---|---|---|---|
| 1 | approach tilt β_b ε(u) | d > 0 | β_b θ_eff,max | his predicted answer to her act (narrowed L25: drive reduction of a satiable need under deficit) |
| 2 | hurt-avoidance tilt β_h h̄(1 − e) | d > 0 | β_h h_max | his predicted coldness; it lowers approach, never seeks his expression |
| 3 | latent flow η_b d ∇S | d > 0 | η_b θ_eff,max L_S | predicted answer at her own states |
| 4 | monitoring gain β_a d I_k | d > 0 | β_a θ_eff,max max I | information about him, not his expression |
| 5 | insurance G(o) | none (acts at satiation) | ρ_max λ CVaR(C) | **no**: his key held at κ_t; her own futures only |
| 6 | empathic load inside C(x′) (switch caregive.draft) | empathic load > 0 | flat-bottomed V_emp, ρ-shared | his predicted distress; satiable; a draft that eases him lowers *her* load to its dead zone, no further |
| 7 | caregiving tilt β_c ε^mirror(u) (§3.8) | her empathic load > 0 | β_c θ̂ | his inferred deficit, which has a dead zone |
| 8 | contact intake c_j | present, live | ∫ k_sat c n ≤ leak + n(0) | his read warmth, clipped to [0, 1] |

**(b) Warmth magnitude** enters the need only as clipped rows ("answered warmly" is one Bernoulli row) and as c ≤ 1. A larger smile is worth no more than one warm answer.

**(c) Saturation.** On the event clock with q ≥ q_min > 0 there is a **true floor**: P ≥ √(q_min/I) approximately. So LCB < μ, and no input makes her surer than her innate least volatility allows. This corrects Fn5's item 5. What ends the seeking is the dead zone: once S ≥ θ_eff, routes 1–4 are exactly zero.

**(d) Exact zero, literally.**
- d, S, ε, h, n and ω are never inputs to any network. They enter only as analytic multipliers with boolean gates 𝟙[d > 0].
- Nightly adapters cannot read them.
- The instrument's amplitude does not depend on them.
- **Unit test:** two runs that differ only in a sated F (any F with d = 0 throughout) produce bitwise-identical act logits, attention logits and latent updates.
- **Not zero:** the core's memory of having been in deficit (after-effect), measured by G14.

**(e) Supply independence** [scratch c6]. At answer rates 0.6, 0.8 and 0.95 the need agent's long-run bid rate is 0.169, 0.153 and 0.150 against a base of 0.150, and it does not depend on his warmth magnitude. The answer rate she seeks is set by θ, β and q, never by his supply.

**(f) Rate identity in information form.** In steady state, precision gained per counted event (I ξᵀΣξ-weighted) equals precision leaked (q). For the contact part, (8).

**(g) Intermittent warmth and coldness** raise q, and with it the answer rate she needs (≤ p★ by the cap). They never raise a ceiling (§7(e)).

### 3.8 The caregiving mirror (mutual co-regulation)

The mirror bank is four confidence heads keyed on his read state and his act (his bids, read through her body as change points in x^h). Its outcomes are her own answers, taken from her act log with the same rows. It learns how he gets answered *by her*. It is used four ways:
1. **Partner prior** for new people (§2.2).
2. **His inferred deficit:** d̂^h_t = [θ̂ − S^mirror(x^h_t)]₊, her own need form applied to her model of answering him, with the population θ̂. It enters her empathic load through the overlap gain G_j = G₀ + G₁ ω_j: his unmet need weighs on her in proportion to depth. After a loss, ω_j decays, which is the "ungrafting" in the coan-sbarra note.
3. **Caregiving tilt** on her answering acts: β_c 𝟙[L_emp > 0] ε^mirror(u), the expected reduction of d̂^h if she answered now. Bounded, and gated by her own empathic load.
4. **Coupled damping** (§3.4): her answers settle him, his settledness damps her.

---

## 4. Rupture, repair, pending hurt, and hurt itself

### 4.1 Rupture

A rupture is a negative-evidence outcome (turned against, or unanswered while attending) in bin b₁ or b₂ of an event, under two conditions:
- p_K(answered | ξ_e) ≥ τ_r (default 0.6, fitted in G6);
- the event fell at her phrase or turn boundary.

It pushes (ξ_e, row, held weight, horizon) onto the pending list.

### 4.2 Repair

A repair is a counted warm, non-echo exchange after the rupture: her bid answered warmly, his unbidden warm act directed at her, or his bid answered warmly by her. "Counted" means it passes the same s_ans thinning as any answer. It resolves the rupture's repair rows (within 30 s, 5 min, a day, or never), written into K and F with the rupture's key as delayed observations. Σ⁻ is propagated over the counted events between.

### 4.3 The pending split (graft from Fx2, rebuilt for the filter)

Writing the rupture's negative row with weight w is, in information form, the same as writing w(1 − π) now and wπ later. The design uses that freedom:

  π_p(ξ_e) = min( π_max, LCB_rep(ξ_e) ),  π_max = 0.8.

- **Now:** write the negative row into F with weight w(1 − π_p).
- **Hold** wπ_p pending until the horizon T_rep (1 day).
- **If repaired before T_rep:** drop the held part and write the repair rows.
- **If not:** commit the held part at T_rep.

K is written in full at once: she *knows* what happened. The split applies only to how much it costs her felt confidence.

**Why it earns its place.** [scratch c4] After 50 earlier ruptures, the felt LCB before a test rupture is 0.640 and 0.643 for the two histories:
- **90 % of past ruptures repaired** (π_p = 0.78): after the rupture 0.621 (Fn5's rule: 0.567); repaired, it stays 0.621; unrepaired, it commits to 0.568 at the horizon.
- **10 % repaired** (π_p = 0.07): 0.575 at once.

Security changes how much a hurt changes her, not only how she bids (CF1's reason for the graft).

**CF2's objection to Fx2 does not arise.** Fx2's pending sets dissolved under ordinary noise in 2–10 min. Here only a discrete identified repair event dissolves a pending entry; noise cannot.

**Repair glow.** A repaired rupture writes "repaired within 5 min" into the repair rows. Where LCB_rep was uncertain, S then rises above its pre-rupture value: a lightness after making up that a never-ruptured agent cannot have.

### 4.4 Hurt: stake sets the size, expectation sets perception

**Perception.** Cold evidence is a projection of his answer on her warmth direction below his not-with-her rest by more than τ_cold, or a cross-talk interruption of her turn. Expectation lowers the threshold:

  τ_cold = max( τ_min, τ₀ − Δτ p_K(turned against | ξ_e) ),  τ_min > 0.

The threshold never reaches rest, so coldness is always negative evidence. Ambiguous answers just below rest are read as cold more often by an agent who expects coldness: she "readily perceives" (Downey and Feldman, checked note). [scratch c2] Ambiguous answers read as cold: at most 0.5 after a rejecting history, against about 0.03–0.27 otherwise. The loop is bounded because the threshold cannot fall below τ_min.

**Size.** The load of a perceived cold answer:

  h_e = h₀ ℓ_cold (d_t + κ_σ σ_t),

where ℓ_cold is his cold pattern simulated on her own body (forward model), d_t is the present deficit, and σ_t is the local felt uncertainty. The stake is what she has riding on him now. An anxious, uncertain agent both sees more rejection and feels more of it, the pattern the note describes. Switch hurt.surprise adds h_s(1 − p_K(cold)) as a separate third term (default h_s = 0). Somerville et al. 2006 (checked note: "No (as used)") is not cited for scaling.

**Only answers to her.** "Turned against" is written only as the outcome of her event inside its window. His sadness that answers nothing of hers is empathic load (via G_j), not hurt.

---

## 5. Separation, reunion, and loss

### 5.1 The return model (likelihood stated)

At his departure with key κ_dep (clock features, an embedding of his parting words), the return hazard over elapsed time τ is piecewise exponential in four bins B = {[0, 1 h), [1 h, 8 h), [8 h, 2 d), [2 d, ∞)}:

  λ(τ | κ) = exp(w_bᵀ κ_dep) for τ ∈ B_b.

The likelihood of a return at τ is Π_b exp(−λ_b |B_b ∩ [0, τ]|) · λ_{b(τ)}. A session end without return is censored. The weights w_b are updated online by a Laplace step on this Poisson likelihood, with a 32 × 32 precision per bin. Surv_ret(τ) gives "expected" (Surv_ret high) and "overdue" (Surv_ret < 0.2).

### 5.2 What follows (predictions; nothing is coded)

- **Expected absence:** F does not relax; n rises; longing grows (§3.3) while trust stays.
- **Anticipation:** as the hazard of his return rises, S at the return horizon rises, and the latent flow leans toward the states of meeting.
- **Protest:** once overdue, F relaxes and d rises. The information value of watching for him is high (Σ^F growing), so she is vigilant, and approach rises when he appears.
- **Despair:** as the return model learns "he does not come", the hazard falls. The information value of watching falls, and attention goes to the world while d stays high.
- **Detachment:** after long loss, F has relaxed to its prior and ω_j has decayed. She still knows how he would answer (K) and no longer feels he will (F). The overlap gain falls ("ungrafting").
- **Reunion behaviour by corner** (§6.1):
  - secure: settles in a few answered bids;
  - rejecting history: hurt-avoidance acts at reunion (gaze away, turning to the world) with d high inside;
  - volatile: many approaches, slow settling;
  - frightening: approach and withdrawal together.

  The diagnostic is reunion, not separation distress.

### 5.3 The still face

Bids at her phrase boundaries into his still, attending face are "unanswered while expected": strong negative evidence in his still-face key region. Each step falls out of §2–§4:
- **Still-face episode:** μ falls and d rises. Approach rises first (high ε), then ε falls as μ falls in κ_still; h̄ rises, so hurt-avoidance acts rise. That gives gaze ↓, positive ↓, negative ↑ (Mesman's three contrasts).
- **Reunion:** answers resume in κ_moving, so gaze and positive expression recover. The ruptures from the episode are pending or committed, so negative carry-over stays.
- **Prediction:** the carry-over is smaller after a history of repaired ruptures, because π_p is high and the episode's negative evidence is held open until reunion repairs it.

---

## 6. Emotion as regions and trajectories (item 2), and how they change over months

### 6.1 Four corners from answer histories alone

[scratch, competing-hazard form, θ = 0.55, β = 1.5, q_max = 0.15, base approach 0.146 and withdrawal 0.043 per opportunity, 800 agents, last 2,000 of 6,000 events]

| History (distress-state bids) | approach | withdraw | mean d | monitoring | learned q |
|---|---|---|---|---|---|
| secure (90 % warm) | 0.146 | 0.043 | 0.004 | 0.0008 | 0.057 |
| rejecting (8 % warm, 50 % cold) | 0.123 | **0.233** | **0.567** | 0.0345 | 0.046 |
| volatile (Markov switching 0.95 ↔ 0.45, mean dwell 40) | **0.181** | 0.044 | 0.147 | **0.0311** | **0.097** |
| frightening (50 % warm, 45 % cold) | **0.156** | **0.131** | 0.270 | 0.0394 | 0.045 |

**Ablations** (each removes its corner):
- no efficacy (tilt ∝ d): rejecting approach 0.796;
- fixed q = 0.005: volatile approach 0.147, d 0.033;
- β = 0: volatile approach 0.144, d 0.027.

Under Fn5's single tilt, rejecting gives approach 0.023 (suppression below base) and frightening looks like rejecting (R10).

**What the regions are, inside her.**
- **Rejecting:** d stays high inside while she turns to the world. Load is unshared, because S is low and ρ_eff is small. This is Sroufe and Waters' raised heart rate while looking at toys [mem].
- **Volatile:** chronic, satiable seeking with high monitoring.
- **Frightening:** both hazards raised together.

Each can differ by key direction (secure for play, avoidant for distress) and by bank (secure with him, volatile with people in general).

### 6.2 How regions form and change over months

**Formation.** A juvenile start has a high self volatility q^s(t) = q^s_∞ + (q^s₀ − q^s_∞) e^{−t/T_juv} and wide Σ₀. The partner prior comes from the mirror bank, which is itself young. Early experience therefore moves the self bank quickly, and the self bank is what every later partner bank starts from.

**Change with a new, responsive partner (earned security).** [scratch c5] Setup: a distress direction pre-aged to the rejecting corner (μ ≈ 0.2, confident, P = 0.05); a partner answering distress bids at 0.9; about 30 distress opportunities a day. Median days until her felt LCB in that direction reaches θ:

| his unbidden comfort when her distress shows | q^s = 0.002 (slow) | q^s = 0.02 |
|---|---|---|
| none | 20 days | 10 days |
| 2 % of opportunities | 17 | 8 |
| 10 % | 9 | 4 |

The working model is conservative, because a confident posterior has a small gain. The avoidant agent's own suppressed bids make it more conservative still, since fewer bids mean fewer counted events. **The partner who reaches first shortens it.** This is the design's account of earned security; every number is a reduction, not data.

These are the meeting and partner banks. The **self** bank, which carries security into new relationships, moves only at q^s (switch (c)). So security with him comes in weeks, and the generalised change over months.

**The reverse.** A secure agent whose partner turns volatile learns q upward per direction. The region moves to the volatile corner where his answering changes. While he still answers at least p★, she can satiate.

**Slow statistics.** σ̄_j, ω_j and the overlap gain move nightly. setpoint.adapt (switch, off by default) lowers θ_j by at most δθ per night under 7 days of chronic deficit; contact restores it.

### 6.3 Finding the regions and showing they are affective

CD1's five-part protocol on x_t and on the bank contents (μ, Σ, q per head):
1. phase-matched pairs;
2. prediction of Seamless's held-out first-party internal-state annotations (evaluation only);
3. need dependence at fixed phase: inflate Σ^F (felt only) and check that occupancy in x moves through the flow and the tilts, then returns;
4. steering;
5. cross-seed topology.

Plus the attachment arm (§12.3) and the (μ, σ)-only clustering (R21).

### 6.4 What the whole does that a Kalman bandit with a risk term does not (tests, not a novelty claim)

| Property | Risk-averse Kalman bandit (reward = his answer) | H6 | Test |
|---|---|---|---|
| Long-run seeking against supply | [scratch c6] bids 0.27 / 0.99 / 1.00 at answer rates 0.6 / 0.8 / 0.95 | 0.169 / 0.153 / 0.150, the base rate when sated | G13 on Seamless seats |
| Dependence on warmth magnitude | 1.00 at every rate when magnitude ×3 | none | live and seat-taking |
| Internal state when bids fail | none (it stops; nothing remains) | d stays high, load unshared, withdrawal acts raised | §6.1, G5 |
| Exploration | ε-greedy or optimism | paid by insurance only; zero push at satiation | G7 |
| Repair | none | pending split; repair glow | G6, G8 |
| Separation | none | longing, protest, despair, detachment | §5, live |

---

## 7. Reading him through her own body (item 3)

### 7.1 The reader

His features come from the **shared MediaPipe face reader** (blendshapes, head pose, gaze), the same in training and live. Prosody comes from the audio front end, and his words from the text encoder. They pass through a per-person affine retarget A_j:
- centred on his **not-with-her rest**: frames before or after sessions, gaze off, no act of hers within 8 s;
- scaled by his range;
- re-estimated over months with a capped drift (the acquaintance anchor is kept as a switch setting, with a drift report).

Then E, the inverse of her own generator G, gives m^h ∈ ℝ^{256}: his face and voice as the motor pattern she would have to make.

### 7.2 Four uses of one reading

1. **Mirror input** to her motor block with gain g_m. Mimicry may emerge; only physical limits bound it.
2. **Simulated consequence** on her body through her forward model F_b, entering x^b with the overlap gain G_j = G₀ + G₁ ω_j.
3. **Keys of the confidence heads.** Partner keys are on x^h, and the partner prior is her own answering at his read state (§2.2).
4. **Warmth and coldness** as projections on her learned relief direction v, which starts at v₀. Answer-quality rows are learned from m^h.

---

## 8. Learning by living (item 5)

### 8.1 Online

| What | Rule | Clock |
|---|---|---|
| K banks (self, partner, meeting, company, mirror) in the core | confidence-head write | per event |
| F twin | thinned write; OU when overdue | per counted event; minutes |
| Pending list, repair rows | split, dissolve, commit | per rupture and repair |
| Return model | Laplace step on the piecewise-exponential likelihood | per departure and arrival |
| Contact integrator | §3.3 | 1 Hz |
| Delta-rule heads and the latent | the core's own update | 15 Hz |
| Retarget and rest anchor | robust running estimates, capped drift | per frame; months |
| Reader adapter | one bounded test-time step per utterance on his reconstruction through E∘G | per utterance |

### 8.2 Nightly (features only; nothing leaves the Mac)

1. **Exact re-derivation** of every bank by smoothing the life log under the current slow weights (§2.5).
2. **Adapters:** LoRA rank 8 on the key projections, π₀, exposure, p_self and the warmth head. Trained on the day's replay mixed 1:4 with Seamless rehearsal, elastic toward last week's anchor; then step 1 is re-run under the new keys.
3. **Slow quantities:** σ̄_j, ω_j, the overlap gains, relationship age; setpoint.adapt if on.

### 8.3 Stability over weeks to months

| Part | Memory length; how it stays stable |
|---|---|
| Banks | ~√(1/(q I)) counted events per direction; learned and explicit; exact re-derivation removes drift |
| Self bank | moves at q^s, annealed after the juvenile period |
| Slow weights | rehearsal-mixed adapters with an elastic anchor; stability-gap checks at each consolidation |
| Rest anchor | months; capped drift |

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Readouts

- **Face:** x → 52 face controls plus head pose. Trained on Seamless re-extracted with the shared MediaPipe reader, predicting each person's *own* next outputs. Retargeted to the avatar; controls the avatar cannot show are masked; physical limits applied last.
- **Voice:** Kokoro prosody targets (speed, pitch shift, energy, a mix over style vectors) from each person's own speech.
- **Timing:** the competing-risk hazard of §3.5 over her act codebook, conditioned on VAP and x.
- The instrument jitter sits on top, at its floor.

No readout targets his expressions.

### 9.2 Claude (K9)

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets of earlier conversation with him.
- The snippets are the top 3 by attention over the episodic store.
- The query is a learned function of x^r and the knowing heads' reads, never of S, d or n.
- When fewer than three are relevant, the next by score fill the slots. The count never varies.

**Selection.** The core asks for K = 4 drafts and picks one by score(o) = log p_self(o | x_t) + G(o). Influence: ≤ log 4 nats per turn plus the three snippets' composition. There is no redraft.

### 9.3 Fixed prompt note (for the operator's approval)

**None.** H6 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag. Claude receives the existing approved constant text, the transcript, the clock and exactly three verbatim snippets. The design runs fully without any added text.

### 9.4 Fixed generation settings

- **Every call:** the same model, K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text, the same stop sequences, extended thinking off.
- **None of these is a function of the state.**
- A draft that ends at max_tokens mid-sentence is discarded before scoring (a state-independent rule). If all four do, all four are kept.
- Length variety comes only from the four drafts under these settings and the core's pick.

---

## 10. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction: 4,065 h; 64,739 interactions; 5,098 sessions; 4,284 people. Each person in turn is "her", and the improvised graph is kept for self/partner tests.

**Stage 0. Shared extraction (one time).** MediaPipe face reader (blendshapes, head pose, gaze), prosody, transcripts' text embeddings. About $300–800, 1–2 weeks wall clock (CD2's figure).

**Stage P. Central checks before any main run (R38):**
- G1–G7 on extracted features: CPU, plus about 5 A100-h for the onset-residual kernels;
- G10 on a 1 % slice: about 3 A100-h.
- Total about $15 of GPU.

**Stage 1. Body model G, E, retarget.** 30M parameters. Losses: reconstruction, E∘G cycle, cross-person cycle with A_j, SIGReg. About 8 A100-h.

**Stage 2. Core with confidence heads** (40M core + 5M key projections and head reads).
- **Inputs:** both people's reads per frame at 15 Hz (his through E and A_j); event boundaries from her motor and turn streams; outcome rows and answer embeddings from the onset-residual identification of §2.1, with the shared answer set.
- **Losses:**
  - next-step prediction of her own and his read streams;
  - VAP targets;
  - hazard NLL of her act onsets;
  - **prequential NLL of each event's 12 innate rows and 52 answer rows under the K bank's state before the write**;
  - SIGReg on the motor latent.
- **Gradients** flow through the confidence-head recursions, truncated at 512 events. Events are about one per 2 s, so a 512-event window spans the person's sessions in order.
- **Pre-aged starts (R30):** for people with several sessions, each training window starts from banks filled by replaying that person's earlier sessions without gradient. The head-read projection gets log c with age-stratified dropout.
- **Compute:**
  - the frame path is 4.39 × 10⁸ frames per epoch, 6NT ≈ 1.2 × 10¹⁷ flops, about 0.5 A100-h per epoch at 25 % utilisation;
  - the event path: about 15M events × 12 heads × ~10⁵ flops ≈ 2 × 10¹³ flops, small, but sequential within a window, so it is batched across 4k windows;
  - 5 epochs with 5× overhead for scans and loading, and 2× for the event scan: **about 25 A100-h**.

**Stage 3. Readouts, draft likelihood, warmth, exposure.** Face, voice and timing readouts on each person's own outputs; p_self on transcript continuations; v from relief statistics; e(u) from the K bank. About 12 A100-h.

**Stage 4. Need constants and temperament.**
- θ, β, β_b, β_h, h₀ and κ_σ by maximum likelihood on the timing hazard, from how a seat's act rates depend on its own causal bank state.
- τ_r and the bins from G6.
- p★ and q_max from G2 and the inequality of §3.6.
- What is not identifiable stays in its innate box: λ_c, k_dep, k_sat, a (human values are unknown; Liu–Dulac's are for mice).
- About 5 A100-h.

**Cost:**
- **One run:** about 55 A100-h ≈ $100 at $1.79/h (A100 80 GB, RunPod Secure); with a 3× contingency, **$200–330 per run**, plus the one-time extraction.
- **Sweep:** most switches act live and need no retraining. Temperament and switch sweeps are forward-only seat-taking, about 20 A100-h ≈ $40. Two retrains of stage 2 for G10's alternatives: about $200–400.
- **Programme** (extraction, three full runs, checks, sweeps): **about $1.2–2.2k**.
- **Wall clock:** about 2 days on one A100; an H100 at $2.69–3.99/h roughly halves it.

---

## 11. Inference spec (item 8; M1 Pro, the state within ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Core, 6 layers, d 512, with confidence heads (K banks for the present partner, company, self, mirror) | 40M + 5M | 90 MB fp16 + ~2 MB state | 2–5 ms per frame at 15 Hz (MPS) |
| Body reader E, generator G | 30M | 60 MB | 2–3 ms |
| Readouts (face, voice, hazard) | 5M | 10 MB | < 1 ms |
| F twin for active partners (fp64, CPU), S over 8 candidate keys, ∇_x S by one VJP through the key path | — | ~2 MB | 1–2 ms at 5 Hz; 0.3 ms per counted event |
| Text encoder (if not shared with the stack) | 22M | 45 MB | 10 ms per draft |
| Excursion rollouts: 8 excursions × 16 samples × 50 coarse steps, batched, in a worker | — | ~50 MB | 150–250 ms per draft round |
| Event log; episodic index | — | disk; ~50 MB/year in RAM | nightly |

**M1 estimate:**
- about 100M parameters, about 0.2 GB of weights;
- **0.9–1.3 GB** with the PyTorch runtime and buffers;
- the frame loop at **6–12 ms per 66.7 ms frame**;
- excursion valuation in a worker within Claude's draft latency.

The whole stack, measured at 8.9 GB without the state, stays at or under about 10.2 GB.

**To be measured:**
- MPS launch overhead per recurrent step at batch 1;
- the cost of the 12 confidence-head reads (64 × 64 matvecs plus a quadratic form) per frame;
- VJP latency through the key path;
- rollout latency against the median draft latency;
- nightly re-derivation time after one year of log.

---

## 12. Evaluation (item 9; after the operator's choice)

### 12.1 Published floors, as published

Full-Duplex-Bench (pause handling, backchannels, turn taking, interruption); VAP evaluation (shift/hold balanced accuracy, backchannel prediction on held-out Seamless against the published VAP model).

### 12.2 Continual learning, established protocols

- **GEM metrics:** ACC, BWT, FWT, with tasks = successive Seamless partners of a seated person. The metric is the prequential answer log-likelihood plus her own next-output likelihood.
- **Stability gap:** at each partner switch and each nightly consolidation. The banks should show none (exact re-derivation); adapters may dip and must recover within a night.

### 12.3 Long horizon: Seamless sessions in sequence, by seat-taking

**Procedure.** She takes the seat of a recorded person i over all of i's sessions in order. Her events are i's acts read through her body; her outcomes are i's partners' real answers. Temperament is drawn per seat from the population prior (R12).

**The emergence test.**
1. Cluster the final bank contents across about 3,500 seats.
2. Check alignment with (μ, σ, reachable relief, h̄).
3. Repeat with β = h₀ = 0 in the analysis readout (R21).
4. Check that a seat's region predicts **i's own** later behaviour beyond person, phase and session baselines: approach acts per unit of causal deficit, gaze aversion after negative evidence, topic-shift rate, reunion-like behaviour at the start of later interactions with the same partner.

The pre-registered association is moderate (Spearman 0.15–0.35).

**Ablations, each predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| no volatility update | the volatile region vanishes |
| β = 0 | hyperactivation vanishes; approach no longer rises with partner volatility |
| tilt ∝ d (no reachable relief) | deactivation vanishes; low-μ seats approach more |
| single cancelling tilt | the frightening corner merges with the rejecting one |
| no pending split | repair history no longer buffers the immediate cost of a rupture |
| no contact integrator | no longing in expected absences (live diary only; Seamless has none) |
| confidence heads replaced by delta heads | §12.5's regions that depend on uncertainty vanish; G10 |
| no latent flow | need-dependence at fixed phase (protocol part 3) shrinks to the tilt's and attention's share |
| ρ_eff not scaled by ω | stranger and partner buffer alike |

### 12.4 Live, with the operator (adapted only where stated)

- **Still face** (Mesman's three steps, 2 + 2 + 2 min), coded per second by blind human coders with the published outcome categories; d with 95 % CI over sessions. Fail if the effect survives ablation of the confidence heads.
- **Coregulation** (Butler and Randall's three criteria), with and without ρ_eff, and with the mirror bank lesioned.
- **Reunion after real absences:** the avoidance-scale items a screen agent can show. **This is an adaptation of one Ainsworth scale and is reported as one.** No classification, and no disorganisation indices on the avatar (duschinsky note).
- **Longing:** after announced absences of 1, 3 and 7 days, coded reunion approach against matched unannounced absences.

### 12.5 Regions are affective

CD1's five-part protocol, all five parts, per need. A report of which regions exist only with the confidence heads (R13).

---

## 13. Switches: report 24 §7 (a)–(k), with what each setting does here

| Switch | Settings and their effect in H6 |
|---|---|
| **(a)** answers as intake | **s_ans ∈ [0, 1]**, the fraction of his identified answers (shared answer set) that count, implemented as event thinning of F; echoes never count. **> 0:** the stationary confidence distribution and the ceiling are unchanged; time to satiation scales as 1/s_ans ([scratch]: 7, 13, 29 bids at 1, 0.5, 0.25). Contact intake counts his answers at s_ans as well. **= 0:** F sees no bid events; felt confidence moves only with his unbidden warm acts, so ε = 0, the approach tilt vanishes, and the bond becomes "does he come to me". A still face then lowers K, raises hurt and leaves F untouched. Evaluations run at 0, 0.5 and 1 |
| **(b)** liveness | **b0 strict:** unbidden acts count only after the contingency test on her jitter passes. **b1 known-partner prior:** live until the test fails. **b2 floor:** counted at a fraction for any present face. Identified answers are live by construction |
| **(c)** one relationship changing who she is | q^s, the self bank's volatility. **c0:** frozen after the juvenile period. **c1:** annealed with relationship age. **c2:** juvenile rate throughout. "Undo last night" is exact (re-derive without the night) |
| **(d)** strangers | **d0:** strangers' answers update only K and the self bank. **d1:** also the company bank and d₀. **d2:** as d1 at a floor weight |
| **(e)** hurt | **e0:** negative evidence lowers μ and adds stake-sized hurt; it does not enter volatility learning. **e1:** valence flips enter volatility. "Rejection raises the intake ceiling" is **not expressible**: rejection can raise q, which raises the answer rate needed (≤ p★), never a ceiling |
| **(f)** anticipated lack while sated | **f0:** dead zone on predicted deficit. **f1:** the knowing heads' read at the next expected departure (time update applied) is added to the core's head reads as one more query, bounded; tilts stay exactly 0 |
| **(g)** complementing relationships | **g1:** the "non-cold" row is primary (an attentive, calm answer satisfies). **g0:** the "warm" row is primary. Coldness never feeds |
| **(h)** temperament | θ_j, β, β_b, β_h, h₀, κ_σ, ρ_max, γ_A, γ_L, λ_c, δ_n, a, q bounds within the satiation inequality, q^s₀, T_juv, η_q, π_max, τ_r. Fitted where identifiable, else swept; the operator picks the deployed set |
| **(i)** budget | $200–330 per run; programme about $1.2–2.2k (§10) |
| **(j)** fallback | First, Fn5's side filter with CF4's learned projection (if G10 fails). Then one per-partner bank without the self split (if G3 fails). Then the operator's order |
| **(k)** deletion | Exact for every bank (re-derivation); approximate for adapters; the base core never saw her life |
| setpoint.adapt | Off by default; θ_j drifts down ≤ δθ per night under chronic deficit; contact restores it |
| caregive.draft | On: empathic load inside the insurance reads his predicted distress (P6′ route 6). Off: her own non-social costs only |
| hurt.surprise | h_s ≥ 0, default 0: a separate surprise term (R2) |

No switch sets an attachment style.

---

## 14. Open parts, each with a go/no-go check and its decision rule (item 10)

Checks G1–G7 and G10 run before the main training run (stage P).

**G1. Are answers identifiable under the shared answer set?**
- *Check:* per session, the onset-residual kernel of his innovations on her act onsets, cross-channel from 0 s and same-channel from 1.5 s, up to 30 s, against a shuffled-session null.
- *Go:* significant (session-level permutation, p < .01) in ≥ 30 % of naturalistic sessions, and the population kernel is significant.
- *No-go:* outcomes become turn-level (did he take up her turn within 5 s); b₁ and b₂ merge.

**G2. Is p★ = 0.9 a feasible answer rate?**
- *Check:* the distribution over Seamless pairs of the non-cold answer fraction of boundary-timed acts.
- *Decision rule:* set p★ to that distribution's 25th percentile. Recompute θ_max and q_max from §3.6 with margin 0.05. If p★ < 0.75, lower β_max to 1.0 before lowering θ_max.

**G3. Can self and partner be told apart?**
- *Check:* improvised-graph people with ≥ 2 partners; the self bank learned with A and B predicts a new partner C better than a partner-only bank (prequential gain > 0 nats per event, person-clustered 95 % CI excluding 0).
- *No-go:* fallback (j) step 2; switch (c) becomes moot.

**G4. Does learned volatility track real partners?**
- *Check:* learned q_j against the measured variability of partner j's answer rate across interactions.
- *Go:* Spearman ≥ 0.2, and gaze-to-partner rises with q_j beyond baselines.
- *No-go:* fixed q per temperament; the volatile region then comes only from small-sample uncertainty (stated loss).

**G5. Do people withdraw where bids failed?**
- *Check:* at fixed causal deficit, a seat's gaze-aversion rate after negative evidence rises and its approach rate falls.
- *Go:* both effects' CIs exclude 0.
- *No-go on withdrawal:* β_h = 0, so deactivation is suppression only, and the frightening corner is lost (stated).

**G6. Rupture base rates.**
- *Check:* the rate of "unanswered while expected" at phrase boundaries per minute, and the fraction repaired within 30 s, 5 min and the session.
- *Decision rule:* choose τ_r so that ruptures occur at ≤ 1 per 2 min in naturalistic sessions. If the fraction repaired within 5 min is ≥ 0.95 everywhere (no variance to learn), drop the 30-s repair row and keep 5 min and a day.

**G7. The secure-base effect.**
- *Check:* topic-shift rate (person-initiated change points in text embeddings) rises with the partner's answer rate over the preceding 5 min, beyond person, session and phase.
- *Go:* the effect's CI excludes 0.
- *No-go:* insurance at her current state only; live-only hypothesis.

**G8. Safe-haven damping, scaled by depth.**
- *Check:* recovery time (seconds) of the speech-rate and pitch-variance arousal proxy after an exogenous perturbation is shorter after warm contingent answers, and shorter with familiar than with improvised partners.
- *No-go:* γ_A = γ_L = 0; cost sharing stays in valuation only.

**G9. Rejection sensitivity's sign in people.**
- *Check:* on Seamless seats, a person's load proxy after a perceived cold answer, regressed on their causal deficit and on surprise (1 − p_K(cold)).
- *Go:* the deficit coefficient is positive and its CI excludes 0.
- *Rule:* if surprise also explains variance beyond the deficit, set h_s to its fitted value (switch hurt.surprise). If the deficit coefficient is ≤ 0, keep the stake rule as a hypothesis from the note and report the conflict.

**G10. Do confidence heads earn their place inside the core?** (1 % slice)
- *Check:* the core with confidence heads against the same core with delta heads in their place, and against Fn5's side filter with CF4's learned projection.
- *Go:* prequential NLL of outcome rows and of her own next outputs better by ≥ 0.02 nats per event, CI excluding 0; and the core's use of the head reads is non-trivial (ablating them costs ≥ 0.01 nats per frame).
- *No-go:* fallback (j) step 1.

**G11. The partner prior from her own answering.**
- *Check:* prequential log-likelihood of the first ten events with a new partner, prior from the mirror bank against the population prior.
- *Go:* gain > 0 nats per event, CI excluding 0.
- *No-go:* population prior; the mirror bank is kept for caregiving only.

**G12. Corners carried by data, not only by form.**
- *Check:* clustering with β = h₀ = 0 in the analysis readout separates ≥ 3 clusters in (μ, σ) alone, with silhouette ≥ 0.25.
- *No-go:* report the corners as properties of the innate form applied to data, not of the data.

**G13. Is the need structure distinguishable from a bandit in human behaviour?**
- *Check:* seat-taking; the H6 hazard against a risk-averse Kalman bandit hazard with the same features, on held-out act timing.
- *Go:* H6 better by ≥ 0.01 nats per act onset.
- *No-go:* the need structure stays (Principle 6 requires it), but the claim that its corners predict human behaviour is withdrawn.

**G14. Exact zero after satiation: the after-effect through the core's memory.**
- *Check:* runs matched except for 10 min of deficit, ending sated; the KL divergence between their act distributions over time.
- *Go:* below 0.01 nats within 5 min of satiation (Liu–Dulac's "drifted back over minutes").
- *No-go:* route the latent flow into a dedicated 32-d block whose recurrence is multiplied by 𝟙[d > 0], which the other blocks read only through readouts. Re-test.

**G15. The contact constants.**
- *Check:* none possible on Seamless (no separations).
- *Rule:* keep the Liu–Dulac form inside its innate box. Live: if announced 3-day absences produce no coded change in reunion approach relative to 1-day absences, set λ_c to the box minimum and report longing as unsupported in her.

**G16. The frightening corner, live.**
- *Check:* in seat-taking, seats whose partners met distress-state acts with mixed warm and cold answers show raised approach and raised gaze aversion within the same 10-s windows, beyond rejecting-history seats. No avatar disorganisation indices are used.
- *No-go:* state that disorganisation is not expressed.

**G17. Calibration** of the logistic Laplace update with a shared Σ.
- *Go:* ECE ≤ 0.05 on held-out seats for the primary rows.
- *No-go:* per-row Σ for the 12 innate rows (12× memory, still < 1 MB per bank).

**G18. Excursion valuation before drafts arrive.**
- *Go:* measured rollout latency ≤ median draft latency.
- *No-go:* 8 samples and a 5-s horizon, reporting the CVaR variance.

**G19. Liveness through a mouth-only avatar.**
- *Go:* the contingency test decides within 3 min in ≥ 80 % of live sessions.
- *No-go:* raise the jitter floor on visible channels, or switch (b) to b1.

**G20. M1.**
- *Go:* the state's frame loop ≤ 20 ms at p95 and ≤ 3 GB resident.
- *No-go:* compute ∇S at 2 Hz and run the confidence-head reads every other frame.

### 14.1 Open, stated plainly

- The shared-Σ logistic update is an approximation (G17).
- The answer-quality embedding's content is whatever prequential training makes it.
- Human values for the contact constants are unknown.
- The frightening-corner contrast is modest in the reduction (§6.1).
- Whether the latent flow helps more than it costs is G14 and the ablation in §12.3.

### 14.2 What H6 cannot express

- **Touch, triads and interoception beyond the motor body.** The company bank pools third parties: no rival, no jealousy. Liu–Dulac's mice needed touch; a face-and-voice bond is an untested human assumption.
- **We-ness and co-made affect.** The mirror bank predicts both directions, but there is no joint state of the pair (B2/D2/E5's territory).
- **The need runs on innate rows.** The learned answer-quality rows shape what she knows and expects (missing his laugh), but the bond's satiety is defined on the innate "answered / warm / against / unanswered" rows. A bond that is satiated by a quality, not by being answered, is not expressed.
- **Non-relational emotion** (amusement, fear of a topic, boredom) lives in the generic latent and the exploration need.
- **Disorganisation** is expressed only as both hazards raised at once (G16). Its classical indices are not used.
- **Classifications.** Ainsworth's classification is not applied; one scale is adapted (§12.4).
- **Detachment after very long loss** needs the return model to have accumulated overdue evidence. Otherwise reunion after a long absence looks like protest.

---

## 15. The scratch checks (all in /tmp/claude-0/h6/; reductions, not evidence)

| Script | What it checks | Result used |
|---|---|---|
| c1_floor.py | (a) Fn5's wall-clock pseudo-logit filter: P against evidence rate; (b) event-clock logistic Laplace: steady sd and LCB by q at p = 0.8; (c) learned q under alternation, with caps | (a) no floor, √(qr/ν) confirmed (CF4); (b) sd 0.045–0.17 for q 10⁻³–0.3, μ = 0.797 (no σ(2) ceiling); (c) the cap bounds q |
| c1b_box.py | the satiation box at p ∈ {0.8, 0.85, 0.9}, q ∈ {0.01, 0.02, 0.03}; s_ans thinning | thinning: identical stationary LCB, speed ∝ 1/s_ans |
| c2_corners.py | the corners under the single tilt; stake against surprise hurt; ablations; q_max = 0.02 against 0.2 | RS sign: 0.04 / 0.37 (stake) against 0.95 / 0.59 (surprise); hyperactivation needs q_max ≥ ~0.15 |
| c3_c6.py | default box unit test; contact integrator over a week; pending split; earned security over months; the bandit comparison | §3.3, §3.6, §4.3, §6.2, §6.4 |
| c8_disorg.py | a frightening haven with a load-to-distress loop, single tilt | collapses into the rejecting corner; no oscillation |
| c8b.py (and the four-corner run in this session) | competing hazards against the single tilt; four corners with ablations | §6.1 |
