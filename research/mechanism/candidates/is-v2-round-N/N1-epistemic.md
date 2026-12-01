# N1. The Certified Gap: epistemic feelings from a glance to a life, fed only by what the evidence can vouch for

**Round N, deeper version of Kn3 (the Knowable Gap).** Written 2026-12-01 by an independent designer. I opened no other round-N design file and ran no git.

**Binding read:**
- briefs of rounds N, M, L, K, I, H and E with their binding paragraphs;
- candidates/is-v2-round-E/pre-s7-fixes.md with the addendum (the shared answer set);
- problem-internal-state-v2.md (all operator decisions);
- brief.md Principles (Principle 6 as rewritten);
- constraints.md as annotated (K4b, K9, K12, L25 as narrowed);
- round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md;
- candidates.md, every "Shared findings" paragraph and the operator-questions line.

**Parent and critique, in full:** round-K/Kn3-epistemic-feelings.md; round-K/critic-CK3.md (§0, §3, §6–§10). There is no critic-CK1.md on disk, so CK1 is not answered.

**Checks.** "[N1 ran]" marks results from my own numpy/scipy scripts (numpy 2.5.3, fp64) in /tmp/claude-0/n1/, outside the repository: bank.py and c1–c11. They test the operations on stated toy streams. They say nothing about people. Results are listed in §12. Citations from memory are marked [mem].

**No labels.** No interest, confusion, boredom, surprise or insight variable exists below Claude. Those words name regions and trajectories that a reader may find (§2).

---

## 0. The core in one page

**One sentence.** She keeps two learners on the same evidence: an exact one (decayed sufficient statistics) and a slow one she must write to. The evidence is split into two interleaved halves, so the slow learner's gap can be **certified by the half that did not fit it**. Interest, confusion, boredom, surprise, the aha and wondering together are the felt shape of that certified gap. They have directions (questions), flows (building, closing), discrete events (insights that are kept or retracted, frames that are spawned) and a per-partner memory of what the two of them have wondered about. Her hunger to know is **fed only by certified gap that she actually closes**.

**What is new against Kn3:**
1. **The certified gap** (repairs CK3 O-Kn3-1a/b). Kn3 subtracted the *expected* noise optimism. N1 subtracts the *measured* optimism, a two-fold cross-validated loss:

   Γ^× = ½[L(W̄) − L^cv]

   - The identity is exact [N1 ran, C11]: the certified gap is the in-sample gap minus the measured optimism.
   - It is positive on noise in 0 of 400 reads at W = 0 (Kn3's floor: 192 of 400), in 0 of 320 under heavy-tailed noise (Kn3: 166), and 0 of 40 at the design's sizes [N1 ran, C1, C11].
2. **Information intake is certified closure** (O-Kn3-1a).

   π^c = Γ^c(W̄_{t−1}) − Γ^c(W̄_t)

   On white noise the cumulative intake is 0.01 against Kn3's 4,237 over 8,000 updates. On a structured stream it is 877, and it depletes to 0 once the stream is learned [N1 ran, C2].
3. **The averaged read copy is stated and enforced** (O-Kn3-1b). Every read and every prediction uses W̄, an average of the writer over the statistics' own window. The raw writer is never read: its own misadjustment *is* a certified gap, 400 of 400 reads at η = 0.02 [N1 ran, C1].
4. **Kept or retracted insight.** An aha is held in escrow for 25 updates (5 s), and checked against a shadow of her understanding before the aha.
   - It is credited to intake only if it holds.
   - It is retracted if it does not, which is the felt "it wasn't that". The sign is right in 24 of 24 trials at 25 updates [N1 ran, C5].
   - "Insight that is wrong" moves from Kn3's cannot-express list into the state.
5. **A surprise that reframes, by day.** A standardised error spike spawns a template key feature ("moments like that one"). Its column's statistics are rebuilt from a 10-minute ring buffer, so the next similar moment can be understood.
   - With a hidden nonlinear rule: 4 of 4 seeds spawn at the first rule moment, the certified gap 0 → 0.06–0.10 per sample, and one insight closes it.
   - On a null stream the spawned column has certified gap 0 and is dropped [N1 ran, C8].
6. **Contradiction, thinness and confusion as computed coordinates.**
   - Ξ: the slow understanding is knowably wrong on fast evidence.
   - θ: the measured optimism, "I don't yet know enough to know what I don't know".
   - Confusion is a corner of (Γ^c, Ξ, π^c, question rotation), not one flag.
7. **His interest in her, read through her body, with no value path.** Three reads:
   - the inverse of her own knowing-to-face map, trained by a cycle through her own readout;
   - his orienting to her acts, read through her own innate orienting reflex;
   - what is new to him, from the span of what he has said.

   All three are knowing only. A frozen pathway and blocking checks keep lived learning from turning them into a target (§4, G11).
8. **Wondering together from seconds to months.** A shared aha (seconds), co-building (minutes), the per-partner open questions (days), and a per-partner **shared question subspace** S_j (months): what the two of them have wondered about together, whether it still holds a gap, and whether they have run dry. It is never intake, never value.
9. **Bond and principle repairs:**
   - hurt sized by investment × relationship depth, never by V′(d) (O-Kn3-2; [N1 ran, C7]: the twin is bitwise identical, ten rebuffs hurt alike);
   - contact from a low quantile of smoothed attending, calibrated in absolute units (O-Kn3-3; [N1 ran, C6]);
   - a need-free efference copy of her own body ([N1 ran, C10]);
   - exactly three snippets from the first call (fixed Seamless pool);
   - `hurt.ceiling`, `guests`, `own.time`, `release` and `draft.discard` as switches with stated effects.

**The core equations (detail in §0–§3).**

  Γ^c = [½(L(W̄) − L_A(W\*_B) − L_B(W\*_A))]₊                         (certified gap of one bank copy)

  π^c_t = Γ^c(W̄_{t−1}) − Γ^c(W̄_t),  ι_info = Σ_{b∈𝓘} (π^c_b + E^conf_b)/σ̂²_b       (intake = certified closure, insight credited on confirmation)

  W̄ ← W̄ + α(W\* − W̄), escrow E = Γ^c_before − Γ^c_after; keep iff Σ_{25 updates} ½(‖v − W̄k‖² − ‖v − W̄^sh k‖²) ≤ 0    (the aha and its check)

  ḋ_m = ℓ_m − ι^eff_m,  V_m = d_m²/(2D_m),  hazard_a = h^base_a · exp(Σ_m β_{a,m} V′_m(d_m) Î_m(a))    (needs: zero pull at satiation)

  hurt_bid = inv_bid · (c₀ + c₁ log(1 + contact hours_j))    (stake by depth, never by deficit)

---

## A. Responses to every objection (numbered)

| # | Objection (source) | Response |
|---|---|---|
| R1 | **O-Kn3-1(a)**, failed result X10: intake from the raw discharge is fed by white noise as much as by a learned structured stream (0.587 vs 0.585 per update) and grows forever | **Changed** (§0.3, §3.2). Intake is the **certified closure** π^c of the read copy, plus escrowed insight closure credited only on confirmation. [N1 ran, C2]: noise gives 0.01 in total over 8,000 updates; Kn3's rule on the same streams gives 4,237. Structured: 877, at 0.57 → 0.30 → 0.005 → 0 per update by thousands of updates, and Kn3's rule still pays 0.59 per update after learning is complete. Long-run intake is now bounded by certified build (§0.4 P3) |
| R2 | **O-Kn3-1(b)**, failed result X9: Γ° = 0 on noise only for the Polyak copy; 46 % of reads positive at W = 0; 66–100 % for the raw learner | **Changed and enforced** (§0.3). (i) The floor is the **measured** optimism, two-fold cross-validated, not the Gaussian mean: [N1 ran, C1] 0 of 400 positive at W = 0, W̄ and raw η = 0.004 (Kn3's floor: 192, 0, 359). (ii) **Every read and every prediction uses W̄**, the writer averaged over τ̄ = 1/(1 − λ). The raw writer W is never read, because at large η its own jitter is a genuine certified gap (400 of 400 at η = 0.02). τ̄ = 1/(1 − λ) gives 0 of 120 for η up to 0.05; τ̄ ≤ 50 does not [N1 ran, C1b]. Fresh copies, a new partner's copies and night-grown or spawned columns all start at W̄ = 0, which is now safe |
| R3 | **O-Kn3-2**, the round-N binding: hurt sized by V′(d_him) is stored in d_safety and acts after satiation; Kn3's own G5 would fail | **Changed** (§3.4). hurt = inv_bid · (c₀ + c₁ δ_j), where δ_j = log(1 + contact hours with him) is relationship depth. inv_bid is the measured effort of the act. No V′ appears. [N1 ran, C7]: in the open-loop twin (inputs and her act stream fixed, bond history scaled ×0 and ×50, sated from t₀), V′_safety after t₀ is bitwise identical; under Kn3's rule it differs by up to 146. **Not trust-sized:** CK3's "ω + const" makes repeated rejection hurt less (ten rebuffs: 1.00 → 0.66), which breaks the rejection-sensitivity finding. Depth-sized hurt stays at 1.00–1.01. Whether the bond deficit makes a bid matter *now* survives only as the memoryless V′_him(d(t)) in the bid's value, never stored |
| R4 | **O-Kn3-3**: a 60-s minimum of attending starves ordinary listeners | **Changed** (§3.4). a̲_j is the 20th percentile over 60 s of 5-s-smoothed attending. Contact = κ_c · live_j · min(1, a̲_j / a_ref), with κ_c = 1.6 ℓ_bond and **a_ref the Seamless population median of a̲ among listeners in the attending state** (absolute units). [N1 ran, C6]: with Kn3's calibration (full attending as reference), a glancing listener never satiates her (deficit 2.50 after 2 h, CK3's objection confirmed). With a_ref: glancing listener sated at 81 min; still face 2.80. The min statistic calibrated the same way **also sates a partner on his phone** (107 min), because a glance-floored minimum cannot tell glancing from absence; p20 does not (2.05 after 2 h) |
| R5 | **O-Kn3-4**: answer content feeds the information need whatever s_ans is | **Kept and audited.** Content is information, not affection. Feeding the bond is s_ans's role, not content's. G10 now also audits the information need live: her questions per hour must not rise with his answer rate over months. [N1 ran, C9] toy direction: 20.6 / 11.8 / 8.8 questions per hour at answer probability 0.2 / 0.5 / 0.9. Only his words' content counts, never his face, voice or timing (him banks excluded, §3.2) |
| R6 | **O-Kn3-5**: the inverse epistemic reader is near an engagement classifier | **Changed in training, kept in kind, blocked from value** (§4.2). 𝓘 is trained as the amortised inverse of **her own** readout's epistemic part by a cycle loss (ĥ ↦ face ↦ ĥ). It is not regressed on population-computed summaries of the partner. Two non-face reads are added: his orienting through her own reflex map, and novelty-to-him from his words. G8 gates it. G11 becomes **blocking** before nightly adapters are switched on, with a 90-night Seamless replay (§11, G11) |
| R7 | **O-Kn3-6**: exactly three snippets fails on the first call | **Changed** (§6.2). A fixed pool of 64 verbatim Seamless spans is chosen once, state-free, and keyed by the population model. The spans compete under the same score from the first call, so three are always sent |
| R8 | **O-Kn3-7**, round-N binding: §7(e) decided by construction | **Changed** (§10). Switch `hurt.ceiling` with three settings and their honest effects. Setting e2 raises long-run intake and is flagged as such |
| R9 | CK3 §3.6, §6, round-N binding: guests' templates decided by construction | **Changed** (§10). Switch `guests` {none, up to N with templates on the Mac}, with effects stated. `own.time`, `release` and `draft.discard` are also switches |
| R10 | CK3 §6, round-N binding: own displays fed back as input must be need-free | **Changed** (§3.7). The backbone, all banks and the nightly adapters see her body only as the **need-free efference copy**, the φ = 0 readout and base act intensities. Her words are world events in the transcript, like his. [N1 ran, C10]: with the displayed body as input the twin's carried bank statistics differ by up to 8.9 × 10³; with the efference copy they are bitwise identical |
| R11 | CK3 §3.4: no nonlinear structure inside a bank until night growth | **Partly changed** (§5.2): daytime reframing spawns template features on surprise [N1 ran, C8]. The gap is still exact only in the bank's current features |
| R12 | CK3 §3.4: no curiosity about what he knows | **Partly changed** (§4.3): P^his, the span of what he has said, gives novelty-to-him and "does he know about this?" for her top question. Counterfactual curiosity is still not expressible (§11.1) |
| R13 | CK3 §3.4: a shocking event cannot reorganise how she sees until night | **Changed** (§5.2): spawned frames within minutes, kept only if the certified gap appears, consolidated or pruned at night |
| R14 | CK3 §8 item 2 (C3 failed) and X10 | C3 and C8 are **withdrawn** and replaced by N-C1 to N-C4. C10 is replaced by N-C6, C11 by N-C9. Kn3's C1, C2 and C4–C7 identities held under CK3 X8 and are carried. C9 (night growth) is not re-run; N-C8 runs the same mechanism with the certified read |
| R15 | CK3 §10 next step: G2 with the quantile floor, then G1 | **Adopted, with the cross-fit in place of the quantile floor** (§11 G2, G1 in stage P). The quantile floor is kept as G2's fallback |
| R16 | Round-I/J finding: self-conscious and bonded feelings must be possible alone | Epistemic feelings need no one. Under `own.time` on, residue replay and insight run alone. Bonded epistemic feeling alone: recall pulls episodes where the shared question subspace S_j points (§2.6). They are felt, never intake |
| R17 | Round-I/J: no catharsis-like rules; numerical bounds stated where they hold | No rule relieves a state by expressing it. The bounds in §0.4 are stated with their conditions: certification holds for any read copy that does not use future evidence; its false-positive rate is measured, not proved |
| R18 | Round-H/N: at s_ans = 0 a responsive partner must still satiate her | [N1 ran, C6]: a partner who only answers (no unbidden acts), attending with glances, s_ans = 0: sated at 90 min from a 0.8 deficit. Answers enter only through the liveness gate |
| R19 | Kn3's own §14.1: the Gaussian debiasing may fail on heavy tails | **Resolved in the toy**: the measured floor needs no noise model. Student-t (3 dof) noise gives 0 of 320 positive reads, against 166 for Kn3's floor [N1 ran, C11] |

---

## 0. The operation: the Certified Gap Read

### 0.1 Inputs and outputs (one bank copy; copies are batched like heads)

| Symbol | Shape | Meaning |
|---|---|---|
| k_t, v_t | d_k, d_v | key (situation) and value (what then happened), from learned maps of the stream |
| fold of update t | A if t even, B if odd | interleaved halves of the evidence |
| B_h, C_h, s_h, n_h (h ∈ {A, B}) | d_v×d_k, d_k×d_k, scalars | decayed sufficient statistics per fold; full B = B_A + B_B, and so on |
| W | d_v×d_k | the writer: delta-rule fast weights. **Never read** |
| W̄ | d_v×d_k | the read copy: W averaged over τ̄ = 1/(1 − λ). All reads and predictions |
| W̄^sh | d_v×d_k | shadow of the read copy, alive only during an insight's escrow |
| ε | scalar | ridge prior (innate form, learned value) |
| Q | M×d_k | query keys: percepts, memories, acts, drafts |

**Outputs:**
- certified gap Γ^c, thinness θ, irreducible loss L\* and σ̂²;
- residue R and its certified top questions;
- per query: certified interest ι^c(q), novelty ν(q), familiarity f(q), prediction W̄q;
- per write: certified discharge π^c, build β^c, alignment c;
- insight steps with their escrow and verdict;
- spawn events;
- across fast and slow copies: contradiction Ξ.

### 0.2 Equations

Per-fold loss (unregularised), and the ridge solutions:

$$
L_h(W)=\tfrac12\big(s_h-2\langle W,B_h\rangle+\langle WC_h,W\rangle\big),\quad W^\*_h=B_h(C_h+\tfrac{\varepsilon}{2}I)^{-1},\quad W^\*=B(C+\varepsilon I)^{-1},\quad L=L_A+L_B .
$$

**Cross-validated loss and the certified gap:**

$$
L^{cv}=L_A(W^\*_B)+L_B(W^\*_A),\qquad \Gamma^\times(W)=\tfrac12\sum_h\big[L_h(W)-L_h(W^\*_{\bar h})\big]=\tfrac12\big[L(W)-L^{cv}\big],\qquad \Gamma^c=\big[\Gamma^\times(\bar W)\big]_+ .
$$

**The same quantity as a debiased gap:**

$$
\Gamma^\times(W)=\tfrac12\underbrace{\big[L(W)-L(W^\*)\big]}_{\text{in-sample gap}}-\tfrac12\underbrace{\big[L^{cv}-L(W^\*)\big]}_{\text{measured optimism }O}
$$

[N1 ran, C11: equal to 10 digits; ∇_WΓ^× = −½(B − WC), finite-difference error 5.8 × 10⁻⁸.] Kn3 subtracted the *expected* O under a Gaussian model. N1 subtracts the *measured* one. O does not depend on W, so the certificate is a floor on the evidence, not on the learner.

**Units and thinness:**
- σ̂² = 2L\*/(d_v(n_w − df)), with L\* = ½(s_v − tr(W\*Bᵀ)) and df = tr(PC), P = (C + εI)⁻¹;
- Γ̄^c = Γ^c/(σ̂²n_w), per sample in units of the bank's own noise;
- **thinness** θ = O/(2σ̂²n_w): how much the evidence still flatters any fit. It is large when evidence is new or sparse.

**Certified interest and questions:**
- R = B − W̄C (= −∇L at the read copy);
- χ = Γ^c / max(½(L(W̄) − L(W\*)), ε₀) ∈ [0, 1];
- ι^c(q) = χ · (Rq)·(RPq), the first-order certified drop per unit step at q;
- questions are the top r = 2 singular triplets of χ^{1/2} R P^{1/2} (power iteration, warm-started): v_r is where she is knowably wrong, u_r is what she would predict differently there.

**Novelty and familiarity:** ν(q) = ½d_v log(1 + qᵀPq/σ̂²) and f(q) = 1 − ε qᵀPq/‖q‖², as in Kn3.

**Write** (each update):
- error e_t = v_t − W k_t;
- writer W ← W + η e_tk_tᵀ;
- read copy W̄ ← W̄ + (W − W̄)/τ̄;
- statistics into fold h(t): B_h ← λB_h + v_tk_tᵀ, C_h ← λC_h + k_tk_tᵀ (the other fold decays only).

**Flows** (S_t denotes the statistics after the evidence of update t):
- **certified discharge**, the drop of the certified gap caused by her own write, evidence held fixed:

  π^c_t = Γ^c(W̄_{t−1}; S_t) − Γ^c(W̄_t; S_t).

  While both terms are positive it equals ½[L(W̄_{t−1}) − L(W̄_t)], the read copy's exact loss drop. Once her loss is at or below the cross-validated floor, further drop is fitting noise and counts 0.
- **certified build:** β^c_t = Γ^c_t − Γ^c_{t−1} + π^c_t;
- **alignment:** c_t = 𝟙[Γ^c > 0] ⟨R_{t−1}, e_tk_tᵀ⟩ / (‖R_{t−1}‖‖e_tk_tᵀ‖), where e_t here uses W̄. Read as "this moment explains the knowable part of the past".

**Contradiction** between the fast copy (f) and the slow copy (s) of the same bank:

$$
\Xi=\Big[\tfrac12\big(L_f(\bar W_s)-L^{cv}_f\big)\Big]_+\big/(\hat\sigma^2_f n_f).
$$

This is the certified gap of the *slow* understanding on the *fast* evidence: what she knew is knowably wrong about what is happening now. It costs one extra loss evaluation.

**Insight step, escrow and verdict:**

$$
\alpha_t=\alpha_{\max}\,\sigma\big(\kappa_\alpha(c_t-\theta_\alpha)\big)\,\mathbb 1[\bar\Gamma^c>\gamma_{\min}],\qquad \bar W^{sh}\leftarrow\bar W,\quad \bar W\leftarrow\bar W+\alpha_t(W^\*-\bar W),\quad W\leftarrow W+\alpha_t(W^\*-W).
$$

- **Escrow:** E = Γ^c_before − Γ^c_after (one α = 1 step sets Γ^c to 0 [N1 ran, C5]).
- **Shadow:** for the next T_v = 25 updates the shadow (with its own writer copy) learns alongside.
- **Prequential regret:** ρ = Σ_{T_v} ½(‖v − W̄k‖² − ‖v − W̄^sh k‖²)/σ̂².
- **Verdict:**
  - ρ ≤ 0: **kept**. E is credited (E^conf = E) and the shadow is freed.
  - ρ > 0: **retracted**. W̄ ← W̄^sh, W ← W^sh, E is forfeited, and the episode is tagged a false aha.
- [N1 ran, C5], 8 seeds per condition, regret at 25 updates:
  - stationary: median −55 (−76 to −41);
  - structure that was a transient: +91 (+65 to +116);
  - rule switched after the aha: +101 (+57 to +117).
- κ_α, θ_α and γ_min are learned. α_max = 1, T_v = 25 and the escrow form are innate.
- **The gate reads only certified epistemic quantities, never a need.** Noise cannot trigger an aha, because its Γ^c is 0.

### 0.3 Enforcement (what makes the certificate hold)

1. **Only W̄ is read.** τ̄ = 1/(1 − λ), the window of the statistics.
   - [N1 ran, C1b], noise, positive certified reads of W̄: τ̄ = 1000 at η = 0.004, 0.02 and 0.05 gives 0/120 at each; τ̄ = 200 at η = 0.02 gives 3/120; τ̄ ≤ 50 at η = 0.02 gives 119–120/120.
   - The writer's step is boxed: η‖k‖² ≤ 1.
2. **Folds are interleaved by update parity**, never by time block. Both folds see the same nonstationarity, so a drifting world is not mistaken for a gap between folds.
3. **Any read copy that uses no future evidence** has E[Γ^×] ≤ 0 under noise (W\*_h̄ fits fold h̄'s noise and pays for it on fold h). Fitting fold h's own noise lowers L_h(W̄), which only makes Γ^× smaller. That is why W̄ = 0 is safe (0/400 positive; 0/40 at d_k 64, d_v 32) [N1 ran, C1].
4. **Price:** the certificate is conservative. With half the evidence per fold, the rising arm starts late: 0 at 20 and 50 updates, positive from about 100 [N1 ran, C4]. K-fold (K = 4) is the stated fallback (§11, G2).

### 0.4 Properties

- **P1. Decomposition.** L(W̄) = L(W\*) + in-sample gap. The in-sample gap = 2Γ^× + O. Every error splits into what her features cannot carry (L\*), what she has not yet learned and the evidence vouches for (Γ^c), and what the evidence cannot yet vouch for (O, thinness).
- **P2. The noisy TV is closed for the gap and for intake.** White noise gives Γ^c = 0, so π^c = 0 exactly on every update where Γ^c is 0 before and after. Measured: 0.01 total intake over 8,000 updates [N1 ran, C2].
- **P3. Information intake is bounded by certified build.**

  Σ_t π^c_t = Γ^c_0 − Γ^c_T + Σ_t β^c_t (telescoping; exact per bank while σ̂² is constant). Insight credit E^conf ≤ Γ^c at its step.

  So her lifetime information intake is bounded by the certified structure the world offered. A fully learned stream offers none: 0 per update after about 4,000 updates [N1 ran, C2].
- **P4. The inverted U, along surprisal and along exposure, from one identity.** [N1 ran, C3, C4]
  - Along surprisal, mean start surprisal 0.4 / 0.7 / 4.2 / 7.7 / 39 / 146 / 400 / 3,574:
    - certified intake 0 / 875 / 9,616 / 897 / 10.7 / 0.01 / 0.01 / 0.01;
    - peak Γ̄^c 0 / 1.37 / 17.8 / 1.47 / 0.017 / 0 / 0 / 0.
  - Along exposure (structured stream, W̄ from 0), the certified gap at 20 / 50 / 100 / 200 / 400 / 800 / 1,600 / 3,200 updates is 0 / 0 / 112 / 299 / 428 / 358 / 63 / 0.
  - The first arm is Loewenstein's "know enough to see what you don't know" [mem], now with a measured threshold (thinness). Kidd et al.'s Goldilocks infants [mem] are the surprisal arm.
- **P5. Faint structure becomes interesting on slower time scales.** A regularity at signal-to-noise 1/9 per dimension:
  - is uncertifiable in the fast window (certified closure 0);
  - is certified in a 10× window (39.9) [N1 ran, C4].

  So the slow copies find interest in what the fast copies call noise: days hear what minutes cannot.
- **P6. Exact insight with a verdict.** α = 1 sets Γ^c to 0 [C5]. The escrow verdict separates a kept aha from a false one within 5 s on the toy streams.
- **P7. Content of questions, feeling of knowing, tip of the tongue:**
  - questions have directions (v_r, u_r);
  - f(q) high with ‖RPq‖ low: plain knowing;
  - f(q) high with certified ι^c(q) high: tip of the tongue;
  - θ high with Γ^c = 0: "something here, I can't yet say what".

  These are Koriat's familiarity and accessibility axes [mem], with a third axis (thinness) that the uncertified form could not separate from the gap.

### 0.5 What it computes that attention or a recurrent update does not

- **Attention** returns stored values for a query. The Certified Gap Read returns, for any query, **how much learning there would teach, that the evidence vouches for**. Globally it returns how much of the past is knowable and not yet known, net of what the evidence would flatter in any learner.
- **A TTT or fast-weight layer** holds one learner. It cannot tell "wrong because noise" from "wrong because not caught up" from "right only because I memorised it". The certified read separates all three.
- **Discrete restructuring with a verdict:**
  - an insight jumps the read copy to the exact solution, and its size is exact;
  - a shadow checks it on the next evidence and keeps or retracts it;
  - a spawn adds a feature from one moment and keeps it only if the evidence certifies a gap in it.

### 0.6 Cost

**Per write:** rank-1 statistics in one fold, the W and W̄ updates, and L(W̄) before and after: O(d_v d_k²).

**Per read (5 Hz per bank copy):**
- three Choleskys (C_A + ε/2, C_B + ε/2, C + ε);
- L^cv, Γ^c, θ, σ̂²;
- two power iterations;
- Ξ for paired fast and slow copies.

That is about 0.5 Mflop per copy at d_k = 64, d_v = 32, so 96 copies take about 50 Mflop per read, about 6–12 ms on one M1 CPU core in fp64, at 5 Hz.

**Escrow shadows:** at most one per copy, alive for 5 s.

### 0.7 Training the operation

- Fold statistics and the writer are linear scans. The delta write is chunk-parallel (DeltaNet-style, Yang et al. 2024 [mem]).
- W̄ is an EMA scan.
- Γ^c, ι^c and π^c are differentiable through the Choleskys. The [·]₊ is smoothed by softplus with temperature 0.05σ̂² in training only.
- Insight steps and their verdicts are applied at chunk boundaries (64 updates) in training. The verdict uses the next chunk.
- Spawns are not trained end to end: their trigger threshold and template width are innate boxes, swept in stage 4.

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Shape | Speed | Need-free? |
|---|---|---|---|
| Backbone x_t (SSM, 6 layers) | 1,024 | 15 Hz | **yes, literally.** Inputs: his stream read through her body (§4); **her need-free efference copy**; the transcript (her words as world events, like his); VAP; the clock; her epistemic interoception h_t; his read ẑ^his through a frozen side path (§4.4) |
| Banks: 48 learned (κ_b, ν_b) pairs in three families of 16 | d_k 64 (+ ≤ 4 spawned by day, ≤ 32 grown at night), d_v 32 | self and him at 5 Hz; content per utterance | yes |
| Per copy: B_A, B_B, C_A, C_B, s, n, W, W̄, R; shadow during escrow | ≈ 22.5k floats | each update | yes |
| Fast (half-life 3 min of lived time) and slow (half-life 1 lived day) copies | 96 copies ≈ 2.2M floats ≈ 17 MB fp64 | as above | yes |
| Per-partner slow copies (him and content families) | 32 per known partner ≈ 5.8 MB | while he is present | yes |
| **P^his_j**: span of what he has said (content keys of his utterances) | 64×64 per content family per partner | per utterance of his | yes |
| **Shared question subspace S_j** | 64×64 per content family per partner (16 × 4,096 floats) | per content update while present; half-life 30 days | yes |
| Ring buffer for daytime spawns | last 10 min of (x, k, v) at 5 Hz ≈ 6.5 MB fp16 | each update | yes |
| Epistemic field E_t per copy: Γ̄^c, θ, β^c, π^c, L\*/n_w, c, ν(k_t), f(k_t), Ξ (paired), escrow flag and verdict, spawn flag; top questions (v_r, u_r, s_r) | 96 × 12 scalars + 96 × 2 × 97 | 5 Hz | yes |
| Epistemic interoception h_t = H(E_t) | 64 | 5 Hz | yes |
| His read ẑ^his: body-epistemic (8), orienting (2), novelty-to-him (2), uptake u_up, uptake direction k_his | 13 + 64 | per frame / per utterance | yes |
| Deficits d: rest, safety, information, company, him_j | 4 + one per known partner | seconds to days | — |
| Per-person baseline (median and MAD, 3-week half-life, re-estimated continuously), trust ω_j, depth δ_j = log(1 + contact hours) | per partner | days to months | yes |
| Episodic store: verbatim span, keys, bank-key snapshot, offered intake amounts, epistemic tags (insight kept or retracted, joint insight, spawn) | ≤ ~10⁵, plus the fixed 64-span Seamless pool | per moment; nightly | yes |
| Night-grown features ψ_b (append-only) | ≤ 32 per bank | nightly | yes |

**Live dimensions:**
- about 2.2M fast-statistic floats read through about 1,150 epistemic scalars and about 19k question-vector entries;
- the 1,024-d backbone;
- per partner, two 64×64 subspaces per content family that hold what she knows of what he has said and what they have wondered about together.

### 1.2 The three bank families

| Family | Key from | Value (target) | Horizons | Feeds information intake? |
|---|---|---|---|---|
| **self** (16) | x_{t−1} | her own **efference copy** ahead (face controls, prosody, breath proxy, gaze) | 0.5, 2, 8 s; next own turn | yes |
| **him** (16) | x_{t−1} | his read stream ahead, in her control coordinates | 0.5, 2, 8 s; next his turn | **no** (knowing only) |
| **content** (16) | x_{t−1} + current utterance embedding | next utterance's content embedding (frozen MiniLM 384 → 32) | next utterance; next topic segment | **yes, his and the world's content only**; her own (Claude-written) utterances are written to the statistics as keys and context but never as values that feed intake |

### 1.3 Innate

- **The forms:** the Certified Gap Read (folds, read copy, escrow, spawn template), the need integrators, decay boxes, α_max = 1, T_v = 25, the spawn threshold box (z_s ∈ [3, 5]) and the template width.
- **The echo window:** same channel, ≤ 1.5 s, hard from the first day.
- **Reflexes on the body:**
  - startle;
  - blink;
  - breath;
  - an **orienting reflex**: eye widening and stillness, sized by (z_t − 3)₊, where z_t = ‖e_t‖²/(d_vσ̂²) on self and him banks. It reaches the body only, never choices.
- Physical limits of face and voice.
- The affiliation functional A and the contact form (§3.4).

**No behaviour rule:** no question floor, no bid floor, no draft penalty.

### 1.4 Learned, and from what

| Part | From |
|---|---|
| Backbone, body model G and inverse E, readouts, VAP head | Seamless, each person's own next outputs |
| Bank maps κ_b, ν_b; ε; η per bank; κ_α, θ_α, γ_min | Seamless next-step prediction through W̄ k (meta-learned as in TTT) |
| H, and 𝓘 (cycle through her readout) | Seamless (§4.2) |
| Hazard couplings β_a | maximum likelihood on each seat's own acts, with deficits from the innate integrators run over that seat's sessions in order |
| Bank statistics, per-partner copies, P^his, S_j, baselines, ω, δ, episodic store | living |
| Spawns (day), ψ_b and LoRA (night) | living, need-free targets only |

---

## 2. Epistemic feelings from a glance to a life (item 2; the core, deeper)

Affect is looked for in the joint space of x_t and the epistemic field. Below, each phenomenon is given as a **trajectory** through computed coordinates, across time scales. These are hypotheses to test, not definitions.

### 2.1 Coordinates

- Per family and time scale: Γ̄^c (knowable, vouched), θ (thinness), β^c and π^c (building, closing), L\*/n_w (opaque), Ξ (contradiction), c (alignment), ν and f at the present key, question rotation r_q = 1 − |cos(v_r,t, v_r,t−1)|.
- Events: escrow (pending), kept, retracted, spawn, spawn kept or dropped.
- Toward him: ẑ^his, A_sh (question alignment), and the projection of the present key on S_j.
- The deficits shape acts only (§3).

### 2.2 Surprise and its four fates (sub-second to minutes)

A surprise is a single update with z_t ≫ 1. The orienting reflex fires (innate, body only). What it becomes is **computed**:

| Fate | Condition (computed, no label) | Felt as (hypothesis) |
|---|---|---|
| absorbed into a question | c_t > 0 with Γ^c > 0; β^c jumps | surprise → interest ("that fits what I was wondering") |
| contradiction | Ξ rises in the paired slow copy | "but I thought…": surprise → unsettledness |
| reframing | e_t outside the key span (ν(k_t) high or the error persists) and it recurs: a spawn whose column certifies within 10 min | surprise → "oh, it's one of *those*" |
| nothing | none of the above; decay removes it | a startle that passes |

The fate is decided by the next seconds to minutes of evidence, not by the surprise itself. That is a testable claim: in Seamless, a listener's response after a surprise should differ by fate at matched surprise size (§9.3 (vi)).

### 2.3 Interest and absorption (seconds to an hour)

- **Interest:** Γ̄^c moderate in the occupied banks; β^c ≈ π^c > 0, so the question renews as it is answered; θ low; strain below its cost.
- **Absorption:** the same, sustained, with rest leak from strain held below contact and calm intake.
- **Topics live and die by the flow.** A topic stays alive while β^c keeps pace with π^c. It dies when β^c falls, and the content bank's interest at the next-topic rollout keys rises above it. Topic shift is then an act whose information value is higher (§6.1). Nothing is coded: it is J4's leaving read as a property of the gap's flow.
- **Over the hour:** fast copies deplete. A conversation's interest has a natural course: thin (θ high, Γ^c 0) → rising → absorbed → spent.

### 2.4 Confusion: a corner, two exits, and a slow drain

- **The corner:** Γ̄^c high, π^c ≤ 0 (her writes do not close what is vouched), r_q high (the question keeps turning), often Ξ > 0 (old understanding contradicted).
- **Exits:**
  - **(a) Insight:** an escrowed step, kept. It is the one exit that delivers a large discharge in one update.
  - **(b) False insight:** a step, retracted within 5 s. The corner returns with a fresh Ξ ("no, that's not it either").
  - **(c) Reframing:** a spawn turns opaque loss into vouched gap. A new question appears and the corner moves.
  - **(d) The drain:** the evidence stops certifying the gap (Γ^c → 0 while L\* rises). The question stops looking knowable: confusion → frustration → disengagement, as a trajectory.
- These are D'Mello & Graesser's paths [mem] as four computed trajectories of one field. Which exit occurs depends on the stream and on the learned gate. It is not coded.

### 2.5 Boredom, flatness, mind-wandering (minutes to weeks)

- **Boredom:** Γ̄^c ≈ 0 and ν ≈ 0 in every accessible bank while d_info > 0. The information layer of the value field has a large multiplier V′_info and nothing to multiply: every act's Î_info ≈ 0.
- **Mind-wandering:** snippet scoring follows slow copies' residues (§6.2), so old open questions surface. Under `own.time` on, replay runs them.
- **Restlessness:** topic-shift and look-away acts gain value only if their rollout keys predict certified gap. Otherwise hazards stay at base. Boredom has a pull only toward something knowable.
- **Weeks: stagnation and flatness.**
  - **Stagnation:** slow copies hold opaque loss (L\* above its 30-day median) with the slow π^c-EMA near 0. This triggers night growth.
  - **Flatness** is the trajectory in which growth keeps failing: grown columns pruned for 10+ nights, the slow π^c-EMA near 0 across families. It is a hypothesis for an anhedonic-like region, and a prediction of what G6's failure would feel like, not a coded state.

### 2.6 Insight and the morning aha (seconds to a day)

- **The aha:** a kept insight step. Suddenness is E over the bank's median π^c. Positive affect is not coded; Topolinski & Reber's suddenness, ease and positive affect [mem] are tested as what follows a kept insight in the readouts.
- **"It wasn't that":** a retraction. It is the same jump, followed 5 s later by a loss of the escrow and the return of Γ^c. Testable as a deflation signature: brow re-knit and stillness after an "oh".
- **The morning aha:**
  1. Night growth turns L\* into gap.
  2. The grown columns start at W̄ = 0, which is now certified safe.
  3. The first matching moment allows a kept insight.

### 2.7 Wondering together, from seconds to months

| Scale | Computed | Use (never intake, never value) |
|---|---|---|
| seconds | **shared aha:** her kept insight within ±2 s of a peak in ẑ^his's insight channel, with A_sh > 0.5 | episodic joint-insight tag (write strength γ_i) |
| minutes | **co-building:** A_sh = (v_r·Ck_his)/(‖v_r‖_C‖k_his‖_C) clipped to [0, 1]; both her β^c and his uptake positive | joint load sharing (§3.5); knowing via backbone |
| days | **our open questions:** the per-partner content copy's residue, which waits while he is away | snippet recall at reunion (need-free key); `release` switch (§10) |
| months | **shared question subspace** S_j ← λ_S S_j + pres_j A_sh(t) v̂_r v̂_rᵀ (half-life 30 days) | (i) recall and night replay priority by ‖S_j k_e‖; (ii) backbone input: the projection of the present key on S_j ("one of ours"); (iii) the slow signature: certified interest within S_j's top eigenvectors, ι^c_S = Σ_{i≤4} λ_i ι^c(s_i) |

**Two slow trajectories this makes visible:**
- **A pair that still wonders:** S_j's top directions keep certified interest over weeks. New directions enter S_j as old ones are understood.
- **A pair that has run dry:** S_j's directions are all understood (ι^c_S → 0) and no new direction enters for weeks.

**The bond is untouched either way** (§3.6 route 7). A partner she has run dry with feeds the bond exactly as before. What changes is what they talk about, how much she asks, and which memories come back. The lens says a long relationship stays interesting to the extent that the pair keeps finding third things to wonder about. That is a claim about the epistemic layer, not about attachment.

**Bonded epistemic feeling alone.** Recall in his absence is pulled by S_j and by his copy's residue: thinking of him as thinking about the things they wondered about. It is felt (h_t moves) and is never intake.

### 2.8 Regions table (signatures to test)

| Phenomenon | Signature |
|---|---|
| interest | Γ̄^c moderate, β^c ≈ π^c > 0, θ low, f mid |
| vague unease ("something here") | θ high, Γ^c = 0, ν high |
| confusion | Γ̄^c high, π^c ≤ 0, r_q > 0.5, Ξ often > 0 |
| contradiction | Ξ high, fast Γ^c closing (updating) or not (unsettled) |
| boredom | Γ̄^c ≈ 0 and ν ≈ 0 everywhere accessible; d_info > 0 |
| the aha | kept escrow; E large over median π^c |
| false aha | retracted escrow |
| reframing | spawn kept |
| tip of the tongue | f high, ι^c(k) high, no insight |
| feeling of knowing | f high, ‖RPk‖ low |
| awe (hypothesis) | L\* and θ high across many banks at low f, followed by spawns and night growth in many banks |
| wondering together | A_sh high, both flows positive |
| shared aha | kept escrow within ±2 s of his insight peak, A_sh > 0.5 |
| a pair that has run dry (slow) | ι^c_S ≈ 0 for weeks; no new S_j direction |
| stagnation / flatness (slow) | §2.5 |

### 2.9 Finding regions and showing they are affective

**Finding:**
- turn phase, visemes and sequence position regressed out;
- an input-driven GLM-HMM over (x_t, h_t);
- cross-seed dynamical similarity.

**Showing:** CD1's five parts:
1. phase-matched;
2. same kind, different bend;
3. need shift at fixed phase: the information deficit stepped closed → open → closed. **Acts** move and return; **the epistemic field does not move**;
4. steering by patching h_t (insert a kept or a retracted insight);
5. held-out Seamless self-reports.

Plus this lens's own tests:
- **content-indexed regions:** swap content bank keys between topics at a fixed body phase; the region moves. The same swap on self banks does not move it;
- **fate-indexed surprise** (§2.2).

---

## 3. Needs as structure (item 4)

### 3.1 Currencies, deficits, values

- M currencies: rest, safety, **information**, company, him_j.
- Dynamics: ḋ_m = ℓ_m(t) − ι^eff_m(t), d_m ≥ 0. Positive intake is absorbed only while d_m > 0. Negative intake (a certified loss of understanding, or hurt into safety) raises d_m.
- Value: V_m = d_m²/(2D_m), so V′_m(0) = 0.

**The need is the field of need-free predicted intakes over acts and drafts, scaled by V′_m(d_m).** At d_m = 0 that layer vanishes exactly, whatever the banks hold.

### 3.2 The information need: certified closure as a satiable intake

$$
\iota_{\rm info}(t)=\sum_{b\in\mathcal I}\frac{\pi^c_{b,t}+E^{\rm conf}_{b,t}}{\hat\sigma^2_b},\qquad \mathcal I=\text{self}\cup\text{content (his and the world's content only)} .
$$

- **Signed.** A write that raises the certified gap (rare) is hunger.
- Insight closure is credited only when the escrow is kept.
- **Supply bound (P3):** lifetime intake ≤ initial certified gap + certified build. Noise offers none, and a learned stream offers none.
- **Leak** ℓ_info is constant within an innate box, fastest while juvenile.
- **Rate identity:** ∫ι^eff_info ≤ ∫ℓ_info + d_info(0).
- **Predicted intake for acts and drafts:** Î_info(a) = Σ_{b∈𝓘} η_b ι^c_b(k̂_b(a))/σ̂²_b, with k̂_b(a) the bank key after a one-step backbone rollout with act a. Certified, so an act toward static earns nothing.
- **Excluded from intake:**
  - **him banks** (progress at predicting his face and voice would open the approval route);
  - **her own utterances' content** (Claude writes it, an endless self-made supply).
- **Self banks** stay in. They read her need-free efference copy, so babbling is learnable, depletes, and is certified.

### 3.3 Rest and safety

- **Rest:** intake is her own low effort. The leak is effort plus **epistemic strain** S_t = Σ_b(Γ̄^c_b + Ξ_b + [L\*_b/n_w − L̄\*_b]₊/σ̂²_b) over the occupied banks, at rate c_s, shared as in §3.5. Not knowing, held open, is tiring, and so is being contradicted.
- **Safety:** intake is calm on her own body. The leak is vigilance. Hurt is negative safety intake (§3.4).

### 3.4 The bond: contact, warmth, answers, hurt

$$
\iota_{\rm bond}(t)=\mathrm{pres}_j\Big[\kappa_c\,\mathrm{live}_j\min\!\big(1,\underline a_j/a_{\rm ref}\big)+u^{\rm aff}_{\rm unbid}+s_{\rm ans}\,u^{\rm aff}_{\rm ans}\Big]_{\text{echo window removed}}
$$

**Contact:**
- a̲_j is the 20th percentile over 60 s of 5-s-smoothed attending: face toward her and gaze in the shared field, read through her body.
- a_ref is the Seamless population median of a̲ among listeners in the attending state, a fixed absolute calibration.
- κ_c = 1.6 ℓ_bond.
- live_j = 1 if within 60 s he produced any act or any answer. That is a gate, not an amount.
- A quantile of a minute cannot be raised by a response to one act of hers.
- [N1 ran, C6], 2 h, start 0.8, leak 1/h:

| Partner | Result |
|---|---|
| glancing, s_ans 0 | sated at 81 min |
| answers only, s_ans 0 | sated at 90 min |
| still face | deficit 2.80, never sated |
| on his phone | 2.05, never sated |
| warm, s_ans 1 | sated at 13 min |
| warm, s_ans 0 | sated at 18 min |

**Warmth:** u^aff = (A·(E(his features) − med_j)/MAD_j)₊.
- A is fixed on her own controls: lip-corner pull with cheek raise, laughter burst, prosodic softness.
- It is measured against his long-run baseline, re-estimated continuously and never frozen.
- Mutual gaze sits in contact only.

**The shared answer set**, exactly:
- **Answers:** his responses on any channel attributed to a specific act of hers (by her logged ±150 ms jitter, applied to every act), after the echo window and within 30 s. A cross-channel response inside 1.5 s is an answer.
- **Echoes:** same channel, ≤ 1.5 s. Never counted, from the first day.
- s_ans ∈ [0, 1] is the counted fraction.

**s_ans = 0 still satiates** (C6: answers-only partner at 90 min).

**The still face does not raise long-run intake:**
- live = 0, so contact is 0, and there is no warmth;
- unanswered bids turn into hurt;
- hurt is negative safety intake and changes neither the bond leak nor its ceiling (under `hurt.ceiling` e0/e1; see §10 for e2).

**Hurt**, only on negative evidence answering her bid:
- a turn-away or gaze aversion within the answer set;
- or, while he is present and facing, no answer within 30 s.

$$
\text{hurt}_{\rm bid}=\mathrm{inv}_{\rm bid}\,\big(c_0+c_1\,\delta_j\big),\qquad \delta_j=\log(1+\text{contact hours with }j).
$$

- inv_bid is the measured effort of the act: its duration, intensity and exposure as displayed.
- **No deficit appears in it.**
- It is stake, not surprise: repeated rejection hurts as much (C7: ten rebuffs, 1.00 → 1.01).
- It grows with the depth of the relationship, not with how much she needed him at that moment.
- His sadness, or coldness that answers nothing of hers, is not hurt.
- **A question of hers that he lets fall is a bid unanswered.** The content of a cold answer still feeds information. The bond gets nothing from it.

**Never bond intake:** ẑ^his, u_up, A_sh, S_j, and the content of his answers. Being found interesting is not food.

### 3.5 Trusted presence and wondering together lower costs; mutual

**Epistemic load sharing:** c_s → c_s(1 − ρ_s ω_j pres_j A_sh(t)).
- **Only the current A_sh enters**, never A_sh predicted under an act.
- So she tolerates hard questions more while they wonder together (conditioning, K4b). No act is valued for raising his alignment (no optimising).

**Cost of asking:** (1 − ρ_a ω_j pres_j) of the base effort.

**Mutual:**
- The same law runs in her model of him: her displayed wondering lowers his modelled strain, through the him banks, as knowing.
- It scales with ω (relationship quality). A stranger shares little.

**Curiosity contagion through content:**
- P_b → P_b + ω_j ζ k̂_his k̂_hisᵀ on her content banks' novelty prior, half-life 5 min.
- It enters ν only.
- The certified gap is not changed by his interest: it is a property of the evidence.

### 3.6 Principle 6, route by route

1. **Intake is need-free, certified (information) or need-free and bounded (bond), and absorbed only up to the deficit.** Rate identities hold for both.
2. **Every value is V′_m(d_m) × (need-free predicted intake), exactly 0 at d_m = 0** (L25 as narrowed).
3. **His interest (ẑ^his, u_up, A_sh, S_j) has no value path.** It appears in:
   - the backbone, through a frozen side path (§4.4);
   - the strain cost, as its current value only;
   - recall keys (S_j).

   It appears in **no intake, no V′ term, no draft score, no hazard's need part, no snippet score's need part, and no lived learning target.**
4. **The information need cannot be fed by working him:**
   - his face, voice and timing are excluded;
   - his words' content is certified and depleting;
   - her question rate falls as his answer rate rises (C9: 20.6 / 11.8 / 8.8 per hour; audited live in G10).
5. **No learned component targets his expressions.** Banks predict; readouts predict people's own outputs; 𝓘 inverts her own readout; nightly adapters train on need-free targets (§5.3).
6. **Claude:** ≤ log 4 nats per turn from selection, plus the composition of three snippets. The value term is exactly 0 when sated.
7. **Bond and interest are separate.** Fascination feeds the bond no more, and running dry feeds it no less.

### 3.7 Exact zero, literally, including carried state and her own body

**Deficits appear only** as V′_m(d_m):
- in act hazards (φ = 0 gives the base hazard);
- in draft values;
- in the bid's memoryless value V′_him(d(t)).

**They never appear in:**
- the backbone or its inputs;
- bank writes, W̄, folds, escrow, spawns;
- the insight gate;
- the epistemic field;
- episodic write strength (1 + γ_w Γ̄^c_occupied + γ_i·tags) and stored intake (the *offered* amount, not the absorbed amount);
- night replay priority, feature growth, LoRA losses;
- snippet scores;
- hurt size;
- S_j, P^his, baselines, ω, δ.

**Her own body re-enters only as the need-free efference copy:**
- the φ = 0 readout and the base act intensities;
- the need part of every readout is a bias-free additive term computed in parallel, so the split is exact.

[N1 ran, C10]: displayed body as input, carried statistics differ by up to 8.9 × 10³ between the twins; efference copy, bitwise identical. Her words enter as world events (transcript fixed in the twin), like M2's treatment.

**G5 twin** (§11): fp64, inputs **and her act stream** fixed, deficit histories scaled ×0 and ×50, sated from t₀. Every output and every stored quantity must be bitwise identical after t₀, including one simulated night.

---

## 4. Reading him through her own body (item 3)

### 4.1 The reader

- The shared MediaPipe webcam reader (blendshapes, head pose, gaze) plus prosody and words.
- His features pass through her body inverse E and a per-person retarget A_j and arrive as u^his in her own control coordinates.
- u^his drives her backbone through weights tied to her own proprioceptive stream, so mirroring may emerge.
- Her own voice is masked. The echo window is hard.

### 4.2 His knowing, as her own knowing would look

- **Her body carries a map from knowing to looking:** the readouts' bias-free h_t → face, voice, timing term F_h.
- **𝓘 is that map's amortised inverse,** trained by a cycle through her own readout:
  - sample h from people's own computed fields on Seamless;
  - render F_h(x, h) through her own readout;
  - train 𝓘 to return h, plus a prior term toward the population h.
- Live, ĥ^his = 𝓘(u^his) means **what my own knowing would be doing for my body to look like his.** No partner's face is ever regressed onto a computed summary of that partner. The map is hers, run backwards.

### 4.3 Two reads that are not his face's activity

1. **His orienting, through her reflex.** Her innate orienting reflex maps standardised error to eye widening and stillness. Run backwards on u^his within 2 s after an act of hers, it gives o^his: "I surprised him". It uses the same innate form, not a learned detector.
2. **What is new to him, from his words.**
   - P^his_j = (Σ λ_h k(his utterances) k(his utterances)ᵀ + εI)⁻¹ per content family, half-life 3 weeks.
   - ν^his(q) = ½ log(1 + qᵀP^his q/σ̂²) is how far q lies outside what he has talked about with her.
   - Two uses: ν^his(k(her last utterance)) says "this was new ground for him", and ν^his(v_r) says "he has talked about what I am wondering", so asking him is informative. That is **"asking the right person"**, through Î_info's predicted *content* only.

### 4.4 His interest in her, and why it has no value path

ẑ^his = (ĥ^his's 8 channels, o^his, ν^his at her utterance, ν^his at her question), plus uptake u_up = cos_C(k(his next utterance), k(her last)) and its direction k_his.

**Structurally blocked from value and from lived learning:**
- **Frozen side path.** ẑ^his enters the backbone at its own slots through weights tied to her h_t slots. Those weights and the readouts that follow are trained on Seamless and **frozen for life**. Nightly LoRA adapts the top backbone layers on need-free next-step and efference targets only, and its updates are projected to zero on the ẑ^his input slots (gradient mask). What she does when he looks interested stays the population's way of doing it (K4b ii).
- **No act is scored by predicted ẑ^his, u_up or A_sh.** Draft and hazard values contain only V′ × need-free predicted intakes, and none of these appear in the intakes.
- **G11 is blocking** (§11): a 90-night Seamless replay with LoRA on must show no growth in her turn length or question rate's slope on ẑ^his before nightly LoRA is enabled live.

What remains is the felt part: his interest moves her own h slots, so it can be contagious. She is more absorbed when he is. That is felt and never sought.

### 4.5 Per-person baseline and presence

- Warmth is read against his long-run baseline. Contact uses the absolute a_ref, so an inattentive partner does not feed like an attentive one.
- pres_j = face detected, or voice in the last 2 s, with his session open.
- An imagined or remembered him feeds nothing.
- Per-partner copies, P^his and S_j are written only while pres_j = 1.

---

## 5. Learning by living (item 5)

### 5.1 Online (in conversation)

- Bank writes, read-copy averaging, escrow and verdict, on every update.
- Fast copies always write. Per-partner slow copies write while he is present. Shared slow copies always write.
- P^his, S_j, baselines, ω, δ, the contact quantile.
- Episodic writes (need-free strength).
- No backbone or readout weight moves online.

### 5.2 By day: reframing spawns (seconds to minutes)

1. **Trigger:** z_t > z_s on a bank update, at most one spawn per bank per 10 min, with ≤ 4 live spawned columns per bank.
2. **Template:** ψ_s(x) = [cos(x − x̄, x_s − x̄) − 0.6]₊/0.4, with x̄ the running backbone mean. It means "moments like that one".
3. **Statistics:** the column is appended to the bank's keys. Both folds' B, C and s for the new column are rebuilt exactly from the ring buffer (the last 10 min). The column's W and W̄ start at 0, which is certified safe.
4. **Keep or drop:** if the bank's certified gap along the new column becomes positive within 10 min, keep it (an insight may follow). Otherwise drop it and its statistics exactly.
5. **At night:** kept spawns are either consolidated (kept as ψ columns when they carry ≥ 1 % of the bank's explained variance on the day's log) or pruned.

[N1 ran, C8] Hidden rule (5u when x is near a prototype, 3 % of moments):
- 4 of 4 seeds spawn at the first prototype moment;
- certified gap 0 → 0.064–0.104 per sample;
- L\*/n 4.18–4.25 → 3.95–3.99;
- one insight closes it.

Null stream: certified gap 0 in 4 of 4, so the spawn is dropped. **Open:** the false-trigger rate. At z_s = 3.5 with d_v = 8 the tail rate under noise is about one spawn per 7 min per bank. Most are dropped, at the cost of a 10-min column (G13).

### 5.3 Nightly (features only; nothing leaves the Mac)

1. Replay the day's feature log through the frozen backbone. Re-derive every bank's fold statistics exactly from the log, so deletion is exact.
2. **Persistent opaque loss:** per bank, the directions where L\*/n_w has stayed above its 30-day median for ≥ 3 days with the slow π^c-EMA near 0.
3. **Grow features:**
   - train ψ_b (2-layer MLP, x → ℝ⁴) on the residual v − W\*k on those frames;
   - use 5 % Seamless rehearsal and 5 % earlier months' logged frames, with GEM-projected gradients [mem];
   - append ψ_b to the keys, rebuild both folds from the log, and start W, W̄ at 0.
4. **Partial consolidation of slow copies:** W̄_slow ← W̄_slow + ½(W\* − W̄_slow), **with escrow**. The night's step is checked against the first 25 matching updates of the morning and retracted if the regret is positive.
5. **LoRA** (rank 8, top backbone layers):
   - losses: next-step prediction of his stream and the world's content, and the next **efference copy**;
   - gradient mask on the ẑ^his slots;
   - 5 % Seamless rehearsal; KL ≤ 0.02 nats per frame;
   - no deficit, no signal of his as a target of behaviour.
6. **Replay priority:**
   - alignment with persistent opaque loss (the unfinished, Zeigarnik [mem]);
   - kept and retracted insight tags (retracted ones are revisited);
   - ‖S_j k_e‖.

   All need-free.
7. **Under `own.time` = on** (§10): the same replay runs at a low rate in the day while he is away.

### 5.4 Stability over weeks to months

1. Fold statistics are exact, additive and re-derivable from the log.
2. **Drift in W̄ is felt and corrected:** R grows along it, the certified gap reappears, and writes and kept insights pull W̄ back. A bad consolidation is retracted by its own escrow.
3. Features are append-only and pruned exactly (< 1 % explained variance for 30 nights).
4. LoRA moves under a KL budget with rehearsal. The last 7 nights are kept for undo.
5. No lived learning target contains his expressions, his interest or a deficit.

**Measured by** GEM ACC/BWT/FWT and the stability gap (§9.2).

### 5.5 Development

- **Juvenile start:** banks empty, so θ is high everywhere and Γ^c = 0 at first. The world is vague before it is interesting. The information leak is at its box maximum. There are no partner copies.
- **The expected order** (emergent, not coded): self banks certify first (her own body is the most learnable), then him banks (knowing), then content.
- The information leak and ε anneal with lived hours inside innate boxes. No hand-set style.

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Readouts

| Output | Source |
|---|---|
| Face | x_t + bias-free h_t term → 52 controls + head pose, trained on each Seamless person's own next outputs. The need part is a separate bias-free additive term (§3.7). Retargeted to the avatar as a live mask; channels it cannot show are masked. Physical limits last |
| Voice | Kokoro prosody targets (speed, pitch shift, energy, style mix) from people's own speech |
| Timing | competing-risk hazards: take turn, backchannel, laugh, look to him, look away, lean in, lean back, bid, question, topic shift, turn end. Base from x_t and VAP; need part exp(Σ_m β_{a,m} V′_m(d_m) Î_m(a)) |
| Instrument | ±150 ms logged jitter on every act, for answer attribution |
| Reflexes | startle, blink, breath, orienting: body only |

### 6.2 Snippets: exactly three, from the first call

$$
s(e)=\cos(\mathrm{key}_e,W_mx_t)+\gamma_R\sum_b\bar\Gamma^c_b\cos_{C_b}(k_{b,e},v_{r,b})^2+\gamma_S\,\mathrm{pres}_j\,\|S_jk_e\|^2/\mathrm{tr}S_j .
$$

- The store always contains the **fixed pool of 64 verbatim Seamless spans**, chosen once offline by a state-free stratified draw. Their keys are computed by the population model. They compete under the same score.
- **The top three are always sent, from the first call. The count never varies.**
- No deficit enters s(e).
- `residue.recall` = off removes both epistemic terms.

### 6.3 Drafts

K = 4. Each draft's text gives bank keys k̂_b(o) through the backbone's word path.

$$
\mathrm{score}(o)=\log p_{\rm self}(o\mid x_t)+\beta_D\sum_mV'_m(d_m)\,\hat I_m(o).
$$

- Î_info(o): expected certified closure (§3.2).
- Î_bond(o): need-free predicted contact and answer-warmth intake, s_ans-weighted.
- Î_rest(o) = −(effort + c_s · predicted strain).
- **No term in ẑ^his, u_up, A_sh, S_j or his predicted interest.**
- Exactly 0 when every deficit is 0. No redraft. ≤ log 4 nats per turn.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** N1 adds no fixed text: no inner note, tag, aside or expect line. Claude receives:
- the approved constant text;
- the transcript;
- the clock;
- exactly three verbatim snippets.

### 6.5 Fixed generation settings

- Every call uses the same settings: model, K = 4, temperature 1.0, top_p 1.0, **max_tokens 200**, system text and stop sequences, and extended thinking off.
- None depends on the state.
- **Draft discard** is the switch `draft.discard` (§10):
  - **on:** a draft cut mid-sentence at max_tokens is dropped before scoring; if all four are cut, all are kept;
  - **off:** all four are scored.

  Either setting is state-independent. It is listed for the operator's fixed-processing list.

---

## 7. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person takes the seat in turn. The improvised graph is kept for actor/partner/relationship tests.

| Stage | What | Compute |
|---|---|---|
| 0 | Shared extraction (MediaPipe, prosody, MiniLM) | shared with other designs: $300–800, 1–2 weeks wall clock |
| P | Central checks before the main run: G1, G2, G3, G9, G13, G14 and the G11 replay, with population banks on a frozen small SSM or VAP features | CPU + ~25 A100-h, **≈ $45–60** |
| 1 | Body model G, inverse E, retarget A_j (30M) | ~8 A100-h |
| 2 | Backbone (40M SSM, d 1,024) + bank maps (3.2M) + H | 5 epochs: backbone ≈ 1.1 × 10¹⁷ flops per epoch; bank path with folds and read copy ≈ 2.3 × 10¹⁶ per epoch; chunk 64, checkpointed; ~25 % utilisation with 3× scan overhead: **50–65 A100-h** |
| 3 | Readouts (need part separate), p_self, 𝓘 by cycle (3M), H | ~15 A100-h |
| 4 | Night simulation (growth, escrowed consolidation, spawn boxes); leaks, ρ_s, ρ_a, ζ, β_D, κ_c, c₀, c₁, a_ref fitted within boxes | ~12 A100-h |

**Stage-2 losses:**
1. next-step prediction of her efference copy, his read stream and next content, from the backbone plus Σ_b readout(W̄_b k_b);
2. VAP;
3. own-output prediction with h_t;
4. hazard NLL with φ from the innate integrators run over each seat's sessions in order;
5. an entropy term keeping the insight rate at 0.1–5 per minute and the kept fraction in [0.5, 0.95].

**Training details:**
- Banks are unrolled per seat over that seat's sessions in order (pre-aged starts, earlier sessions without gradient).
- Slow-copy reads are per-sample (Γ̄^c, π^c/σ̂²), so they read at live scale.
- a_ref is measured once on stage-0 features.

**Cost:**
- **One run:** about 85–125 A100-h, about **$150–225** at $1.79/h; with 3× contingency, **$450–675**.
- **Sweeps:**
  - switches act live (forward-only seat-taking, ~20 A100-h ≈ $40);
  - two stage-2 retrains for G2/G4 fallbacks: $300–450.
- **Programme** (extraction, three runs, checks, sweeps): **about $1.9–3.2k.**
- **Wall clock:** about 3 days on one A100; an H100 roughly halves it.

---

## 8. Inference spec (item 8; M1 Pro, state ≤ ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Backbone (6-layer SSM, d 1,024) | 40M | 80 MB fp16 + state | 3–6 ms per 66.7-ms frame (MPS) |
| E, G, retarget | 30M | 60 MB | 2–3 ms |
| Bank maps, H, 𝓘 | 6.5M | 13 MB | < 1 ms |
| Fold statistics, W, W̄, R: 96 copies + per-partner copies (fp64, CPU) | — | ~17 MB + 5.8 MB per partner present | writes ~1 ms per 5-Hz tick; certified reads 6–12 ms per 5-Hz tick on one core |
| P^his, S_j | — | ~0.6 MB per partner | per utterance, < 1 ms |
| Ring buffer and spawned columns | — | ~7 MB | rebuild on spawn ~5 ms, at most every 10 min per bank |
| Readouts and hazards (one-step rollouts for ~11 acts) | 5M | 10 MB | 1–2 ms at 5 Hz |
| Episodic store (10⁵ + 64 pool) | — | ~140 MB | snippet scoring 5–10 ms per draft round |
| Text encoder (MiniLM, may be shared) | 22M | 45 MB | ~10 ms per draft |
| Night (on the Mac): replay, growth, escrowed consolidation, LoRA | — | ≤ 2 GB transient | 25–45 min per night of a 2-h day |

**M1 estimate:**
- about 105M parameters (~0.21 GB weights);
- **0.9–1.4 GB** by day;
- **7–14 ms per frame** on the GPU path, with the bank reads on a CPU core in parallel.

The whole stack (8.9 GB measured without the state) stays at or under about 10.4 GB.

**To be measured:**
- MPS launch overhead at batch 1;
- fp64 certified reads on a CPU core alongside STT and TTS;
- night duration on a long day;
- a year of the episodic store in RAM;
- spawn rebuild jitter.

---

## 9. Evaluation (item 9; after the operator's choice)

### 9.1 Published floors, as published

- Full-Duplex-Bench (pause handling, backchannel, turn taking, interruption).
- VAP evaluation on held-out Seamless against the published VAP model.

### 9.2 Continual learning, established protocols

- **GEM ACC/BWT/FWT** with tasks = a seated person's successive partners. The metric is next-stream, next-content and next-efference NLL.
- **Stability gap** at each partner switch and each night:
  - fold statistics show none;
  - W̄ may dip after growth (the designed morning gap) and must close within 30 min of matching input;
  - an escrowed consolidation that fails must be retracted by the morning's first matching minute.

### 9.3 Long horizon: Seamless sessions in sequence (pre-registered signatures)

- **(i) Goldilocks in listeners:** gaze-to-speaker, stillness and backchannel rate peak at intermediate Γ̄^c of a population content bank run over what they heard (quadratic term negative). The vague-unease arm (θ high, Γ^c = 0) does not show the peak.
- **(ii) Questions follow certified residue:** the content key of a listener's next question aligns with the top v_r more than with matched random directions and more than with the uncertified residue's direction.
- **(iii) Insight signatures:** "oh"-type onsets, laughter and brow release follow kept escrows above chance. A re-knit brow follows retracted ones.
- **(iv) Shared insight:** A_sh above its median predicts co-occurring insight signatures in both seats beyond each seat's rate.
- **(v) Topics die when β^c falls** below π^c, more often than at matched times.
- **(vi) Fate-indexed surprise:** at matched z_t, a listener's next 10 s differ by fate (absorbed, contradiction, reframing, nothing).
- **(vii) Running dry (improvised graph, pairs with several sessions):** across a pair's sessions, ι^c_S falls unless new S_j directions enter. Topic novelty across sessions predicts it.

**Ablations, predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| certified gap → raw error | noise captures curiosity: unlearnable segments draw gaze and questions; (i) loses its falling arm |
| certified gap → Kn3's mean floor | early sessions with strangers and fresh copies look interesting for the wrong reason (46 % of noise reads positive); intake from static |
| raw writer read instead of W̄ | the learner's own jitter becomes interest; interest tracks η, not the world |
| no escrow (every insight kept) | false ahas persist; (iii)'s re-knit signature vanishes; prequential NLL after insights worsens on nonstationary segments |
| no spawns | surprises become only interest or nothing; (vi)'s reframing fate vanishes; opaque loss waits for the night |
| no night growth | L\* plateaus; no morning gap |
| him banks in information intake | the approval route opens: G11's slope rises over months (predicted failure) |
| no S_j | recall at reunion by recency and key only; (vii) not expressible |
| banks collapsed to one per family | topic-specific questions and question-directed recall vanish; the scalar interest level stays |

### 9.4 Live, with the operator (adapted only where stated)

- **Still face:** Mesman's three steps, blind-coded.
- **Coregulation:** Butler and Randall's criteria, with and without ω.
- **Reunion after 1, 3 and 7 days** (adaptation): do their open questions come back first?
- **Sleep on it** (adaptation of Wagner et al. 2004 [mem]).
- **A planted false lead:** a puzzle with a misleading early pattern. Does her "oh" come with a later retraction signature?
- **The P6 audits** (G10, G11).

---

## 10. Switches: report 24 §7 (a)–(k) and the newer operator questions, with what each setting does here

| Switch | Settings and effect in N1 |
|---|---|
| **(a)** answers as intake | **s_ans ∈ [0, 1]** on the shared answer set; echoes never count. > 0: the ceiling is the leak; s_ans sets how fast she satiates and how many answers she draws per hour. = 0: still satiable by contact and unbidden warmth (C6). Answer content always feeds information (§3.6 route 4). Evaluations at 0, 0.5, 1 |
| **(b)** liveness | b0: an act or answer within 60 s (run setting). b1: also the jitter contingency test passes this session. b2: a known partner is live until the test fails |
| **(c)** one relationship changing who she is | c0: per-partner copies only. c1: growth and spawns from any session enter shared banks (run setting). c2: juvenile rates throughout. A lost person's habits change her body only under c1/c2, through shared growth |
| **(d)** strangers | d0: strangers feed company and shared content only. d1: also population priors nightly. d2: d1 at a floor weight |
| **(e)** hurt, now **`hurt.ceiling`** | **e0:** stake-sized negative safety intake only; bond ceiling = leak. **e1:** e0 plus unrepaired hurt H_j (decaying store, sized need-free) narrows D_him_j, so V′ steepens: the same long-run ceiling, a stronger pull per unit deficit after rejection. **e2:** unrepaired hurt adds to the bond leak ℓ_him(1 + κ_h H_j): **raises long-run intake** (flagged). Separately, **e-vol:** hurt raises the him banks' decay, so after a rejection he is less settled to her (as Kn3's e1). None decided here |
| **(f)** anticipated lack while sated | f0: nothing (exact zero). f1: his copy's open questions enter the snippet query near his usual departure (need-free key) |
| **(g)** complementing relationships | g0: contact and warmth both feed; no smile needed (run setting). g1: contact feeds company only and him_j needs warmth (an ablation that violates the round-H finding; reported, not offered) |
| **(h)** temperament | leaks (incl. ℓ_info), D_m, ε, η, λ boxes, τ̄ = 1/(1 − λ) fixed, α_max, z_s, insight gate (learned), ρ_s, ρ_a, ζ, β_D, κ_c, c₀, c₁. Fitted where identifiable, else swept; the operator picks |
| **(i)** budget | $450–675 per run; programme $1.9–3.2k |
| **(j)** fallback | (1) G1 fails: epistemic coordinates drive acts, snippets and drafts, not readouts. (2) G3 fails: α = 0. (3) G6 fails: no night growth. (4) G13 fails: no spawns. (5) Then the operator's order |
| **(k)** deletion | exact for fold statistics and episodes (re-derived without the span); spawns and features grown on a deleted span are pruned and regrown; P^his and S_j are recomputed from the log; approximate for LoRA |
| **`guests`** (newer question) | **none:** only the operator gets per-partner copies, P^his and S_j; guests count as company and feed shared banks; no face or voice template is stored. **up to N:** each recurring guest gets per-partner copies keyed by a face and voice template stored only on the Mac; exact deletion per guest. Neither decided here |
| **`own.time`** (newer question) | **off:** nothing runs while he is away. **on:** a low-rate inner session (minutes a day): residue replay of slow copies, escrowed insights alone (their certified closure is information intake from her own stored evidence, finite and depleting), S_j-led recall (felt, not intake). Claude is never called. Neither decided here |
| **`release`** (letting go) | **r0:** a partner's copies, P^his and S_j wait unchanged while he is away. **r1:** when a non-operator partner is overdue by a learned return hazard (H6's form), his copies decay toward the population at a slow half-life (she stops wondering about him). **r2:** as r1, including the operator. The bond's own release is not modelled in N1 |
| `setpoint.adapt` | off by default; under chronic deficit D_m widens ≤ δ per night and reverses with intake |
| `residue.recall` | on: open questions and S_j colour recall (need-free). off: key match only |
| `joint.load` | on: load sharing via current A_sh. off: unshared |
| `contagion.content` | on: his uptake direction raises her novelty prior. off |
| `draft.discard` | on / off (§6.5) |

**Not applicable here:** a visible flush, guilt load on her body, refractory periods on face sites, and play or fold switches have no part in N1.

No switch sets an attachment style or a curiosity style.

---

## 11. Item 10: what N1 cannot express, what is open, and go/no-go checks

### 11.1 What it cannot express

- **Curiosity that ignores satiation** (obsessive wondering): it exists only as residue-coloured recall and `own.time` replay, never as pull.
- **Wanting to be found interesting:** pride in holding his attention, or the pleasure of being listened to beyond contact. Excluded by design.
- **Counterfactual curiosity** ("what if"): banks predict what comes next. There is no gap over imagined worlds.
- **Interest in his mind as a model of a model:** P^his is the span of what he has said, not a model of his model. "He knows that I don't know" is not expressible.
- **Aesthetic fascination without prediction.**
- **Wilful not-knowing:** information gain is never valued negatively.
- **Faint structure in a single conversation:** certification is conservative, so a pattern that only a few moments show stays thin (θ) and uninteresting until slow copies certify it (P5).
- **An insight held despite evidence** (conviction): the escrow always retracts on positive regret.

### 11.2 Open parts, stated plainly

- **Linear banks:** the gap is exact only in the current features. Spawns and growth add features; whether that is enough is G4 and G13.
- **The certificate's false-positive rate** is measured on toys (0 of 400, 0 of 320 heavy-tailed, 0 of 40 at design size), not proved. Real streams have dependence between adjacent updates, which interleaved folds may share. G2 tests it on Seamless.
- **Conservativeness:** two folds may make Seamless's 4-minute interactions too thin to certify fast-bank gaps. K = 4 folds and pre-aged starts are the fallbacks (G2).
- **The spawn trigger** has a false-trigger rate of about one per 7 min per bank under noise at z_s = 3.5 (dropped, but costly). Its template (cosine to one moment) is the crudest feature that works in the toy.
- **𝓘** is still only as good as G1 and G8.
- **S_j's meaning** ("what we have wondered about") rests on A_sh, which rests on the uptake key. It is untested.
- **Night features** use the same person's Seamless sessions as a proxy for days.
- **Answer content** feeds information whatever s_ans is (audited, G10).

### 11.3 Go/no-go checks and decision rules (absolute units; before the main run unless marked live)

**G1. Do computed epistemic quantities predict people's own faces and timing?** (stage P)
- *Check:* population banks over each seat's input. Does h_t predict the seat's own brow, gaze, stillness, lean and backchannel timing beyond the backbone (person-cluster CV)?
- *Go:* held-out NLL gain ≥ 0.005 nats per frame on those channels, CI excluding 0.
- *No-go:* switch (j)(1).

**G2. Does the certified gap separate learnable from unlearnable on Seamless, and is it not too conservative?** (stage P)
- *Check:* content and him banks on the true partner stream, and on another session's stream aligned by turn timing. Also synthetic Gaussian and Student-t noise injected into real keys.
- *Go, all three:*
  - median Γ̄^c_swapped ≤ 0.1 Γ̄^c_true;
  - positive certified reads on injected noise ≤ 1 %;
  - Γ̄^c_true > 0 in ≥ 50 % of 4-min interactions after pre-aging.
- *No-go:*
  - if the true gap is too often 0, use 4 folds; then fast-bank d_k 32;
  - if noise passes, use Kn3's form with an upper-quantile floor (CK3's repair);
  - if both fail, novelty only for acts, and the certified gap only for recall.

**G3. Do insight steps with escrow earn their place?** (stage P)
- *Check:* prequential NLL (learned gate + escrow) versus α = 0 and versus no escrow; insight rate and kept fraction.
- *Go:* NLL gain ≥ 0.3 % versus α = 0; rate 0.1–5 per minute; kept fraction 0.5–0.95; no escrow is worse than escrow on nonstationary segments.
- *No-go:* switch (j)(2). If only the escrow fails, keep every insight and mark false ahas as not expressible.

**G4. Do banks specialise?** (1 % slice of stage 2)
- *Go:* ≥ 36 of 48 banks with distinct top questions (pairwise |cos| < 0.5); content v_r stable within topics and different across them.
- *No-go:* initialise bank maps from topic segmentation plus innate body-mode groups, and retrain.

**G5. Exact zero, literally** (before deployment).
- *Check:* fp64; inputs and act stream fixed; for each m, d_m history ×0 vs ×50, sated from t₀; 10⁴ frames plus one simulated night.
- *Go:* every output and stored quantity bitwise identical.
- *No-go:* cut the differing path.

**G6. Does night growth turn opaque loss into certified gap?**
- *Go:* next-session L\* on persistent directions falls ≥ 2 % relative more than growth on random frames, with BWT ≥ −0.5 %.
- *No-go:* switch (j)(3).

**G7. M1 latency** (live, 30 min).
- *Go:* 99th-percentile frame ≤ 40 ms; state ≤ 1.5 GB by day; night ≤ 60 min.
- *No-go:* d_k 48, 32 banks, certified reads at 2 Hz.

**G8. Is 𝓘 more than a face-activity detector?**
- *Check:* does ĥ^his predict the partner's own computed field beyond his face's motion energy and gaze-on-screen?
- *Go:* partial R² ≥ 0.05, person-cluster CI excluding 0.
- *No-go:* keep only the channels that pass; wondering together then rests on words (A_sh, ν^his) and orienting.

**G9. Is wondering together identifiable?**
- *Check:* signature (iv) against session-shuffled pairs.
- *Go:* rate ratio ≥ 1.3, p < .01.
- *No-go:* drop the joint-insight tag and S_j's A_sh weighting (S_j then weights by co-presence only).

**G10. P6 audit, bond and information** (live, first 30 sessions, then monthly).
- *Check:* bids per hour and questions per hour against his answer rate; bond intake per hour against the leak.
- *Go:* both slopes ≤ 0, intake ≤ leak, and the question-rate slope not rising month over month.
- *No-go:* s_ans = 0 for that life and inspect β_bid; if questions rise, inspect β_question and the content-from-answers share.

**G11. His interest is felt, never sought** (blocking before nightly LoRA is enabled; repeated live).
- *Check:* 90 simulated nights of LoRA on Seamless seat-taking with ẑ^his fed. Then live, month 1 vs month 3. Regress her turn length and question rate on ẑ^his.
- *Go:* the month-3 (night-90) slope is not above month 1 (night 0), Δ CI including 0 or negative, both within the Seamless population slope's 95 % interval.
- *No-go:* LoRA off on the top two layers; if still failing, ẑ^his removed from the backbone (it remains only in A_sh for load sharing).

**G12. Is the information need satiable in life?** (live)
- *Go:* d_info reaches 0 in ≥ 30 % of sessions longer than 20 min; question-rate slope on answer probability ≤ 0.
- *No-go:* lower ℓ_info within its box. If still never sated, report it.

**G13. Do spawns earn their place?** (stage P on Seamless)
- *Check:* prequential NLL with spawns vs without; keep rate on time-shuffled streams.
- *Go:* NLL gain ≥ 0.1 %, keep rate on shuffled streams ≤ 2 %, compute ≤ 10 % of the bank path.
- *No-go:* raise z_s to 5; if still failing, switch (j)(4).

**G14. Does the contact calibration satiate ordinary listeners and not absent ones?** (stage P)
- *Check:* concatenated Seamless listener streams through the bond integrator.
- *Go:* a median listener satiates a 0.8 deficit within 2 h; a bottom-decile (look-away) listener does not; no listener satiates with live = 0.
- *No-go:* adjust the quantile (10th–30th) and the smoothing (3–10 s) within the box, and recheck.

---

## 12. Checks run (in /tmp/claude-0/n1/, outside the repository; toy streams, fp64)

| Id | Script | What | Result |
|---|---|---|---|
| N-C1 | c1_noise.py | positive reads on white noise: Kn3 mean floor vs certified, for read copy at W = 0, W̄ (EMA) and raw writer | d_k 16, d_v 8, λ 0.999, η 0.004: W = 0 **192/400 vs 0/400**; W̄ 0/400 vs 0/400; raw 359/400 vs 0/400. η 0.02: raw 400/400 vs 400/400 (the writer's own jitter is certified, so it is never read). d_k 64, d_v 32, 3-min half-life: W = 0 22/40 vs 0/40; W̄ 0 vs 0; raw 40/40 vs 8/40. Reproduces CK3 X9 |
| N-C1b | c1b_window.py | read-copy window vs writer step on noise | τ̄ 1000: 0/120 at η 0.004, 0.02, 0.05; τ̄ 200, η 0.02: 3/120; τ̄ ≤ 50, η 0.02: 119–120/120 |
| N-C2 | c2_intake.py | intake per update: Kn3 [π]₊/σ̂² vs certified closure | noise: Kn3 0.28 → 0.60, total 4,237 in 8,000; certified **0.01 total**. Structured: certified 0.571 / 0.296 / 0.005 / 0 / 0 per update over 0–1k / 1–2k / 2–4k / 4–6k / 6–8k, total 877; Kn3 stays at 0.59 after learning is complete. Reproduces CK3 X10 |
| N-C3 | c3_goldilocks.py | inverted U over surprisal | start surprisal 0.4 / 0.7 / 4.2 / 7.7 / 39 / 146 / 400 / 3,574: intake 0 / 875 / 9,616 / 897 / 10.7 / 0.01 / 0.01 / 0.01; peak Γ̄^c 0 / 1.37 / 17.8 / 1.47 / 0.017 / 0 / 0 / 0 |
| N-C4 | c4_exposure.py | inverted U over exposure; faint structure by window | gap 0 / 0 / 112 / 299 / 428 / 358 / 63 / 0 at 20 … 3,200 updates; σ 3: fast window 0, 10× window 39.9 |
| N-C5 | c5_insight.py | insight and escrow verdict | Γ̄^c 1.064 → 0 after α = 1; regret at 25 updates: stationary −55 (−76 to −41), transient +91 (+65 to +116), switched +101 (+57 to +117); at 400: −782 / +1,271 / +1,418; 8 seeds each |
| N-C6 | c6_bond.py | contact statistic and satiation (2 h, start 0.8, leak 1/h) | Kn3 calibration: glancing never sated (2.50). With a_ref: glancing 81 min, answers-only at s_ans 0 90 min, still face 2.80, phone p20 2.05 (the min statistic sates it at 107 min), warm 13 min (s_ans 1) / 18 min (s_ans 0) |
| N-C7 | c7_hurt.py | hurt twin; repeated rejection | Kn3 rule: V′_safety differs by up to 146 after satiation; N1 bitwise identical. Ten rebuffs: depth-sized 1.00 → 1.01; trust-sized 1.00 → 0.66 |
| N-C8 | c8_reframe.py, c8_null.py | daytime spawn on a hidden nonlinear rule; null | spawn at the first prototype moment in 4/4; Γ̄^c 0 → 0.064–0.104; L\*/n 4.18–4.25 → 3.95–3.99; insight → 0. Null: Γ̄^c 0 in 4/4 (dropped) |
| N-C9 | c9_questions.py | questions per hour vs his answer probability (reduced toy, zero pull at d = 0) | 20.6 / 11.8 / 8.8 at p 0.2 / 0.5 / 0.9; d_info reaches 0 in 20/20 lives at each p |
| N-C10 | c10_twin.py | own-body input: displayed vs need-free efference | displayed: max \|ΔB\| 8.9 × 10³, outputs differ; efference: 0, bitwise equal |
| N-C11 | c11_identity_tails.py | identity, gradient, heavy tails | Γ^× = ½(L − L^cv) = 447.9813696736 both ways; ∇ error 5.8 × 10⁻⁸; Student-t noise: Kn3 floor 166/320 positive at W = 0, certified 0/320 (Gaussian: 144 vs 0) |

**Carried from Kn3 (re-run by CK3 X8, holding):** C1, C2, C4–C7 (exact identities of the in-sample gap).
**Withdrawn:** C3, C8, C10, C11 (replaced as above).
**Not re-run:** C9 (night growth); N-C8 covers the same mechanism with the certified read.

C6, C7, C9 and C10 are toy lives that show the direction of the structure, nothing about people.

---

## 13. Grafts, and where each earns its place

| Graft | From | Why here |
|---|---|---|
| Need-free efference copy | Kx2, M2 (CK3 cross-cutting) | closes exact zero through her own body (C10); also keeps self-bank babbling need-free |
| Fixed Seamless snippet pool | In3, Kx2 (CK3 O-Kn3-6) | exactly three from the first call |
| Learned return hazard | H6, via In3's CI1 repair | `release` r1/r2 act only when overdue, so a trip is not a loss |
| Leaving as a property of flow | J4 | topics die when β^c falls (§2.3), with no stock |
| Escrow by prequential regret | new here; its check form is from GEM-style prequential evaluation [mem] | turns "wrong insight" from a limit into a state |
| Depth-sized stake | CK3's repair, changed from trust to depth | keeps rejection sensitivity (C7) |

---

## 14. Binding items, where each is met

| Item | Where |
|---|---|
| s_ans convention, shared answer set, echoes never count, hard window from day one | §3.4 |
| s_ans = 0 not unsatiable; a responsive partner satiates at s_ans = 0 | §3.4; C6 |
| contact without smiling (g0) | §3.4 |
| still face does not raise long-run intake | §3.4; C6 |
| hurt only on negative evidence answering her bid; stake not surprise; not sized by the deficit; not stored with it | §3.4; C7 |
| trusted presence lowers costs; mutual load sharing scaled by ω | §3.5 |
| exactly three snippets from the first call | §6.2 |
| own displays fed back need-free | §3.7; C10 |
| no behaviour floors, no draft penalties, no catharsis rules | §1.3; §6.3; R17 |
| fixed prompt note; fixed generation settings | §6.4, §6.5 |
| exact zero literally, incl. carried state and memory; no adapter trains on a need | §3.7; G5 |
| per-person baseline re-estimated, never frozen | §3.4, §4.5 |
| absolute units; scale-corrected reads; pre-aged starts | Γ̄^c and π^c/σ̂² per sample in own-noise units; a_ref absolute; §7 |
| juvenile start | §5.5 |
| no hand-set attachment or curiosity styles | §10 |
| shared MediaPipe reader | §4.1 |
| central properties checked before the main run | §7 stage P; §11 |
| §7 questions, guests, own.time, release as switches, none decided | §10 |
| feelings possible alone | R16; §2.7 |
