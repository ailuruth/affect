# Critic CCEV1, round EV: mathematics and depth

Critic CCEV1, 2026-12-22. This review covers EV1–EV6 against op-round-EV/00-brief.md and follows every bullet of its Critique section. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch and label no default as chosen. I price training sets but rank none of them: the final set is the operator's. I propose no fixed text for Claude.

**Read:** the EV brief; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (the summary, the open list with its round-EU context notes, Report 146); CCEU1, CCEU2 and CCEU3; EV1–EV6 wherever they touch a count, a proposition, an interface, a primitive, a call into the shared module, or a price; EU2's §2.5 module text and EU1's §2.3 for the module comparison; the EU parents' displays through the block diff. training/data was not opened, and no data was opened.

**Private files** in /tmp/claude-0/CCEV1/. None of this is evidence.
- len.py, len2.py: CCEH1's script, byte-identical to CCEU1's copy (checked with `cmp`). I ran it over every display block of EV1–EV6 and EU1–EU6.
- art.py: CCEU1's glue scan (a thin space before a letter replaced by a space).
- blk.py: extracts display blocks. I diffed the EV blocks against their EU parents' blocks with labels stripped.
- sw.py, sw2.py: exact enumeration over every ancestor draw (N = 3 particles, two soft resamplings, three weighting steps) of EV3's estimator Ẑ with the carried mass, at α ∈ {0.5, 1}. They give E[Ẑ] and its gradient by central differences. They also give the mean of a stop-gradient estimator, which detaches the whole proposal q in the correction, and the same for log Ẑ (§3).
- Inline arithmetic: ψ(u)/u³ on (0, 2] and the constant 1/(2c_ψ) (§2); the token cost of `sg` on EV3's line (1) and of the forward-Euler share in J-ps·sm.

**Web:** one search. It confirmed that Ścibior and Wood (arXiv 2106.10314) state unbiased gradient estimates **for the marginal likelihood** when the forward estimator is unbiased. The precise scope matters for §3. Every other citation is from memory and is marked where it carries a claim.

---

## 0. Equation count first: longer or shorter

**Footing.** CCEH1's script, run unchanged over every display block, labels included; CCEB1's convention as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6. R is on each parent's footing: R sym. = weak + 20 and R wr. = weak + 103 (EQ6/ES3: EV2, EV3, EV5 B, EV6's record line, E and arm), or R wr. = R sym. + 79 (ER1/EN4: EV4, EV5 A and C, EV6's contingency line). The glue scan finds only the two places it found last round: v10's line (3) in EV1 (156 → 158) and EV5 C's (3·rp-n) (186 → 188). EV3 removed its own glue at the source, so for EV3 the binding and de-glued figures are now equal.

| Design (setting) | Lines (my run) | Weak / R sym. / R wr. (binding) | De-glued | EU parent, same footing | **Longer or shorter** | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **EV1** v10.7 + harness v21 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** (28 blocks) | 2,956 | EU1 2,954 | **same (0 %)**; blocks byte-identical to EU1's | 1 (shared with EV5) | 3 | no |
| **EV2** J-sm main | (1) 52, (2) 100, (3) 57 | **209 / 229 / 312** | same | EU4 209 / 229 / 312 | **same (0)**: b → η (1 for 1); a_t = e^{−Δt^f/τ} → 1 − Δt^f/τ (9 tokens for 9) | 0 | 4 | no |
| EV2 arm `sm.act = hardtanh` | (1·h) 62, (2) 100, (3) 57 | 219 / 239 / 322 | same | — | **+10 on main (+4.8 % / +4.4 % / +3.2 %)**; CCEU1's estimate was +7 | | | |
| EV2 **J-sm·𝒮** | (1·𝒮) 272, (2) 100, (3·n) 137 | 482 / 529 / 612 (displayed sum 509; weak with ĝ's 17-token form, as EU2 B) | same | new; J-sm +300 R wr.; **EU2 B 619 / 666 / 749: −137** | new join | | | |
| **EV3** main | (1) 176, (2) 93, (3) 123 | **392 / 412 / 495** | same | EU5 392 / 412 / 495 (de-glued 394 / 414 / 497) | **same on the binding script; −2 (−0.5 %) de-glued**: Δt_t → Δ_t (−2), W̄ⁿ₀ → W̄₀ (−2), noise inside the GRU (+2) | 0 | 4 | no |
| EV3 arm `ps.resample = ot` | (1·ot) 127, (2·ot) 169, (3) 123 | 419 / 439 / 522 | same | — | +27 on main | | | |
| EV3 **J-ps·sm** (tanh / hardtanh) | (1) 176, (2·sm) 141 / (2·smh) 150, (3) 123 | 440 / 460 / **543**; 449 / 469 / **552** | same | J-sm 312: +231 | new join | | | |
| **EV4** main | (1) 199, (2) 165, (3) 103 | — / **467 / 546** | same | EU6 409 / 488 | **longer, +58 (+14.2 % / +11.9 %)**, all in line (2) | 0 | 4 | no |
| EV4 arm `sg` | (1·sg) 218, (2·sg) 172, (3) 103 | 493 / 572 | same | — | +26 on main | | | |
| EV4 **J-cat-b** | (1·b) 357, (2) 165, (3) 103 | 625 / **704** | same | CCEU1's estimate ≈ 572 / 651; EU2 C 744 / 823: −119 | new join | | | |
| **EV5** A / B / C | (1·b) 219, (2·s) 123, (3·r) 120; (1·n) 365, (2) 167, (3·n) 114; (1·rp-𝒮) 352, (2·rp) 206, (3·rp-n) 186 | A 462 / 541; B 619 / 666 / 749; C 744 / 823 | C 746 / 825 | EU2, the same | **identical (0)**; nine blocks byte-identical | 1 (shared with EV1) | 3 | no |
| **EV6** record line / E / perm | 180 / 254 / 483; 180 / 457 / 519; 180 / 549 / 519 | 917 / 937 / 1,020; 1,156 / 1,176 / 1,259; 1,248 / 1,268 / 1,351 | same | EU3, the same | **identical (0)**; byte-identical | 0 | 2 | no |
| EV6 **J-ct-ag·h** | (1·ct-ag·h) 259, (2·ct-a·h) 150, (3·ct-ag) 237 | 646 / — / **725** | same | EU3's J-ct-ag 626 / 705 | **longer, +20 (+3.2 % / +2.8 %)** | | | |

**Verdicts on the count:**
- **None is out.** Every setting has three display lines, each one assignment. Every figure the brief asked me to recount reproduces to the token: EV1 2,954 / 2,956; EV2 312, 322, 612; EV3 495, 522, 543 / 552; EV4 546 (+58), 704, 572; EV5 identical to EU2; EV6 identical to EU3, and J-ct-ag·h 725.
- **Shorter:** none on the binding script. EV3 is −2 de-glued.
- **Same:** EV1, EV2 main, EV3 main (binding), EV5, EV6's record line.
- **Longer:** EV4 (+58, buying Propositions 1–4) and EV6's contingency line (+20, buying Proposition C-ct at every cell).
- The new joins are all well under the record's longer lines. J-sm·𝒮 (612) is the shortest need-keyed operation in the record, 137 tokens under J-vp-n.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **EV1/EV5: one body law, one need port as one object** | **✗ still two texts, and two hosts call a retired signature.** The two files disagree on the file layout, on `step` against `composed`, on where `run_ref` lives, on the normaliser's home and on which text wins. EV2 and EV4 call `step(x, gap, D_clock, …)`. Under EV1's text that call silently passes D_clock as D_flow and `held` or D_flow as dt; under EV5's it raises. The identity test cannot catch either. EV5's `coef` also re-associates B (S-1, serious, 0 tokens) | §1, §5 |
| **EV1: lattice for every state kind** | ✓ one rule per kind; acts-refused families hold {source}; the joins J-sm·𝒮 and J-cat-b are acts-refused, so they pass | §1 |
| **EV5: independent runner** | ✓ in EV5's text: `tests/body_ref.py`, import-isolated, plain mul-then-add; forward bit for bit, backward to O-3's tolerance; `body.display_ref` in fp64. **✗ in EV1's text** (`run_ref` is a method that calls the module's own `apply`) | §5 |
| **EV2: the relabelled main setting** | ✓ R1 (one resting point) kept and right | §2 |
| **EV2: contraction bound √(8.39·τ/D)** | ✓ Lemma R2, Jensen on the concave F(u) = 4tanh²(√u/2), and c_ψ = ψ(2)/8 = 0.0596 (ψ(u)/u³ decreases from 1/12 to 0.0596 on (0, 2]); the 1/u² telescoping is right; 1/(2c_ψ) = 8.389; 0.483 / 0.099 / 0.037 at one hour / day / week; the horizon remainders √(10.49/n_cap) are 0.143 and 0.051 | §2 |
| **EV2: the hard-tanh arm's convex resting set; non-increasing distance over an absence** | ✓ Fix(T_∅) is closed, convex and non-empty; Fejér monotone at floor 0. Precision: convergence within one capped absence is not claimed (it holds as n → ∞) (EV2-m1) | §2 |
| **EV2: projection under one activation pattern** | ✓ on the region T is affine with ‖M‖ ≤ 1. Mv = v implies Mᵀv = v, so ker(I − M) ⟂ range(I − M), and the averaged step (h ≤ 0.8 < 1) contracts the range part while staying in the ball, so the limit is P_F z₀. h < 1 is load-bearing (at h = 1 an eigenvalue −1 would oscillate) | §2 |
| **EV2: the clock-time flow at 0 tokens** | ✓ 9 tokens for 9; slow directions advance the clock's flow to first order; τ_lo raised to 0.125 s keeps a_t ≥ 0.2 on every frame and substep | §2 |
| **EV3: log-mass in L_G; FIVO for any α** | ✓ E[M_t \| past] = 1; M_t ≤ 1/α; Ẑ_T unbiased at every α. **My enumeration gives E[Ẑ] = 0.719665 at α = 1 and at α = 0.5, identical to 10⁻¹⁵** | §3 |
| **EV3: the exact cell** | ✓ β_r = 1 (softplus(b_r) = d_r), ω ≡ 1, c = ∞, n_t ≡ 1. ω ≡ 1 is a limit point of the parametrisation (softplus > 0), so the cell is a flag that bypasses r_ω, not a parameter value (EV3-m3) | §3 |
| **EV3: collapse bars** | ✓ T1's example now fails two bars (ESS/N ≈ 0.06 < 0.1; one distinct ancestor above 1/(4N)); 16·0.531 ≈ 8.5 copies at 1.89/N each | §3 |
| **EV3: bounded noise** | ✓ P-B: the GRU's output is (1 − u)⊙n + u⊙h with n = tanh, so the box is invariant whatever the input; P-C likewise inside tanh | §3 |
| **EV3: does Ścibior and Wood's correction carry over to soft resampling?** | **Yes, for ∇E[Ẑ] at every α, if the whole proposal q is stop-gradiented in the correction** (exact enumeration matches the true gradient to 8 digits at α = 0.5 and 1, with a one-line proof). **Not for ∇E[log Ẑ] = −∇E[L_G], at any α, including SW's own α = 1** (EV3-m1, a correction to its "unchecked form" label) | §3 |
| **EV3: J-ps·sm** | ✗ written on EU4's exponential share a_t = e^{−Δ^f/τ} with τ_lo = 0.1 s, not EV2's forward-Euler share, although it claims EV2's schedule (EV3-m2, 0 tokens) | §3 |
| **EV4: Propositions 1–3** | ✓ every slot is held or exactly zero. At π = 1, ñ ≥ min(n, n₀) ≥ n_min, so no population slot leaves 𝓑. A newborn equals exactly its first write. Late lag-writes into a dead slot land on ñ = 0 and are cleared on the same frame | §4 |
| **EV4: the one-frame likelihood-ratio birth** | ✓ q_{k*} ≥ n_min/w ⇔ s_{k*} − log Σ_𝓑 e^{s} ≥ logit(n_min/w); at w = 1 the threshold is 0. **A frame with w < n_min can open nothing** (label, EV4-m1) | §4 |
| **EV4: hysteresis without stored state** | ✓ the state is n itself; a slot is born at ≥ n_min and dies below n_die; the lifetime bound is right | §4 |
| **EV4: the `sg` arm's non-expansive Jacobian** | ✓ with sg on n, U/n, N and log n in MLP_r, and p state-free, ∂Ξ_t/∂Ξ_{t−1} = diag(c ⊙ ρ) | §4 |
| **EV4: the equal-state cell against EH2** | ✓ 813·307 = 249,591 (+0.10 %); 415,503 → K = 511 (415,443, −0.01 %) | §4 |
| **EV6: the χ• clause in Proposition C** | ✓ restored verbatim; the measurability induction now cites it; the guard has a negative control | §6 |
| **EV6: J-ct-ag·h centred at every (pull, floor) cell** | ✓ the tie makes the relaxation target equal in the draw and ghost rows at both pulls, and a^C reads h^{χ•} (his rows, his columns, non-his Λᵀ columns zeroed), so it is 𝒢-measurable. D_t = a^C D_{t−1} + m(b^ε − b^{ε′})y is centred | §6 |
| **EV6: the Schur null with its ridge** | ✓ PSD at every λ_T (a Schur complement of a PSD matrix plus ridge); her columns born at 0; his-key coefficients equal the joint partial ones at λ_T = 0 (FWL) and within O(λ_T/λ_min) otherwise; EV6's check is linear in λ | §6 |

---

## 1. EV1: code base v10.7 and harness v21

### Strongest form
v10.7 keeps v10's twelve settings byte-identical (2,954, de-glued 2,956 printed beside). It closes CCEU2's sixteen items with interfaces only. The per-kind lattice is the right mathematical object: a down-set of classes per state kind instead of one lattice read literally on states that no act reads. Every new-field state (z, (Z, ℓ), Ξ and its mask, the two body joins) now passes `guard.leaf_pure_acts_refused`, and a synthetic {source, realised} element in an act family still raises. The shared-primitive registry (one file, one owner, identity tests, a lint) is the right shape for "one law".

### Serious objection (shared with EV5; it sits in §5)

### Minor objections
- **EV1-m1. The precedence rule points both ways.** EV1 says EV5's text becomes the record "provided it meets BL-1 to BL-8". EV5 retires `step` (BL-1 names it), puts `run_ref` outside the module (BL-3 puts it in), and homes `nrm` in the body file (BL-6 says `num/nrm.py`). So by EV1's rule EV5's text is not the record, while by EV5's rule it is. *Repair:* part of S-1's repair (§5): the owner's file governs unconditionally, and BL-1 to BL-8 are restated in the owner's names.
- **EV1-m2. The lattice row for a body inside an act family is not written.** J-allo-a's ring is listed, but A's body b is moved by both seats' frames, including her rendered frames when acts are on. *Repair (label):* a row "a body in an act family: {source} under certificate (a), as ET2 filed it". This is CCEV2's to confirm in the guard.
- **EV1-m3. The planning adder for J-ps·sm (≈ EU5 lean) understates it.** EV3's own estimate is ≈ 3.3 beside the lean, plus N × EV2's substeps on gaps. *Repair:* carry EV3's figure.

### Expressivity, special cases, originality
Unchanged from v10.6. v10.7 adds no operation. Its depth is in the registry and the per-kind lattice (Denning's lattice model, from memory). Everything new this round lives in the hosted families.

---

## 2. EV2: the slow-manifold state run-ready (J-sm), the hard-tanh arm, J-sm·𝒮

### Strongest form
EV2 turns CCEU1's negative finding into the round's best theorem. Under the main setting, **no two pasts stay more than √(8.39·τ_hi/D) apart after D seconds of flow, whatever the inputs** (Lemma R2 and Proposition F). This is a uniform algebraic forgetting modulus for a trained, bounded, non-expansive recurrent state. It sits between the uniform contraction of Miller and Hardt's stable models (exponential, so truncatable at a log window; from memory) and no fading at all. I re-derived every step:
- (i) The scalar bound |tanh(x + d) − tanh x| ≤ 2tanh(|d|/2). The maximum is at x = −d/2.
- (ii) F(u) = 4tanh²(√u/2) is concave: F′ = tanh(s)sech²(s)/s decreases. So Jensen gives Σ_i F(d_i²) ≤ N·F(Σd_i²/N) ≤ N·F(‖Δz‖²), and ‖Ṽ‖ ≤ √N closes the bound.
- (iii) ψ(u) = u − 2tanh(u/2) ≥ c_ψu³ with c_ψ = ψ(2)/8 = 0.0596, since ψ(u)/u³ falls monotonically from 1/12 = 0.0833 to 0.0596 on (0, 2].
- (iv) u_{k+1}^{−2} ≥ u_k^{−2} + 2c_ψh, because h c_ψ u² ≤ 0.8·0.0596·4 < 1.
- (v) Θ = ΣΔt^f/τ_k ≥ D/τ_hi.

The figures follow: 0.483 / 0.099 / 0.037 after one hour / day / week, and at the horizon √(10.49/n_cap) = 0.143 (n_cap 512) and 0.051 (4,096).

The arm is now honest. H1 gives a convex resting set and Fejér monotonicity. H2 gives the exact projection, which I checked: ‖M‖ ≤ 1 gives Mv = v ⇒ Mᵀv = v, hence the orthogonal splitting, and the averaged step at h < 1 is the identity on the kernel and contracts on the range. H3 gives the precise non-genericity: Ũ and Ṽ must share a top singular pair at the bound, which is measure zero. So the arm's real difference from main is not the generic resting set but **the absence of a ceiling**, which EV2 says itself.

The forward-Euler share costs 9 tokens for 9 and advances slow directions by the clock's time at any h ≤ 0.8. The kernel fits (≤ 16 KB shared memory per block; Ũ and Ṽ read through L2). J-sm·𝒮 is the record's shortest need-keyed operation (612, −137 on J-vp-n). Its U2 nesting at W_d ≡ 0 is bit-exact because z and b are need-blind.

### Serious objection
None. The J-sm·𝒮 call into the module is part of S-1 (§5).

### Minor objections
- **EV2-m1. H1's "converge to a point of Fix(T_∅)" is asymptotic.** One absence runs n ≤ n_cap substeps. What holds within a capped absence is Fejér monotonicity (the distance to every resting point does not increase), not arrival. *Repair (label, 0 tokens):* "within one absence: never farther from any resting point; convergence as the absent flow continues (beyond H, not advanced)". §1.3's table cell should read the same.
- **EV2-m2. F and F1 are stated at floor 0 and with a common schedule.** With r_min > 0 the floored step is a c_f-contraction (stated), so F's bound still holds, multiplied by c_f^k. *Repair:* one clause, "and with any floor, at least as tight".
- **EV2-m3. The single-moment number (one frame moves z by ≤ 2h ≤ 1.6) is nearly vacuous on a ball of diameter 2.** It is the right bound for τ_lo = 0.125 s, but it says that one frame can cross most of the state. *Repair (label):* print it as "≤ 2·0.1/τ_t; at the learned τ distribution, `sm.step_size_q99`", so the reader sees the learned figure beside the worst case.
- **EV2-m4. The depth consequence of F should be stated where Principle-level persistence is claimed.** Under main, the state cannot hold any difference between two lives above 0.05 of its radius for longer than about 8.39·τ_hi/0.05² ≈ 3.9 days of flow (in session, or under "moves"). Across weeks of living together, only the read's gain and the inputs' noise decide what survives. Persistence of a relationship's trace beyond days is then carried by the arm, by "only fades", or by another family. *Repair (label, 0 tokens):* beside `own.time` and A6: "under `sm.act = tanh`, any trace of an earlier stretch of life is at most √(8.39 τ_hi/D) of the radius after D seconds of flow". This is a fact about expressivity, not a switch.

### Expressivity, special cases, originality
- J-sm is an R-dimensional leaky recurrent network whose transition is a spectrally normalised one-hidden-layer MLP (EV2 says so).
- Against SSMs (S4, Mamba), it is nonlinear and not a scan. Against gated cells, its gate τ reads only the inputs, which is what keeps P2.
- Proposition F also places it in the echo-state and fading-memory tradition (Jaeger 2001; Boyd and Chua 1985; from memory) with an explicit, input-uniform algebraic modulus. I know of no trained recurrent operation in the record, or in the literature I recall, with this exact modulus.
- The hard-tanh arm with H2 is a learned, input-switched linear-attractor model in the sense of Mastrogiuseppe and Ostojic (from memory), exact on one activation pattern.
- J-sm·𝒮 nests J-sm (W_d ≡ 0). It is a special case of no earlier line.

---

## 3. EV3: the particle state, final

### Strongest form
The carried mass is right, and it now makes −L_G the FIVO objective at every α ∈ (0, 1] at the exact cell:
- E[M_t | past] = Σ_j q_j W_j/q_j = 1, and M_t ∈ (0, 1/α].
- My exact enumeration of every ancestor draw gives E[Ẑ] = 0.7196652 at α = 1 and at α = 0.5, equal to 15 digits.

P-B (the box is invariant because the noise enters the GRU) is a clean, cheap bound, and it does not disturb P-A, since the fully adapted order needs no transition density. The collapse bars now fail on T1's example. The two what-if routes are withdrawn at the source with `guard.ps_input_provenance`. C6 (a mixture head at equal state) makes the claim falsifiable on the one property that is specific (resolution by reweighting without travel).

### Serious objection
None.

### Minor objections
- **EV3-m1. Ścibior and Wood's correction carries over to soft resampling, and its true scope is narrower than "the sg arm".**
  - *Finding (private enumeration and a short proof):* the soft-resampling estimator is unbiased for **any fixed** resampling law with full support. With q̄ held at its current value, Z(θ) = E_{A∼q̄}[Ẑ(θ; q̄)] for every θ, so ∇Z = E_{q̄}[∇_θ Ẑ(θ; q̄)].
  - Writing the correction as W_{A}/(N·sg(q_A)), with the whole q path detached, therefore gives an unbiased gradient of E[Ẑ] at every α. At α = 1 this is exactly SW's w/sg(w).
  - Enumeration: true gradient against estimator mean −0.0875631 / −0.0875631, 0.2305038 / 0.2305038, −0.0321160 / −0.0321160 at both α.
  - A naive variant that detaches q only at the current step but lets it follow the moved particles is biased (0.2666 against 0.2305).
  - **For log Ẑ, which is what L_G optimises, the same estimator is biased at every α, including α = 1** (0.5151 against 0.3782 at α = 1). That fits SW's stated scope, "unbiased gradient estimates for the marginal likelihood".
  - *Repair:*
    - (a) Display the arm as sg on the proposal in line (1): ℓ = log softmax(λ^{A} − ρ·log sg(αe^{λ^A} + (1 − α)/N)). That is **+2 tokens on the script** (178), and the same detach goes on `log q` inside L_G's mass term (0 display tokens).
    - (b) Replace the label "unchecked form at α = 0.5" with: "the `sg` arm's gradient is unbiased for the expected likelihood estimate at every α at the exact cell; for −L_G (its log) it is biased at every α, as FIVO's own gradient is".
    - (c) Add an exact-enumeration test to phase 0b, `ps.sg_grad_unbiased`: N = 3, two resamplings, with a negative control that detaches q at the current step only.
- **EV3-m2. J-ps·sm is written on EU4's step, not EV2's.** (2·sm) and (2·smh) use a_t = e^{−Δ^f_t/τ_t} with τ ∈ [0.1, 100] s, yet the where-list runs "EV2's substep schedule and flow-time fraction". With the exponential share, the absence advances only 63–79 % of the flow time again (CCEU1's EU4-m1). With EV2's 1 − h at τ_lo = 0.1 s, a can reach 0 on a real frame. *Repair (0 tokens on the script, checked: 141 and 150 unchanged):* a_t = 1 − Δ^f_t/τ_t and τ_lo = 0.125 s, as EV2's lines. The nesting `nest.psm_jsm` should then read "EV2's J-sm" (with e for ξ).
- **EV3-m3. The exact cell is a flag, not a parameter value.** ω = e^{−Δ softplus(r_ω)} < 1 for every finite r_ω, and r_ω is clamped below by r_min. *Repair (wording):* "ω ≡ 1 by `ps.exact_cell`, which bypasses the fade", as β_r = 1 is reached by its own flag.
- **EV3-m4. P-C (iii) should cite EV2's H3 and F.** Under hardtanh, distinct particles settle at distinct points of the resting set only where that set is a flat (non-generic, H3). Under tanh with ε = 0 on substeps, every pair of particles obeys F, so **the cloud's spread after an absence of flow D is at most √(8.39 τ_∅/D)**: a number for the label CCEU3 asked for. *Repair (labels, 0 tokens):* both sentences beside P-C (iii).

### Expressivity, special cases, literature
- At N = 1 it is a stochastic GRU. With β ≡ 0 it is an ensemble. With ρ ≡ 0 it is SIS. (2·sm) at N = 1 with noise off is J-sm.
- What is specific to it, after C6, is resolution by reweighting and re-identification after a gap.
- Literature as filed (Gordon et al.; Maddison et al.; Le et al.; Naesseth et al.; Karkus et al.; Ma et al.; Corenflos et al.). The carry-over above is, to my knowledge, the generalisation the record needed. It is a one-line consequence of the unbiasedness of resampling at a fixed proposal, not a new method.

---

## 4. EV4: the unnamed categories, final, with J-cat-b

### Strongest form
Line (2)'s mask c makes the category set exact. I re-derived each proposition:
- **(1) Two kinds of slot.** Every slot is held (n ≥ n_die) or exactly zero. A slot outside 𝓑 ∪ {k*} gets q = 0, and lag-writes reach only Y while its ñ is 0, so c clears it on the same frame.
- **(2) No rebirth on an inherited slot.** At π = 1, ñ_k = ρn + (1 − ρ)n₀ + wq ≥ min(n, n₀) ≥ n_min, since the floor only enters ρ. No population slot leaves 𝓑 at any floor, keep level, gap or drain.
- **(3) No remnant.** k* requires a zero row and an empty ring column (kept placements only), so a newborn is exactly w q (1, e, 0), and no owed outcome of a dead category reaches it.
- **(4) Hysteresis.** It is held in n itself, with no extra stored state.
- **(5) The `sg` Jacobian.** Under `sg` it is diag(c ⊙ ρ): non-expansive.

The birth is now the likelihood-ratio decision EU6 described, at one frame: logit(n_min/w), 0 at w = 1. The EH2 cell is specified to the shape, and its arithmetic is right (K_eq 307 or 511). J-cat-b places the body's level, not its lack, into what makes two moments the same kind, with no port into placement. Its count (704) is 119 under EU2 C.

### Serious objection
None. J-cat-b's call into the module is part of S-1 (§5).

### Minor objections
- **EV4-m1. Low-presence frames cannot open a category.** Births need w·q_{k*} ≥ n_min, and q_{k*} ≤ 1, so any frame with w < n_min (0.5) opens nothing, however novel it is. This depends on presence × keep(n), not on the data. *Repair (label, 0 tokens):* "a frame whose write weight is below n_min opens no category"; print `cat.birth_blocked_by_w` (the share of frames with w < n_min and q_{k*} ≥ ½).
- **EV4-m2. The birth decision is not differentiable.** c is piecewise constant, so α's learned term gets gradient only through q's soft share in the read and in held writes, never through "a category was born". This is a fact of the form, and EV4's prints (`cat.birth_q`, `cat.unwritten_free_mass`) already show its effect. *Repair (label):* beside `cause_birth = learned`: "α is learned through the placement's forecast value; the threshold decision itself passes no gradient".
- **EV4-m3. The main-path gain bound in Prop. 5 grows as 1/n_die = 10 (EU6's was 2).** The repair (`cat.gain_bound` by age, the gradient rule into `sg`) is already in place. *Repair (label):* note that the hysteresis repair raised the worst-case young-category gain fivefold.
- **EV4-m4. "Lowest index" makes k* break permutation equivariance.** The read is invariant, but the slot index (Hungarian-matched for evaluation) is not. *Repair:* none needed beyond EV4's own "a matched index, not an identity" label.

### Expressivity, special cases, literature
- With births off, U frozen, ρ = 1 and κ₀ = 0, it is normalised linear attention over fixed keys (as EV4 states).
- It is a near, not exact, special case of EH2: equal to EH2's bin-0, erase-filing line with shared isotropic precision, up to the merged free slot. It differs in the birth form, in fixed-lag outcomes and in clearing at death.
- It is closest to DNC allocation and DP-means (from memory). What is new is allocation by a one-frame likelihood ratio with stateless hysteresis and a clearing rule that proves "no remnant".
- J-cat-b nests main (L-b).

---

## 5. EV5: the need family frozen on the code of record

### Strongest form
EV5 does exactly what CCEU1 asked: no display changes (nine blocks byte-identical), and every repair is code, a test or a label. Its module (`engine/body/law.py`) closes every row of last round's conflict. It has a truly independent runner (`tests/body_ref.py`, import-isolated, plain mul-then-add, forward bit for bit) and an fp64 display reference that checks the code against the display for the first time. U3 is restated per setting with the body's rate parameters placed. There is one `max_delay` per setting, and C's is "to the life's end", which is the only honest bound for a replay store.

### Serious objection (S-1, shared by EV1 and EV5; call sites in EV2 and EV4)
**"One body law as one code object" is again two texts, and the joins call a signature that neither text keeps.** The identity test cannot see either defect.
1. **Two texts.**
   - Layout: EV1 has body/law.py, need/port.py and num/nrm.py; EV5 has one file, engine/body/law.py.
   - Method: EV1 makes `step(x, gap, D_flow, dt)` primary with `composed` as its alias; EV5 makes `composed` primary, and `step` raises.
   - DeadZone forward: EV1 uses `clamp_min(0)`; EV5 uses `clamp_min(0) + 0.`.
   - `run_ref`: EV1 makes it a method that calls the module's `apply`, so it is not independent; EV5 puts it in tests.
   - Normaliser: EV1 has `num.nrm`; EV5 has `need.nrm`.
   - Each file's source scan fails the other's layout: EV5's scan rejects a `NeedPort` defined outside engine/body/law.py, and EV1's test checks `need.port.NeedPort`.
   - Each file names a winner that the other's rule excludes (EV1-m1).
2. **A silent bit change.** EV5's `coef` computes B as `(1 - a) * (i / (i + l))`. EU2's and EV1's text computes `(1 - a) * i / (i + l)`. These are different roundings, so EV5's "none of these choices changes a forward value" and the bit-for-bit nestings against EU2 and ET2 (`nest.bodylaw_et2`) fail in the last bit.
3. **Legacy call sites.**
   - EV2's J-sm·𝒮 code calls `body.step(gh, gap, D_clock, D_flow)` and `port.key(...)`.
   - EV4's J-cat-b calls `W.body.step(x, gap, D_clock, rows.body_held(u))`, the EU2 signature that CCEU1's repair retired.
   - Under EV5's text both raise, which is safe.
   - Under EV1's text EV2's call runs with D_flow := D_clock and dt := D_flow. EV4's call runs with D_flow := D_clock, so the body moves under "only fades" and per-variable `held` is lost, and with dt := held, so a real frame of 0 s or 1 s. Both are silent wrong values.
   - `body.module_of_record` passes in every case, because the class is the same object.

*Repair (0 display tokens):*
- (a) **The owner's file governs unconditionally.** engine/body/law.py, EV5's text, holds BodyLaw, DeadZone, NeedPort, nrm and derange. EV1's §2.3 becomes a pointer, and BL-1 to BL-8 are restated in the owner's names: `composed` primary, `step` an alias that raises, `need.nrm`, and `run_ref` in tests.
- (b) **Keyword-only durations:** `composed(x, gap, *, D_flow, dt=0.1)` and `NeedPort.forward(base, dn, *, perm=None)`, so that any positional legacy call raises.
- (c) A lint, `body.call_sites`, as an AST scan: every call into the module names D_flow by keyword and obtains it from `W.own_time`.
- (d) Restore EU2's association in `coef`, or else declare the change and hold `nest.bodylaw_et2` to tolerance.
- (e) EV2's and EV4's code lines rewritten as `body.composed(x, gap, D_flow=W.own_time.flow(inp))` and `port(base, dn)`.

### Minor objections
- **EV5-m1. The independent runner tests only the scan given (A, B).** (A, B) come from the module's own `coef`. The law itself is checked only by `body.display_ref` at tolerance. That is adequate, but the wording "the trajectory is tested against an independent runner" over-claims. *Repair (wording):* "the scan bit for bit against an independent runner; the law to tolerance against an fp64 display reference".
- **EV5-m2. `display_ref` is written "from (1·b)'s text", but the gap composition (absence at x_∅, γ = 1, then the frame at γ = 0) is in the where-list, not in the display.** *Repair (wording):* "from the display and the where-list's folded frame".
- **EV5-m3. U2's "bit for bit" can fail on a signed zero in the base.** base + (+0) turns a −0.0 base element into +0.0, so after nrm the key and the twin can differ in a sign bit. The probability of an exact −0.0 in W_k ξ is negligible, but the claim is stated as exact. *Repair:* compute the twin as nrm(base + 0.0) as well, which is the same op on both paths.

### Expressivity, special cases
As EU2: A at β ≡ 0 is a one-minute causal attention; B at W_d ≡ 0 is J-vp; C at W ≡ 0 is the need-free twin. EV5 says rightly that the freeze is engineering, not depth.

---

## 6. EV6: the acts line of record, frozen

### Strongest form
The record line, E and the perm arm are byte-identical to EU3. ES4's χ• clause is restored verbatim, and the measurability induction now cites it, with a guard and its negative control. J-ct-ag·h moves the contingency line's rate onto his own view, which lifts Proposition P (pull off only) to C-ct at every (pull, floor) cell for +20 tokens:
- the tie makes the relaxation target equal in the draw and ghost rows at both pulls;
- a^C reads only his rows and his columns, with the non-his Λᵀ columns zeroed, so it is 𝒢-measurable;
- the increment's draw-minus-ghost-mean is exchangeable-centred given (F⁺, 𝒢).

The Schur null with its ridge is PSD at every λ_T, holds her columns at 0, and equals the FWL partial at λ_T = 0. EV6's linear-in-λ check matches the first-order gap.

### Serious objection
None.

### Minor objections
- **EV6-m1. Notation.** (1·ct-ag·h) writes C₀ where the record line writes C̄₀ for the pull-dependent target. *Repair:* one where-list sentence stating that C₀ is the pull row's target (population point at pull on, 0 at pull off), so that C-ct's "at pull off the target is 0" reads off the display.
- **EV6-m2. `ctg.count_null_pull_on` should enumerate the floor too.** C-ct is claimed at every (pull, floor) cell. *Repair:* the test loops over the floor row as `et4.count_null_pull_on` does.

### Expressivity, special cases
J-ct-ag·h at `ctg.rate_view = her` is ET6's J-ct-ag bit for bit. The record line nests ET6's closed J-tc-a. Nothing new in expressivity: the gain is exactness at every cell.

---

## 7. Joins and special cases (each at most three equations)

- **J-sm·𝒮 (EV2, 612):** holds. It nests J-sm at W_d ≡ 0 bit for bit. With the hard-tanh arm it would be **J-sm·𝒮·h ≈ 622** (+10 on (1·𝒮), my estimate from (1·h)), which is the slow manifold with a possible held flat plus the need's gain.
- **J-ps·sm (EV3, 543 / 552):** holds after EV3-m2 (EV2's share, 0 tokens). Under tanh, with the absent flow noise-free, the cloud's spread obeys F (EV3-m4). Its N = 1, noise-off corner is EV2's J-sm.
- **J-cat-b (EV4, 704):** holds; it nests main through L-b.
- **J-sm·cat (proposed, bold; estimate):**
  - The form: categories placed over the slow state, e_t = MLP_e[Conv(x)_t; z_{t−1}].
  - Lines: (1) is the tuple (p_t, q_t) under R-S1; (2) is the tuple (z_t, Ξ_t), both writes; (3) is EV4's read with z_t added to Π's input.
  - Estimate: about 610 R sym. / 690 R wr. on EV4's footing (not counted).
  - What it adds: a category's identity would then depend on where her slow state sits, so two identical present seconds in different stretches of life can be filed apart, with no name and no new state rule beyond the two.
  - Proposition F caps how long that context lasts under tanh.
- **EV2's sg-on-q analogue for EV3 (EV3-m1):** an arm, not a join, at +2 tokens.
- **Special cases found this round:**
  - EV3 at N = 1 with J-ps·sm and noise off is EV2's J-sm.
  - EV4 with births off and U frozen is normalised linear attention, and it stays near EH2.
  - EV5 B at W_d ≡ 0 is J-vp, and EV2's J-sm·𝒮 at W_d ≡ 0 is J-sm.
  - EV6's J-ct-ag·h at `rate_view = her` is J-ct-ag.

---

## 8. Most promising and boldest

- **Most promising: EV2 (the slow manifold with J-sm·𝒮).**
  - It is the record's shortest trained state (312), and its join is the record's shortest need-keyed operation (612).
  - Every proposition I checked holds: R1, R2, F, F1, H1–H3, the Euler share.
  - Proposition F is the deepest new result of the round: a proved, input-uniform forgetting modulus. It says precisely what this state can and cannot carry across days.
  - Its only open item that touches a value is S-1's call site, a 0-token code fix.
- **Boldest: EV3 (the particle state).**
  - It is the only state in the record that is a distribution over whole joint hypotheses, now an exact FIVO cell at every α.
  - With EV3-m1 its stop-gradient arm has an unbiased gradient at every α for the likelihood estimate, by a one-line argument the record did not have.
  - C2 and C6 can refute it cleanly.

Noted beside the picks: EV4 is the most improved, with a provably exact category set. EV6 gains exactness at every cell on the contingency line.

---

## 9. For the home desktop (proposed, not decided; the final set is the operator's)

**Designs from rounds EA–EV:** EQ6 (in the shared base), the body (EU2/EV5 A), J-vp with its sham block (EU2/EV5 B), EV2 (J-sm, the arm and J-sm·𝒮), EV3 (the particle state), EV4 (the categories and J-cat-b).

**Shared base:** anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10**.

**Blocks (central, net of phase 0b; owners' figures on CCEU2's one κ footing):**
- body lean 13.7;
- J-vp 9.67 and V-N 1.86;
- EV2 J-sm block 25.65 (main 13.5 + V-SM 9.45 + arm cell 2.7) and the J-sm·𝒮 adder 19.55;
- EV3 lean 38.79 (with C6);
- EV4 main slot 21.1 and the J-cat-b adder 13.8.

Data-centre figures are A100-80G-class GPU-h. Home days on one 24-GB card are data-centre × κ / 24. All are planning priors, not measurements, and phase 0a's profile replaces every home figure.

| Proposal (not a ranking) | Blocks | Data-centre (central) | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|
| **Q1: base + body + EV2 with J-sm·𝒮** | 184.10 + 13.7 + 25.65 + 19.55 | **243.00** | **13.16 / 16.20 / 20.25** |
| **Q2: base + J-vp with V-N + EV3** | 184.10 + 9.67 + 1.86 + 38.79 | **234.42** | **12.70 / 15.63 / 19.54** |
| **Q3: base + body + EV4 with J-cat-b** | 184.10 + 13.7 + 21.1 + 13.8 | **232.70** | **12.60 / 15.51 / 19.39** |
| for scale: base + body + EV2 block (no join) | 184.10 + 13.7 + 25.65 | 223.45 | 12.10 / 14.90 / 18.62 |

**What each adds:**
- **Q1:** the body beside the shortest state, with the need's gain on it tested at equal state (V-N-sm, R = 40), and the arm's gate cell deciding nothing but printed.
- **Q2:** the two most different partner states, a delayed-write memory and a carried distribution, with C2 and C6 deciding whether the distribution adds anything.
- **Q3:** the body's level inside the categories, with L-b and C-N, and the EH2 equal-state cell.

**Prices only.** No cut order selects among these.

---

## 10. Slots for round EW (a deepening round)

**Six designers** (if EW starts before 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EW1 | deepens EV1 + EV5 | **v10.8 with the module of record settled (S-1):** one file, the owner's text, keyword-only durations, `body.call_sites`, EU2's association in `coef`; EV1-m1 to m3, EV5-m1 to m3; EV2–EV6 hosted as [P-EVn] at this recount |
| EW2 | deepens EV2 | **J-sm final:** EV2-m1 to m4 (Fejér wording, floor clause, the learned step print, F's expressivity label); J-sm·𝒮 and J-sm·𝒮·h counted, with the call fixed |
| EW3 | deepens EV3 | **The particle state final:** the sg-on-q arm displayed (+2) with `ps.sg_grad_unbiased`, scoped to E[Ẑ] (EV3-m1); J-ps·sm on EV2's share (m2); the exact-cell flag (m3); F's spread label (m4) |
| EW4 | deepens EV4 | **Categories frozen:** EV4-m1 to m4 labels and prints; J-cat-b with the call fixed; the EH2 cell frozen in a table |
| EW5 | deepens EV6 | **The acts line frozen, last pass:** EV6-m1, m2; the five-line contract table carried to v10.8 |
| EW6 | joins EV2 and EV4 | **J-sm·cat written and counted** (categories over the slow state), with its nesting (z ≡ 0 gives EV4 main) and F's bound on how long a slow context can separate two categories |

**Two designers and one critic** (if EW starts after 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EW1 | deepens EV1 + EV5 + EV6 | **v10.8 with the need family and the acts line frozen on it:** S-1's repair; EV1-m1 to m3, EV5-m1 to m3, EV6-m1, m2; every [P-EVn] filled at this recount; sets re-summed, none ranked |
| EW2 | deepens EV2 + EV3's join | **J-sm final with J-sm·𝒮 and J-ps·sm on one step module:** EV2-m1 to m4; EV3-m2 and m4; the sg-on-q arm recorded as [P-EV3]'s row (EV3-m1, +2) so the particle line is not lost without a slot |

The one critic covers mathematics, trainability and principles, as CCES1's two-designer version did. EV4's minor items are labels and prints that EW1's v10.8 can record in [P-EV4]'s row.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
