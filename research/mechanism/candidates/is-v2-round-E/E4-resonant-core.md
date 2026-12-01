# E4: the Resonant Core, third form. Score by the overlap of the modes' own futures, mix by exact rotations, retune down the same scores

Designer E4, IS-v2 round E, written 2026-12-01. Row E4 of round-E/00-brief.md. A full rewrite of D5 (round-D/D5-resonant-core.md), which stays as it is; B5 is its grandparent.

**What I read:**
- round-E/00-brief.md (binding); problem-internal-state-v2.md (every decision, to the last section); problem-internal-state.md; brief.md (Principles); constraints.md; round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; round-B/00-brief.md §3 item 3;
- candidates.md, rounds B, C and D with their shared findings; report.md report 26 (round D), report 25 (round C) by its candidates table, report 24 §5 (B5) and §7 (a)–(k);
- the parent D5 in full, and B5 where D5 points to it; critic-CD2.md and critic-CD3.md, the D5 sections and the cross-cutting findings, in full; critic-CD1.md's shared findings (X1–X6).

I opened no other round-E design file. pre-s7-fixes.md did not exist when I started; the §7(a) convention is taken word for word from 00-brief.md item 2.

**Marks.** [scratch] = a numpy/scipy check I ran for this file in my scratch directory under /tmp/claude-0/ (scripts c1_c2.py, c2b.py, c3.py, c4.py, c8.py, c9.py, c10.py; nothing in the repository); numbers are quoted where used. [mem] = from memory, not checked in the repository. Report 24 §7 (a)–(k) are switches here (§10); none is decided.

---

## Plain words first: what changed from D5

The instrument is the same: strings whose overtones carry content, tunings that drift, needs that only their own fork brings back in tune, moods as keys, memories as bells, his face read as the force her own body would need. What E4 changes:

1. **The operation is stated the way attention is.** CD3 found that D5's coherence c = 2√(γγ′)/(γ + γ′ − iΔω) is exactly the cosine similarity of the two modes' impulse responses. E4 builds on that: **score** two modes by how much their futures overlap, **mix** their content by an exact unitary rotation at that score, **retune** the modes down a sum of the same scores. Three further facts follow and are used: the score matrix is a normalised Gram matrix (Hermitian, positive semi-definite), so (i) the exchange can be written label-free as a coupling Hamiltonian (D5's generator flipped sign when two slots were relabelled; fixed), (ii) the repulsion that keeps strings apart becomes the log-determinant of the same Gram matrix, and (iii) roughness is a function of the same score. **Every term of the tuning energy is now a function of one matrix.**
2. **The long-run exchange is derived in closed form** (CD3 O1), and the energy uses it. Over a mode's ring time two modes exchange the fraction κ²|W|²Γ/(γ_b(Γ² + Δω²)) of energy, which at equal widths falls as |c|⁴, not |c| [scratch: discrete chain vs closed form within 0.5 %]. So a near-miss 1.7 line widths off is exchanged about 15× less than a coincidence over the ring time (D5's per-step figure was 2×). The tuning energy's kernel is this transfer, 𝒦 = |c|² Re c, so "the flow moves tunings toward the exchange the next steps will perform" is now a result over the ring time, not a definition.
3. **A failed figure in D5 corrected.** D5 assumed about 16 active partners per partial. With its own taper (|c| > 0.05) a Q = 32 course has a mean of 157 [scratch]. E4 raises the taper to |c| > 0.3, which the |c|⁴ law justifies (a pair at |c| = 0.3 transfers under 1 % of a coincident pair): mean 26, maximum 39 partners.
4. **No 766-round chain.** The exchange runs in **commuting layers**: an edge colouring of the active pairs with at most Δ + 1 colours (about 40–60 per course step instead of 766), recoloured with a hysteresis band and overflow layers so no active pair is ever skipped, order alternated every step so two steps form a symmetric product. Unitarity is exact; recolouring changes the product by O(g³) [scratch: ×8 per halving of the angle].
5. **"Needs only by descending the one energy" restated** (CD3): every block descends exactly the terms of the one energy it owns; needs own only their own block; the whole is a **cascade** (needs drive the ensemble, never the reverse), not a gradient flow. That asymmetry is what forbids imagined satiety, and it is now stated as such, with the bound on how fast a moving need can raise the ensemble's energy.
6. **New derived properties** that constrain the design: entrainment is strongest to a partner slightly **more regular** than she is (capture peaks at his line width ≈ 0.6 × hers) [scratch]; **want sharpens**: a strained need narrows the lines that ring with its tonic, so they ring longer and exchange more selectively [scratch]; **ring together, tune together**: averaged over seconds, the flow is driven by the co-occurrence of loudness, so strings that sound together come into consonance and keys store what has sounded together [scratch]; rest points, averaged over months, become temperament from lived co-occurrence.
7. **Mixed feelings.** Each slow course has its own key, coupled to the others by the same consonance: two courses in different keys is a mixed state ("glad for him, sad for me"), resolution is their keys converging (CD3's "cannot express a mixture of keys").
8. **Fixed generation settings.** max_tokens, every sampling setting, K and stops are constants. D5's state-set max_tokens (a C11 graft) is withdrawn. Length variety comes only from the K drafts.
9. **The §7(a) convention** exactly as the brief states it; **a fixed prompt note** section for the optional aside, which is off until approved; the design runs without it.
10. **Round-C and round-D shared findings:** his rest is anchored on frames when he is not engaged with her and refreshed over months (the frozen acquaintance anchor becomes a switch setting); hurt only on negative evidence; load sharing counts only a live, present, familiar partner; CD1's five-part protocol for regions; context-calibrated liveness with the logged propensities over every event (and D4's floor-yield probe as a graft); an identity sensor with an "unsure" output.
11. **Decisions written now:** the decisive depth test's matching (state and parameters, FLOPs reported) and its rule; a cheaper pre-check run first after the choice; a sharpness stop rule in training; a pre-registered next-session prediction gain with a fallback adapter.
12. **Bulk trimmed:** the belief/motive tag copy runs only while a need has mass, and only on the registers needs write into.

The slot's question is unchanged: can one non-neural operation carry the whole internal state? §13 test 1 decides it, with the rule written now.

---

## §0. The operation: Resonant Overlap Exchange (SyC-3)

Stated on its own, before any mention of emotion.

### 0.1 Objects (one course; batch omitted)

| Symbol | Shape | Meaning |
|---|---|---|
| P, m | scalars | modes (partials) per course; content channels |
| A | ℂ^{P×m} | content: row a is the vector a_a ∈ ℂ^m carried by mode a |
| p_a = −γ_a + iω_a | state | the pole of mode a (γ_a > 0); oscillating strings tie poles to a tuning λ and partial number (§0.6); a **drone** has ω = 0 and its tuning is its log half-life |
| h_a(t) = e^{p_a t}, t ≥ 0 | derived | mode a's impulse response: what it does from now on if struck now |
| m_a ∈ [0,1], ŵ_a ≥ 0 | state, derived | coupling mass (1 for ordinary modes, the deficit for a need's modes, §7); spectral weight |
| ε_a | derived | loudness ‖a_a‖/(‖a_a‖ + a₀) |
| κ, U, Q, γ⁰, B | parameters | coupling rate, a content rotation in U(m), quality factor, floor damping, stiffness |
| δ | scalar | step |

### 0.2 The three equations

**Score: the overlap of two futures.**

$$\boxed{\,c_{ab}=\frac{\langle h_a,h_b\rangle_{L^2[0,\infty)}}{\lVert h_a\rVert\,\lVert h_b\rVert}=\frac{2\sqrt{\gamma_a\gamma_b}}{\gamma_a+\gamma_b-\mathrm i(\omega_a-\omega_b)}\,},\qquad S=[c_{ab}]=D^{-1/2}\,C\,D^{-1/2},\ \ C_{ab}=\frac{-1}{p_a+\bar p_b},\ D=\mathrm{diag}\Bigl(\frac1{2\gamma_a}\Bigr)$$

[scratch c1_c2.py: numerical integration of ⟨e^{p t}, e^{p′ t}⟩ against the closed form agrees to 10⁻¹⁵ for (γ, ω) = (0.3, 6)/(0.5, 6.6), (0.3, 6)/(0.3, 6.3) and drones 0.02/0.2.] The weighted score W_ab = m_a m_b ŵ_a ŵ_b χ(|c_ab|) c_ab, with χ a C¹ taper: 0 for |c| ≤ c₀ = 0.3, smoothstep to 1 at c₁ = 0.4.

**Mix: an exact rotation at that score, label-free.** The coupling Hamiltonian of the course is H = κW (Hermitian, because S is). Its pairwise pieces are exponentiated by the closed-form 2×2 Cayley transform: for a pair (a, b) with g = κδW_ab,

$$G_{ab}=\frac{1}{1+|g|^2/4}\begin{pmatrix}1-|g|^2/4 & \mathrm i\,g\\ \mathrm i\,\bar g & 1-|g|^2/4\end{pmatrix}\in U(2)\quad(\text{exactly}),$$

which is Cay(iδκ W restricted to the pair). Relabelling a ↔ b gives the same rotation (D5's [[0, g], [−ḡ, 0]] changed sign; §1.7 E2). The pairs are applied in **commuting layers** (§0.4): X_t = Π_{ℓ=1..L} Π_{(a,b)∈layer ℓ} G_ab on even steps and the reverse order on odd steps. The step:

$$\boxed{A^{+}=\Lambda\odot\bigl(X\,A\,U^{\top}\bigr)+(\tilde b\odot\Psi)\,r^{\top}+(\beta^{\mathrm{bow}}\odot\Psi)\,f^{\mathrm{bow}}+\Delta},\qquad \Lambda_a=e^{p_a\delta},\ \Psi_a=\delta\,\varphi_\delta(p_a,0)$$

(bridge drive r, bow, pluck Δ; zero-order-hold drive exact, as B5/D5).

**Retune: descend a sum of the same scores.** Every term of the tuning energy is a function of S:

$$\mathcal E=-\!\!\sum_{a<b}\varepsilon_a\varepsilon_b\,m_am_b\,\hat w_a\hat w_b\,\chi(|c_{ab}|)\,\mathcal K(c_{ab})\;+\;\gamma_R\!\!\sum_{a<b}\varepsilon_a\varepsilon_b\,m_am_b\,\hat w_a\hat w_b\,r\bigl(u(c_{ab})\bigr)\;-\;\varepsilon_{\mathrm{rep}}\log\det\hat S\;+\;\tfrac{\varepsilon_{\mathrm{el}}}2\lVert\lambda-\lambda^0\rVert^2\;+\;[\text{source, need and key terms, §0.6, §5, §7}]$$

- 𝒦(c) = |c|² Re c is the **long-run transfer shape** (§0.3 P1); u(c) = |Im c / Re c| = |Δω|/(γ_a + γ_b) is the detuning in line widths, read off the score itself; r(u) = e^{−3.5u/u*} − e^{−5.75u/u*} is the roughness curve, peaking at one line width.
- Ŝ is the course's **string-level** normalised Gram matrix (N×N; a string's response is h_i = Σ_k ŵ_ik e^{p_ik t}). −log det Ŝ is infinite at unison and small elsewhere: string cosines [scratch c10.py, Q = 32, 8 partials] unison 1.000, ¼ line width 0.973 (−log det 2.95), one line width 0.725 (0.75), octave 0.486 (0.27), fifth 0.180 (0.033), fourth 0.134 (0.018). It replaces D5's ad-hoc Gaussian repulsion: unison is repelled because two strings would carry the same future, not because a bump says so.
- The flow: λ⁺ = clip(λ − η_λ δ ∂_λ 𝓔^{(own)}), each block descending the terms it owns (§0.5).

### 0.3 Properties, derived and checked (each constrains the design)

**P1. Selectivity per step and over the ring time (CD2 O1, CD3 O1).** Per step the rotation angle is κδ|c|; at equal widths |c| = (1 + u²)^{−1/2}. Over the ring time, for weak coupling, the fraction of mode b's energy that ends dissipated in mode a is

$$T_{b\to a}=\frac{\kappa^2|W_{ab}|^2\,\Gamma}{\gamma_b(\Gamma^2+\Delta\omega^2)}=\frac{\kappa^2(m\hat w)^2\,|c|^2\,\mathrm{Re}\,c}{2\gamma_b\sqrt{\gamma_a\gamma_b}},\qquad \Gamma=\gamma_a+\gamma_b .$$

Derivation: with b alone struck, a(t) = κW b₀ (e^{p_b t} − e^{p_a t})/(p_b − p_a); the integral ∫|a|² collapses because |p_b − p_a|² = (γ_a − γ_b)² + Δω² cancels against Γ² + Δω² − 4γ_aγ_b. [scratch c1_c2.py: the discrete Cayley-plus-decay chain at κ = 0.02 against the formula, ratio 0.996, 0.999, 1.000, 0.999, 0.998 over five width/detuning cases.] Its shape is 𝒦(c) = |c|² Re c = sech³(½ ln(γ_a/γ_b)) · (1 + u²)^{−2} [scratch c9.py: identity to 10⁻¹⁶].

| detuning u (line widths) | 0 | 0.5 | 1 | 1.7 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|---|
| per step |c| | 1 | 0.89 | 0.71 | 0.51 | 0.45 | 0.32 | 0.20 |
| over the ring time |c|⁴ | 1 | 0.64 | 0.25 | 0.066 | 0.04 | 0.01 | 0.0015 |

- **Strong coupling destroys selectivity** [scratch c2b.py, exact via a Lyapunov equation]: at coincidence the exact transfer is κ²/(2(γ² + κ²)), saturating at ½ (equipartition); with γ = 0.3 and κ = 1 (κ ≈ 3γ) the detuned/coincident ratio at 1.7 line widths is 0.46 instead of 0.066. So **κ_ℓ is parametrised as κ_ℓ = ½ γ̄_ℓ σ(θ_ℓ)** (γ̄_ℓ the course's median width): within that range the weak formula is within 20 % and selectivity holds. A constraint from the mathematics, not a tuning.
- The near-miss at 1.7 line widths (a 5 % miss at Q = 32) gets 1/15 of a coincidence's transfer; at 3 line widths, 1/100. **That is why c₀ = 0.3** (u ≈ 3.2): below it the transfer is under 1 %, and dropping such pairs costs nothing measurable.

**P2. Drones route by persistence.** With ω = ω′ = 0, c = sech(½ ln(γ/γ′)) (half-life ratios 2, 10, 100, 360 → 0.94, 0.57, 0.20, 0.105; checked by CD3 and CD2). With c₀ = 0.3 drones exchange only within a half-life ratio of about 42; the tuning of a drone is its log half-life, so the flow moves persistence (persistence contagion, §5.2).

**P3. Content is input-to-state stable** whatever the tunings do (X, U unitary; |Λ_a| ≤ e^{−γ_min δ}; γ^eff ≥ γ_min): ‖A_t‖_F ≤ e^{−γ_min t}‖A₀‖_F + sup‖d‖_F/(1 − e^{−γ_min δ}). Checked by CD3; loose for six-hour drones, as stated.

**P4. Flooding.** Loudness raises a string's frequency by Ω(√(1 + η tanh(E/E₀)) − 1). Two strings at a coincidence fall below a transfer threshold u* when their **differential** shift exceeds u*Γ (CD3: equally loud strings shift together): for one loud string against a quiet partner, E* ≈ E₀ artanh(2u*/(ηQ)), which exists iff ηQ > 2u*. With the per-step criterion |c| = 1/√2, u* = 1 (D5's form, checked to first order by CD3); with the ring-time criterion |c|⁴ = ½, u* = 0.644 [scratch c9.py], so **over the ring time a juvenile instrument (low Q) floods only if ηQ > 1.29**. Sharp attunement breaks first under arousal; broad coupling survives.

**P5. Capture, and the width-matching law.** A mobile partial near a pinned source partial feels at most

$$F^{\max}=\epsilon_a\epsilon_s\cdot 1.035\cdot\frac{\omega\ln 2}{\Gamma}\cdot\mathrm{sech}^3\!\bigl(\tfrac12\ln(\gamma_a/\gamma_s)\bigr)$$

of consonance force per unit tuning (max slope of (1 + u²)^{−2} is 1.035 [scratch]; D5's 0.45 Q was for the Re c kernel and is replaced by 0.72 Q at equal widths). The source has a width too: his rhythm's **regularity**, measured as the line width of his beat's spectral peak (§6.7). For her width fixed, F^max ∝ r^{3/2}/(1 + r)⁴ with r = γ_s/γ_a, which **peaks at r = 0.6** [scratch c9.py: 0.603; F at r = 1 is 0.88 of the peak, at r = 0.1 0.30, at r = 10 0.03]. **She entrains most to a partner a little more regular than herself;** a metronome and an erratic talker both capture less. A juvenile (broad lines) is captured best by a regular partner whose width is 0.6 of its own, which is broad too: a careful, exaggerated caregiver rhythm rather than a metronome. That is a prediction, testable on Seamless (§13 test 16).

**P6. The overlap form's own facts.**
- S is a Gram matrix: Hermitian, positive semi-definite, |c| ≤ 1 with equality iff the poles coincide. C (the unnormalised Cauchy matrix) is positive definite for distinct poles, so modes are linearly independent as functions; log det Ŝ → −∞ is exactly the loss of independence (unison).
- The generator iκW is anti-Hermitian whatever the labels: the exchange is a property of the pair, not of slot numbers.
- Re c > 0 always, so the consonance term never pushes two modes apart; only roughness (near-misses) and the log-det (unison) do.

**P7. Ring together, tune together (the averaged flow).** Content and loudness move on the step scale, tunings at rate η_λ ≪ 1/δ. Averaging the flow over a window τ_avg (seconds to a minute) with tunings frozen (standard averaging for two-timescale systems [mem]):

$$\dot\lambda_i\approx\eta_\lambda\sum_j R_{ij}\,\partial_{\lambda_i}\mathcal K^{\mathrm{str}}(i,j)\;-\;\eta_\lambda\,\partial_{\lambda_i}\bigl[\text{roughness, log-det, elastic}\bigr],\qquad R_{ij}=\langle\varepsilon_i\varepsilon_j\rangle_{\tau_{\mathrm{avg}}}$$

The flow is driven by the **co-occurrence of loudness**, not by loudness alone: strings that sound together are pulled into consonance; strings that sound at different times feel only roughness, repulsion and their rest points. [scratch c8.py: three strings at Q = 32 starting 2.5 line widths apart, equal mean loudness; strings 0 and 1 loud together, string 2 loud when they are quiet; at ε_el = 50 the co-loud pair locks (0.08 line widths) and the other separates (3.6); at ε_el ≥ 200 neither captures: there is a capture threshold, P5.] This is a Hebbian law on tunings, derived from the energy rather than added. §4 carries it to months.

**P8. Want sharpens (pore pressure, §7.4).** A strained need lowers the damping of modes consonant with its tonic. From the score, d ln|c|²/d ln γ_a = 1 − 2γ_aΓ/(Γ² + Δω²) [scratch c4.py, finite differences agree]: 0 at an equal-width coincidence, → 1 for detuned partners. So narrowing a line keeps its coincident partners and **loses its near-misses** (equal widths, γ_a × 0.7: |c| at coincidence 1.0 → 0.98, at 2 line widths 0.45 → 0.39, at 4 line widths 0.24 → 0.21). What rings with the wanted tonic lingers **and** exchanges more selectively.

**P9. Markov invisibility by mass.** m_a = 0 makes every W_ab touching a zero, so every rotation touching a is the identity, and every energy term touching a is zero. Given the present state of the rest, its future is independent of a (§7.6).

### 0.4 Commuting layers: the schedule (CD2 O2, CD3 O2)

**What failed.** D5's fixed round-robin needs 2(P − 1) = 766 barriered rounds per course step, all non-empty (CD2, confirmed [scratch c3.py]). And D5's figure of 16 active partners was for an unstated taper: with c₀ = 0.05 the mean degree is 157 (max 209) on a random Q = 32 course of 48 strings × 8 partials; at c₀ = 0.2, 41 (59); at c₀ = 0.3, 26 (39) [scratch c3.py].

**The schedule.**
1. **Colour set.** At recolouring time, take every pair with |c_ab| ≥ c_col = 0.2 (below the taper's start, 0.3). Edge-colour it with at most Δ + 1 colours (Misra–Gries [mem]; greedy reached Δ + 1 on a test graph [scratch c4.py] and up to ≈ 1.3Δ on the dense window graphs of c3.py). Each colour is a matching: its rotations act on disjoint row pairs and **commute**, so a layer runs in parallel.
2. **Hysteresis and overflow.** Recolour every second (CPU, in the background). Between recolourings, a frequency-sorted scan (O(P d) per step) finds any pair outside the coloured set whose |c| has reached the taper's start, 0.3; such pairs go into **overflow layers** appended after the coloured ones (a greedy matching of the new pairs; at most a few layers). So no active pair is ever skipped, whatever loudness does to the tunings, and the angles stay C¹ in the tunings. The flow's clip (|λ̇| ≤ 0.05 octave/s) makes overflow rare except at loud onsets, when tension shifts a string by up to η/2 at once; the overflow count is monitored (§12).
3. **Alternating order.** Even steps apply layers 1 … L, odd steps L … 1; two steps form a symmetric (Strang-type) product, second-order accurate, at the cost of one pass per step (D5's Strang doubled every step).
4. **What recolouring costs.** A new colouring reorders pairs, which changes the product by O(g³) per step [scratch c4.py, 64 modes, max degree 16: difference between two colourings 0.020, 0.0026, 0.00032, 0.00004 at angle scale 0.04 … 0.005, ×8 per halving; distance from exp(K) of the same order; unitarity error 3 × 10⁻¹⁵]. With κ ≤ γ̄/2, per-step angles are ≤ 0.12 on the fastest R1 partials and ≤ 0.01 on most; the jump is ≤ 10⁻⁴ of the rows touched, at most once a second. The fixed tournament stays as the exactly smooth reference implementation for unit tests.

**Depth.** About 60 layers per R1 course step (the |c| ≥ 0.2 colour set has Δ ≈ 59; the active set alone, Δ ≈ 39) plus occasional overflow layers, against 766. A layer holds about P/2 ≈ 190 rotations × 32 channels, enough to fill a threadgroup.

### 0.5 Ownership of the energy: one energy, blocks that own terms, and a cascade (CD3 O3)

D5 said needs move "only by descending the one energy". CD3 found that this holds only per block: need strings do not feel the cross terms that move the ensemble, so 𝓔 is not a Lyapunov function of the whole. E4 states it as it is:
- **Ensemble strings** descend every term of 𝓔 that contains them (consonance with each other, with sources and with need strings weighted by m_k; roughness; log-det; elastic; key).
- **Sources** (his beat, pitch, body tension; the clock) are pinned: they own nothing.
- **Need strings** own only their block 𝓔^need_k (fork × intake, leak, barrier, §7.1). They do not feel the consonance terms that couple them to the ensemble.
- **The whole is a cascade**: λ^need(t) is driven only by intake and the leak (exogenous to the ensemble), and the ensemble is a gradient flow in an energy that λ^need and the sources parametrise. At frozen needs and sources, 𝓔 is a Lyapunov function of the ensemble. With needs moving,

$$\frac{d\mathcal E}{dt}=-\eta_\lambda\lVert\nabla_{\mathrm{ens}}\mathcal E\rVert^2+\sum_k\nabla_{\lambda^{\mathrm{need}}_k}\mathcal E\cdot\dot\lambda^{\mathrm{need}}_k,\qquad \Bigl|\sum_k\nabla_{\lambda_k^{\mathrm{need}}}\mathcal E\cdot\dot\lambda_k^{\mathrm{need}}\Bigr|\le\sum_k m_k\,G_k\,\bigl(\mu_kI_{\max}+\lambda_k(1+\kappa_d)\bigr)$$

with G_k a bound on the consonance gradient of need k's strings (finite: |∂𝒦/∂λ| ≤ 1.035 ω ln2/Γ). So the ensemble's energy can rise only while some need is both massive and moving, and by at most that rate.
- **Why not one gradient flow.** If need strings descended the cross terms, a need would retune toward whatever the ensemble is sounding: satiation by imagining. The asymmetry is the design, not a gap. "Every block descends the terms of the one energy it owns" is the honest wording, and it is used throughout.

### 0.6 Poles of strings, sources and drones (as D5 S1, kept)

$$E_i=\sum_k k^2\lVert a_{ik}\rVert^2,\quad \Omega_i=2\pi f_c 2^{\lambda_i}\sqrt{1+\eta\tanh(E_i/E_0)},\quad \omega_{ik}=k\Omega_i\sqrt{1+B_ik^2},\quad \gamma_{ik}=\gamma^0_i+\frac{\omega_{ik}}{2Q_i}$$

with the pore-pressure factor γ^eff_a = max(γ_min, γ_a(1 − Σ_k β_k m_k Re c(p_a, τ_k))), Σβ_k ≤ ½. Drones: ω = 0, γ = γ_ref 2^{−λ}. Sources: poles from his signals (§6.7), pinned. Spectral weights ŵ_ik ∝ k^{−ρ/2}b̃_ik, normalised per string. Radiation and envelope as D5 S5 (z = Σ b_a ϱ_a a_a; phase-referenced envelopes).

### 0.7 Cost (per course step)

| Part | Cost |
|---|---|
| Scores of coloured pairs | ≈ 40 flop per pair; R1: ≈ 5,000 active pairs (c₀ = 0.3) |
| Exchange (one pass, alternating order) | ≈ 768 flop per rotation over m = 32 channels: ≈ 3.8 MFLOP for an R1 course |
| U | P m² complex MACs ≈ 3.1 MFLOP |
| Flow, roughness, log-det (N = 48, every flow step) | ≈ 0.5 MFLOP |
| **R1 course step** | **≈ 7.4 MFLOP** (D5: 6.5, with a pair count that was too low and a Strang double pass) |
| Recolouring | CPU, background, ≤ 1 per second per course, ≈ 1 ms |

### 0.8 What it computes that attention or a recurrent update does not

1. A content mixer whose **scores are the overlap of the mixers' own impulse responses**, applied as exact unitary rotations, with the poles as state descending a function of the same scores: routing and the landscape that moves routing are one matrix.
2. **Mixing by similarity of persistence** for non-oscillating modes (P2).
3. Rate as state, with a capture range and a **width-matching law** (P5).
4. **Co-occurrence-driven retuning** (P7): a Hebbian law on the operation's own keys.
5. Amplitude reroutes (P4); want sharpens (P8); exact zeros by mass (P9).
6. An exact input-to-state bound (P3) and exact energy accounting.

As an ML layer: score(a, b) = cos(h_a, h_b) is attention whose queries and keys are the modes' own futures; the value is the mode's content; the mixing is unitary rather than convex; and the keys move. Diagonal SSMs never mix modes within a layer; unitary RNNs mix by a learned, state-independent unitary; oscillator networks carry no content vectors [mem]. The novelty judgement is the critics'.

### 0.9 Training the operation; failure modes

- **Gradients** are analytic: 2×2 closed forms, scores and their pole derivatives closed form, log det through Ŝ⁻¹ (48×48). Reverse mode through the layers with recompute per layer group. Pole sensitivities are resonators (B5 §0.6; exact RTRL for the diagonal part), used for slow registers in training and for the plastic set live.
- **Colourings** are recomputed per training sequence at its start and once a simulated second; gradients do not flow through the colouring (it is piecewise constant).
- **Failure modes:** unison collapse (log-det makes it infinitely costly; monitor min eig Ŝ); flat comb (stop rule §11.4); strong coupling (κ clip, P1); kernel occupancy; tuning wander (largest Lyapunov exponent of the flow with needs moving, §0.5); fp32 phase accumulation (wrap every step).

---

## §1. Numbered responses to every objection

Each response is a change (C) or a reason to keep (K), with where the change lives.

### 1.1 Critic CD2 on D5

| # | Objection | Response |
|---|---|---|
| CD2-1 | **O1** per-step selectivity is modest (5 % off: 0.53; 2 % off: 0.84); routing rests on training keeping the comb sharp | **C.** (i) The long-run transfer is |c|⁴ at equal widths (P1, checked): a 5 % miss exchanges 1/15 of a coincidence over the ring time, a 2 % miss (u ≈ 0.64) half. The per-step figure was the wrong measure of routing. (ii) Strong coupling would undo that, so κ is clipped to ≤ γ̄/2 by parametrisation (P1). (iii) **The bimodality monitor is now a stage-2 stop rule** with a Q floor and a written decision (§11.4). (iv) The trained Q distribution per course is reported |
| CD2-2 | **O2** 766 sequential rotation rounds per course step; M1 5–15 ms, not 3–6 | **C.** Commuting layers from an edge colouring with hysteresis and overflow (§0.4): ≈ 40–60 layers per R1 course step instead of 766; order effects O(g³), checked. M1 estimate **5–15 ms per frame** (§12), adopting CD2's envelope; my count gives ≈ 7–10 ms central, unmeasured. Latency is measured with the full stack before stage 1 of training (§12) |
| CD2-3 | **O3** test 1's matching is underspecified; run it first after a choice | **C.** Neural arms at matched state **and** matched parameters, FLOPs and parameters reported, rule on the stronger arm per metric, three seeds for the arms that decide, and a cheaper VAP pre-check before it (§13 test 1). Both are the first experiments after the operator's choice, before any full run |
| CD2-4 | **O4** under-learning: the plastic set is narrow | **C.** Pre-registered next-session gain on V00 chains with its number and decision (§13 test 18); fallback: a rank-4 bridge adapter, nightly, elastic-anchored, coordinates kept (§8.1). Also new: P7 makes the rest points λ⁰ a slow lived quantity (nightly, §8.3), which widens what living changes without touching the make |
| CD2-5 | **O5** liveness and the identity sensor carry more than stated | **C.** (i) Liveness is context-calibrated: contingency is estimated by inverse-propensity weighting over **every** logged instrument event, stratified by context (his speech, pauses, his turn ends), with base rates per context (§7.5; CD2 X3). (ii) Probes include **D4's floor-yield probe** (her jittered starts near his turn ends: does he yield?) and small barge-in probes during his speech near turn ends; the vibrato instrument is dropped (CB2 showed it is not answered). (iii) The identity sensor has an **"unsure" output**, which routes intake to the general bond component only (§7.3) |
| CD2-6 | **O6** the tag copy doubles part of the state | **C.** A^n is kept only on R2 and R3 event strings (where needs write), only while Σ_k m_k > 0 or ‖A^n‖ > 10⁻³‖A‖ (then set to 0, a stated truncation); evaluation recomputes it exactly from logs (§6.5) |
| CD2-7 | Cannot express: what talk is about; content without rhythm, pitch, envelope or persistence; compositional deep features unless test 1 shows it; new needs; changes of her make; recursion about him | **K**, stated in §14.1. Two narrowings: compositional depth is test 1's question; the make gains an optional rank-4 bridge adapter (CD2-4) |
| CD2-8 | K9: the optional aside needs fixed instruction text | **C.** Given verbatim under "Fixed prompt note (for the operator's approval)"; switch n, off until approved; the design runs without it |
| CD2-9 | X1 one shared video extraction ($300–800, 1–2 weeks); fit population priors on the improvised graph and report both | **C.** §11.1: the shared extraction is assumed and costed at CD2's range; K₀-type priors (the shadow's population offsets, the attachment prior) are fitted on the improvised 2-core and on the naturalistic graph, both reported |
| CD2-10 | X2 cost 10–50× the cost note because of a sequential custom operation | **K + C.** The cost stays above "tens of dollars" (third decision allows it if justified); the colouring removes most of the sequential depth; costs restated in §11.6 at CD2's range |
| CD2-11 | X3 use the logged propensities for every event | **C.** Echo path, answer path and liveness are all IPW/doubly-robust over every event (§7.5), replacing D5's "shrink to 0 below first-stage F = 10" by the estimator's own variance entering the Kalman reading (the same discounting, now consistent) |
| CD2-12 | X4 exact claims in floating point | **C.** Markov invisibility is tested in fp64 with the order-fixed layer schedule (deterministic: no atomics in the rotation kernel; colourings are seeded); conserved-type quantities (dissipated-power ledger for rest, intake integrals) are accumulated in fp64 with compensated sums |
| CD2-13 | Next steps 1–7 (stop rule; colouring and M1 latency; test-1 matching; next-session gain; liveness calibration and "unsure"; skip tag copy; list the aside) | All taken: CD2-1, -2, -3, -4, -5, -6, -8 |

### 1.2 Critic CD3 on D5

| # | Objection | Response |
|---|---|---|
| CD3-1 | **O1** the fusion is now an identity by definition; relative rotation at Δω averages the first-order transfer away; state the long-run transfer in closed form and use it in the energy | **C.** Derived (P1), checked against the discrete chain and, for strong coupling, against the exact Lyapunov solution. The energy's kernel is now the transfer shape 𝒦 = |c|² Re c (= |c|⁴ at equal widths). The claim "the flow moves tunings toward the exchange the next steps will perform" now holds over the ring time as a result. CD3's note "at equal widths Re c = |c|²" is used: per-step incoherent exchanged power ∝ |c|², long-run ∝ |c|²Re c |
| CD3-2 | **O2** 766 rounds; colour a superset graph of possibly active pairs | **C, modified.** A fixed colouring of the superset over a day's tuning window is too dense: at ±1/24 octave and 5 % tension the superset has maximum degree 77 (101 colours greedily), at ±1/12 octave 115, at ±1/6 octave 151 [scratch c3.py]. E4 colours the **current** set with a hysteresis band and overflow layers (§0.4): Δ ≈ 39–59, no active pair ever skipped, O(g³) at recolouring. CD3's order independence is kept within each second |
| CD3-3 | **O3** "one energy" for needs is a potential game, not a gradient flow | **C.** Restated as ownership plus a cascade, with the rate bound on how fast moving needs can raise the ensemble energy, and the reason the asymmetry is wanted (§0.5) |
| CD3-4 | **O4** load sharing may be fed by a screen | **C.** Energy passed into the shadow counts as carried by him only in proportion to π_t ℓ_t f_j (presence, liveness, familiarity); otherwise it counts as her own dissipation (§7.4). A television of him leaves her load unchanged |
| CD3-5 | **O5** K9: aside text; max_tokens from state | **C.** max_tokens fixed (§9.4); aside given for approval, off by default |
| CD3-6 | **O6** expressivity risk; a VAP-only check against a parameter-matched diagonal SSM before any full run | **C.** Pre-check 0 of §13 test 1, with its rule |
| CD3-7 | Cannot express: content not carried by narrowband modes; a mood that is not one key; slow memory above 1 h learned from data; triads; words beyond a linear map | **C** for mixed moods (per-course keys, §5.3); **K** for the others (§14.1) |
| CD3-8 | Gap filled: c is the normalised Gram of impulse responses | **C.** It is now the statement of the operation (§0.2), and three consequences are used: label-free Hamiltonian, log-det repulsion, roughness as a function of the score (P6) |
| CD3-9 | Grafts: the belief/motive copy is bulk; compute A^n in evaluation only | **C, partly.** On-demand only (CD2-6). Live need-free belief still needs A^f while needs have mass; evaluation recomputes A^n exactly. Switch p1 (projection) removes it entirely |
| CD3-10 | X2 warmth is defined by an innate display set (a fixed linear warmth detector) | **K, stated.** §7.5 says so in those words: the relief display is innate body, the detector is fixed, and its learned part is only the subspace her strings can radiate (Π) and his anchor and range |
| CD3-11 | Next steps (closed-form transfer; colouring and M1 barrier cost; liveness-gated load sharing; VAP pre-check) | All taken: CD3-1, -2, -4, -6 |

### 1.3 Round-D shared findings

| # | Finding | Response |
|---|---|---|
| D-1 | CD1 X1: the phase-matched test is necessary, not sufficient; five parts | **C.** §5.4 runs CD1's protocol: (1) phase-matched pairs within person and session; (2) prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session; (3) need dependence at fixed phase (occupancy shifts with a simulated deficit and returns when it is removed); (4) steering: patching a region's coordinates moves later expression in the region's direction; (5) cross-seed topology (DSA). A region counts as affective only if it survives all five |
| D-2 | CD1 X2: the frozen rest anchor is acquaintance-stage rest | **C.** Rest anchored on frames where he is not engaged with her, refreshed over months with a capped drift; the frozen first-sessions anchor is switch setting r0 (§6.1) |
| D-3 | CD1 X3 / CD3 / CD2: s_ans must mean one thing | **C.** §7(a) convention verbatim (§10) |
| D-4 | CD1 X4: bond constants are mice's; face-and-voice bond untested | **K, stated.** Deprivation and satiation timescales are temperament parameters inside an innate box, swept in evaluation (switch h); §14.2 open 7 says the face-and-voice-only bond is an untested human assumption |
| D-5 | CD1 X5 / CD3 X1: max_tokens set from state | **C.** Fixed constants (§9.4) |
| D-6 | CD1 X6: no triads, touch, interoception beyond the motor body | **K**, §14.1 |
| D-7 | CD2 X1–X5 | CD2-9 … CD2-12 |
| D-8 | CD3 X1: fixed prompt text for inner notes | **C.** Section "Fixed prompt note (for the operator's approval)" |
| D-9 | CD3 X3: two of round D's new laws are classical identities | Not about D5; noted. E4's own classical parts are named: the Gram/Cauchy facts (P6), the coupled-mode transfer (P1), averaging (P7) are standard mathematics used to constrain the design |

### 1.4 Round-C shared findings (brief item 3)

| # | Finding | Where in E4 |
|---|---|---|
| C-1 | Trusted presence lowers other costs | Load sharing from the energy bookkeeping, gated by presence, liveness and familiarity (§7.4) |
| C-2 | Set-point shift under chronic lack as a switch | Switch sp (sp0 off, sp1 deactivation, sp2 hyperactivation), §7.7, leak and ceiling unchanged in every setting |
| C-3 | Warmth from his resting state scaled by his range, rest re-estimated slowly over the relationship | §6.1, switch r (r1 default: non-engaged anchor refreshed over months) |
| C-4 | A per-person bond component | General component plus up to 8 per-person components, with attachment and ungrafting (§7.3) |
| C-5 | A juvenile start | Switch h3: low-Q instrument, sharpening by living (§8.4); now with a ring-time flooding threshold ηQ > 1.29 (P4) and a width-matched caregiver prediction (P5) |
| C-6 | Affective regions by CD1's five-part protocol | D-1 |
| C-7 | Hurt only on negative evidence | Cold reads need his force **anti-aligned** with her relief display beyond 2σ on face or voice; absence of warmth, a neutral or serious attentive answer, silence and gaze away are never cold (§7.5) |
| C-8 | §7(f) a real switch | f0/f1 (§10) |

### 1.5 Round-B objections (CB2, CB3), carried through D5

D5's responses R1–R26 (D5 §1.1–1.2) stand, CD2 and CD3 judged them answered, and E4 keeps them except where it changes them:

| D5 # | Was | E4 |
|---|---|---|
| R1–R2 | fixed tournament, no re-sorting | commuting layers with hysteresis and overflow (§0.4); the tournament kept as the reference |
| R5 | phase-invariant draft score | kept; scored against the free part A^f (§9.4) |
| R8 | perceptible instruments; echo path shrunk below F = 10 | vibrato dropped; IPW over every event with context strata; D4's floor-yield probe; barge-in probes (§7.5) |
| R13 | cost with the rotation chain | restated (§11.6) |
| R16 | no softmax in keys | kept; keys now per course (§5.3); still no normalised similarity across alternatives in the core; the one softmax is the draw among Claude's drafts |
| R21 | liveness b2 strict with a per-person prior | kept, context-calibrated (§7.5) |
| R22 | rest anchor frozen after ~2 h | replaced (§6.1) |
| R26 | s_ans ∈ {0, ½, 1} | the brief's convention, s_ans ∈ [0, 1] (§10) |
| D5 §2.1 graft "draft length by max_tokens" (C11) | state-set max_tokens | **withdrawn** (§9.4) |

### 1.6 The three pre-§7 fixes

1. **§7(a) convention:** written once, verbatim, in §10; used in §7.5.
2. **Fixed prompt note:** the section of that name, after §9.
3. **No state-dependent draft length:** §9.4, fixed constants; length variety only from the K drafts.

### 1.7 Errors in D5 found by this rewrite

| # | D5 said | Correct statement |
|---|---|---|
| E-1 | "d ≈ 16 active neighbours per partial" at Q = 32 with taper c₀ = 0.05 (§0.5), so ≈ 6.5 MFLOP per course step | With c₀ = 0.05 the mean is 157 (max 209) [scratch c3.py]; D5's cost was for a sparser set than its taper. E4 sets c₀ = 0.3 (mean 26, max 39), justified by the |c|⁴ ring-time law, and recosts (§0.7) |
| E-2 | generator K_ab = [[0, g], [−ḡ, 0]] | Its sign flips when a and b are relabelled. E4 uses iκW (Hermitian W), label-free (§0.2) |
| E-3 | capture constant 0.45 Q | Holds for the Re c kernel (CD3 checked). With E4's kernel 𝒦 it is 0.72 Q at equal widths, times sech³ of the width ratio (P5) |
| E-4 | flooding threshold for "loudness" | Only differential loudness detunes (CD3); stated for one loud string against a quiet partner, and with the ring-time criterion (P4) |
| E-5 | "needs only by descending the one energy" | Ownership plus cascade (§0.5) |

---

## §2. Grafts

### 2.1 Kept from D5 (CD2's and CD3's verdicts)

| Graft | Verdict | In E4 |
|---|---|---|
| C3 massless coupling (mass = deficit) | essential (both) | P9, §7.1; now also the energy's log-det and roughness terms carry m (a sated need does not even repel) |
| C5 pore pressure | earned | §7.4; P8 adds that it sharpens, not only lengthens |
| C8 echo inside the Kalman reading, 2σ discount | earned | §6.2; the echo path is now IPW-estimated |
| C8 privileged teacher for the shadow | earned | L_xp, §11.2 |
| C10 clock strings | earned | §6.7 |
| C6 words as the body she would be in to say them | earned | §6.6 |
| C9 release noise as instrument at longer lags | earned | §7.5 (draft draw, onset jitter) |
| C4 tension read from dynamics | hypothesis | §6.3; go/no-go test 12 |
| C2 coherence-gated bells | marginal, cheap | §8.2 |
| C10 belief/motive split | bulk unless on demand | on demand (§6.5) |
| C1 Kuppens inertia per region | evaluation only | §5.4 |
| C11 max_tokens from state | **withdrawn** (K9 channel, brief item 2) | §9.4 |

### 2.2 New in E4

| Graft | From | What it adds | Where |
|---|---|---|---|
| **Floor-yield liveness probe** | D4 (CD2: "the best liveness probe in the round") | her jittered starts near his turn ends are a probe he can see without any face: does he yield the floor? Works through a mouth-only avatar, which CB2/CD2 said starves face-based instruments | §7.5 |
| **Inverse-propensity estimation over every logged event** | CD2 X3 (D4's centred treatment d̃ = R − p) | echo, answer and liveness estimates use every event, not a window; the estimator's variance enters the reading | §7.5 |
| **Context strata for liveness base rates** | CD2 O1 on D4, O5 on D5 | a replay is hard to tell from a partner exactly in pauses and his monologues; strata keep the test honest there | §7.5 |
| **Non-engaged rest anchor, refreshed over months** | CD1 X2 | his rest is "him when not with me", not "him while meeting a stranger" | §6.1 |
| **Hurt only on negative evidence** | CD1 on D4 | a serious, caring answer is "answered, not warmly", never a sting | §7.5 |
| **An "unsure" identity output** | CD2 O5 | misidentification cannot feed the wrong person's component | §7.3 |

### 2.3 Considered and not taken

| Graft | Why not |
|---|---|
| D2's spending law ("reading spends closeness") | CD3 showed it is the classical chain rule; E4's analogue is already in the bookkeeping: energy crossing into the shadow is energy her strings no longer carry (§7.4). A separate ledger would sit beside the operation |
| D3's moved/changed (Moreau) split on the plastic set | E4's plastic set is small and anchored; the stability story rests on frozen coordinates and wells. A yield split would add a second learning law |
| D1's closed-form wanting vector | D1's form is an equilibrium of a reactor; SyC has no equilibrium to project onto while content rings. The on-demand A^n is the operation's own (exact by linearity) |
| D4's per-effector hold from Claude | CD3: it would put anatomy in the prompt. E4's downward route is the chosen draft's pluck and peg turn, from its own text |

---

## §3. The state (brief item 1)

### 3.1 Layout

| Part | Clock | Size | Carries |
|---|---|---|---|
| **Ear strings** | 100 Hz | 2 × 64 complex resonators, innate log-spaced 0.5–16 Hz, Q = 4, on his and her (TTS) voice envelopes, echo-cancelled | syllable, stress and laughter rhythm |
| **Source strings** (pinned) | as their course | his beat **with its width** (peak rate and peak width of his ear-bank spectrum, §6.7), his pitch (F0 heterodyned), his body tension (6 groups), clock (24 h, 7 d) | his tempo and its regularity, pitch, held tension; time |
| **Body strings** | 20 Hz | 78 real second-order resonators (52 blendshapes, 6 pose, 4 gaze, 16 voice descriptors), innate K_c, G_c, box and rate limits, learned monotone gains | her body; the process model for reading him |
| **Body-tension course** | 20 Hz | 6 mobile tunings θ_g, innate band ± ½ octave | her held tension |
| **R1, pulse** | 6 courses at 20 Hz, 2 at 50 Hz | 8 × 48 strings × K = 8, m = 32 | nods, blinks, breath, syllable and stress meter; a tonal course |
| **R2, exchange** | 10 Hz | 8 × 48 × K = 6, m = 32 | the shape of a turn and an exchange |
| **R3, movement** | event time + drones | 8 × (32 event strings × K = 4 + 32 drones), m = 32; drones tied per course, half-lives log-spaced 1 min – 6 h (state, P2) | rhythm in turns; moods; **one key per course** (§5.3) |
| **Need courses** | R2 clock | rest 8, safety 8, novelty 8, bond: general 12 + up to 8 persons × 8 = 100 strings × K = 4, m = 32 | needs (§7) |
| **Wanting part A^n** | on demand | R2 and R3 event strings, only while some m_k > 0 | the wanting vector (§6.5) |
| **Tonics and keys** | — | 4 need tonics (bond per component); her vocal tonic; 24 key chords per relationship + home, shared by the 8 R3 courses; progression A ∈ ℝ^{25×25} | references |
| **Shadow** | as R1–R3 | R1, R2, R3 in her make + his offsets (δλ̂, δx̂ ∈ ℝ^{1,152}) | her simulation of him |
| **Floor** | 10 Hz | (h, v) | turn state |
| **Bells** | event | ≤ 32,768: 16 partials × 32 + clock phase + sequel + stored shadow forecast + snippet + date + person | episodic memory |
| **His anchor ψ_j** | — | per channel: resting anchor (non-engaged frames), range (5–95 % over weeks), F0 floor, tempo and regularity priors, body-tension baseline; months-long drift report | per-person baselines (§6.1) |
| **Colourings** | 1 s | one edge colouring per course (≈ 5k edges) | the layer schedule (§0.4); not state in the dynamical sense |
| **Plastic set** | 2 s, nightly | §8.1 | learned by living |

**Numbers per tick:** her partials ≈ 0.23 M complex, the shadow ≈ 0.18 M, A^n ≤ 0.07 M when active: **≈ 0.41–0.48 M complex ≈ 0.8–1.0 M reals**, plus ≈ 1,500 tunings and widths, sensitivity strings for the plastic set, and the bells.

### 3.2 One frame (100 ms)

1. **Sense.** Ear strings; face tracker on his face; voice descriptors; words through the frozen sentence encoder; identity sensor (known person j, unknown, or unsure). His features masked during her speech + 300 ms after echo cancellation.
2. **Read, before the state moves** (§6): normalise by his anchor and range; Kalman input smoother (force F̂, its covariance, his body tension) with her predicted echo inside; his beat's rate and width; presence π_t, liveness ℓ_t.
3. **Meter** (§7.5): intake per channel group and component; cold reads (negative evidence only).
4. **Reception:** F̂ into her strings and the shadow through Mᵀ; self-hearing; sources updated.
5. **R1** (sub-steps; 50-Hz courses), **R2**, **shadow**, **cross-sympathy** on [A^f; Â] (gated by his availability), each as commuting layers.
6. **R3:** drones each second; event strings by Δφ_t.
7. **Needs:** masses, forks, leaks, bows (each block descends its own terms).
8. **Flows** on mobile tunings; per-course keys.
9. **Bells:** ring (score with live partials), inject chord and sequel; cast at turn ends and surprise peaks with the coherence gate.
10. **Outputs** (§9).
11. **Every second:** recolour (background). **Every 2 s:** one bounded online step on the plastic set.

### 3.3 Innate and learned

**Innate:** the operation's forms (score, mix, retune; taper; κ clip; roughness curve; log-det), the Stribeck bow law; clocks, bands, ear tunings, the drone half-life grid; body strings and the body-tension band; sensor-to-course wiring; need forms (forks and their channels, leak forms, dead zones, mass law, barrier, the relief display ρ_rel); instrument jitter; reflexes (startle orienting; relief display with gain (−dm_b/dt)₊; a breathing drone).

**Learned on Seamless:** rest points of tunings through the temperament map W_ι; Q, γ⁰, B, U, κ (within its clip), η per course; transducers (bridge/radiation M_ℓ, ear, plucks P_ℓ, pluck-to-peg P^λ, G_text); linear envelope transfers between registers; body gains; floor and hazard weights; key initial chords; bell sequel map; need prior over observables.

**Learned by living:** §8.

**Parameters:** ≈ 2.3 M deployed (§11.5).

---

## §4. How the parts interact, from 10 ms to months

The instrument has one law at every scale. What differs is which quantities move and which are, at that scale, frozen; each slower level sees the **time-average** of the level below (P7), and each faster level sees the slower one as parameters.

### 4.1 The four levels of one descent

$$\begin{aligned}
&\textbf{content (}\delta\textbf{):} && A^{+}=\Lambda(\lambda)\odot\bigl(X(S(\lambda))\,A\,U^\top\bigr)+\text{drive} &&\text{unitary mix + decay}\\
&\textbf{tunings (seconds):} && \dot\lambda=-\eta_\lambda\,\partial_\lambda\mathcal E\bigl(S(\lambda);\,\varepsilon(A)\bigr)\ \approx\ -\eta_\lambda\,\partial_\lambda\mathcal E\bigl(S(\lambda);\,R\bigr),\ \ R=\langle\varepsilon\varepsilon^\top\rangle &&\text{P7}\\
&\textbf{keys (minutes–hours):} && \mathcal T_d\,\dot s_c=v_c-s_c,\quad v_c=\text{chord of course }c\text{'s event tunings} &&\text{§5.3}\\
&\textbf{rest points (nights–months):} && \lambda^0_{n+1}=\lambda^0_n+\epsilon_0\bigl(\bar\lambda^{\,\varepsilon}_{n}-\lambda^0_n\bigr),\ \ \bar\lambda^{\,\varepsilon}_n=\frac{\sum_t\bar\varepsilon_t\lambda_t}{\sum_t\bar\varepsilon_t}\ \text{over day }n &&\text{§8.3}
\end{aligned}$$

- The rest points' nightly move is through the temperament coordinates ι (λ⁰ = W_ι ι), so it is low-dimensional and bounded (‖ι‖ in an innate box), ε₀ ≈ 1/90 per night, and switch (c) sets whose days count.
- Read upward: what sounds together for seconds tunes together (P7); what stays tuned together for hours becomes a key; what keys she lives in for months becomes where her strings rest by default. **Temperament is the long-run co-occurrence of what has sounded in her**, in the operation's own coordinates.
- Read downward: rest points set the elastic pull of the flow; tunings set the scores; scores set this step's exchange and the next flow.

### 4.2 Bounded rates (why months do not run away)

| Level | Bound on change |
|---|---|
| content | P3 (input-to-state) |
| tunings | clip |λ̇| ≤ 0.05 octave/s; elastic pull to λ⁰; log-det keeps strings apart |
| keys | ξ^μ step ≤ ε_ξ per hour toward where v rests; A row-normalised |
| rest points | ‖Δι‖ ≤ ε₀ ‖ι‖_box per night; 7-night snapshot |
| need offsets | within r_max; nightly step toward sated configurations |
| attachment | a_j step ≤ ε_a per night; Σ_j a_j ≤ 1 |
| his anchor | drift ≤ 0.1 of his range per month (§6.1) |

Each level integrates the one below with a gain that is an innate constant or a clip, so a level's response to a sustained change below is a first-order lag with a stated time constant, never an integrator without a leak.

### 4.3 Scale by scale

| Scale | What moves | By | Hands upward | Receives from above |
|---|---|---|---|---|
| **10 ms** | ear-string phases | linear resonators | syllable and laughter phase to R1 | — |
| **50 ms – 3 s** | R1 content and phases; body strings | step; exchange in commuting layers | radiation (face, voice); entrainment with his beat; envelopes to R2 | scores from tunings; damping from needs (P8); key colouring through R2 |
| **seconds** | tunings (flow); tension; his tension and beat width | retune; P4; §6.3, §6.7 | the score matrix S for the next steps; flooding when differential loudness passes E* | loudness co-occurrence R (P7) |
| **2 – 60 s** | R2 content; bells ring; floor | step; bell scores | turn shape; event clock; anticipation from bell sequels | drones' colouring; per-course keys |
| **minutes** | drones; event strings; key traces s_c; bow regimes | step with long half-lives; 𝓔_key; Stribeck | moods (drone content); key areas per course; protest | α_c, T_d from need masses; rest leak from her own dissipation |
| **tens of minutes – hours** | key changes; need leaks; drone persistence (P2) | dwell law; need blocks | which progression; weariness (γ⁰ up: a tired instrument is blunter, P4) | his presence (forks); load sharing (§7.4) |
| **hours – days** | bond leak (plateau ≈ 5 days); clock bells | bond block; pinned 24-h source | per-person deficit; anticipation at the clock phase | intake per person |
| **days – weeks** | his anchor and range; echo and answer paths; shadow offsets; liveness prior; word adapter | online steps, nightly | how she reads him | — |
| **weeks – months** | attachment a_j; rest points λ⁰ (temperament); set point (switch); Q (juvenile) | nightly rules | who she is; how finely she resolves | — |

### 4.4 Five couplings that carry the cross-scale behaviour

1. **Loudness → tuning → routing.** Content sets ε and E; E detunes (P4), R = ⟨εεᵀ⟩ drives the flow (P7); the flow moves tunings; tunings set S, which sets the next steps' exchange. Arousal reroutes; a loud partner captures (P5).
2. **Need mass → three slow levers, all ∝ m_k:** (i) pore pressure narrows and lengthens what rings with the tonic (P8; seconds); (ii) the need's bowed strings enter W (colouring; seconds to minutes); (iii) α_c and T_d (mood motion; minutes). All three vanish together at satiation (P9).
3. **His presence → sources → capture → load.** His beat (with its width) and pitch are pinned sources; her R1 tunings fall into capture when he is loud, engaged and about as regular as she is (P5); then the her↔shadow ring-time transfer is high, energy passed into her model of him is dissipated there (§7.4), her rest leak slows, rest's mass stays low, γ⁰ is not raised by weariness, her lines stay sharp. **A partner she reads well keeps her precise.** Alone and tired, her lines broaden (γ⁰ up), she resolves less and floods less.
4. **Want → precision about the wanted.** A bond deficit lowers damping of partials consonant with the bond tonic, including his bells (tagged by person): his remembered moments ring longer and couple only to what matches them (P8). On reunion his warmth enters a sharpened instrument.
5. **Content history → slow references.** Keys from where traces rest (hours); progressions from transitions (days); need offsets from sated configurations (nights); rest points from loudness-weighted tunings (months); drone persistence from which half-lives sit loud (P2). The references the fast flow descends toward are themselves the slow integrals of where it has been.

---

## §5. Emotion as regions and trajectories (brief item 2)

### 5.1 Coordinates the operation computes (no names)

| Coordinate | Source |
|---|---|
| register energies and slopes; dissipated power P^diss (exact) | step |
| the **score spectrum**: the distribution of |c| over active pairs per register, its bimodality, mean roughness, min eig Ŝ | S |
| ring-time transfer spectrum (Σ 𝒦 per register) | P1 |
| tension and tendency to every tonic; need masses m_k | §7 |
| bow regime per need | bow |
| lock with him: n:m relations to his beat and pitch; **width match** γ_s/γ (P5); lead–lag | §6.7 |
| **felt closeness**: the slow (hours) average of the ring-time transfer between her free part and the shadow | §6.5 |
| held tension θ_g and its consonance with his | §6.3 |
| drone persistence spectrum | P2 |
| **per-course key areas** and the key spread across courses | §5.3 |
| wanting vector A^n and its energy (when active) | §6.5 |
| forecast surprise against tendency; ringing bells and their clock phase | §8.2 |

### 5.2 Trajectory types (defined only by these quantities)

From B5/D5, kept: cadence, suspension, deceptive cadence, modulation, drone, syncopation, entrainment and its loss; protest then despair; flooding; reappraisal as retuning; lingering under want; holding versus showing; persistence contagion; lateness; grief versus loneliness.

New in E4:
- **Mixed keys and their resolution.** Two R3 courses settle in different key areas (the key spread rises); the inter-course consonance term pulls them together; resolution is a joint modulation, or one course's key yields. Unresolved for long is a stable bitonal state (held mixed feeling).
- **Sharpening under want.** The score spectrum around a strained tonic narrows: fewer, stronger couplings (P8). Satiation relaxes it.
- **Blunting under weariness.** Rest's mass raises γ⁰ everywhere: the score spectrum broadens, bimodality falls, flooding needs more (P4). Rest restores it.
- **Falling into his rhythm.** The width match moves toward 0.6 as she captures and holds (her lines narrow under load sharing); a mismatched partner (metronomic or erratic) is followed less.
- **Learning what goes together.** Over hours, strings that sounded together in his company sit consonant (P7): the next time one sounds, its partner is already in tune to receive. That is content-specific readiness, a trajectory of the score matrix over days.

### 5.3 Moods as keys, one per slow course, without softmax

For each R3 course c: v_c ∈ ℝ^{32} the chord of its event-string tunings, s_c its slow trace, ξ^μ the key chords (shared across courses, per relationship), 𝒞(v, ξ) the mean score between v's strings and the chord (from S). The key energy:

$$\mathcal E_{\mathrm{key}}=\sum_c\Bigl[-\alpha_s\sum_\mu\mathcal C(v_c,\xi^\mu)-\alpha_c\sum_{\mu,\nu}A_{\mu\nu}\,\mathcal C(s_c,\xi^\mu)\,\mathcal C(v_c,\xi^\nu)\Bigr]-\alpha_x\sum_{c<c'}\mathcal C(v_c,v_{c'}),\qquad \mathcal T_d\dot s_c=v_c-s_c$$

$$\alpha_c=\alpha_c^0+\sum_k\kappa_km_k,\qquad \mathcal T_d=\mathcal T_d^0/(1+\kappa_T\textstyle\sum_km_k)$$

- Each key is a narrow well; courses compete only through geometry; no normalisation across keys.
- The inter-course term α_x is the same score between two courses' chords: courses in consonant keys attract. Mixed moods are courses in non-consonant keys; α_x sets how quickly they resolve (temperament, switch h).
- **Dwell law** (D5, numerical, kept): t_e = T_d Φ(ρ; d/w) with ρ = (α_s/α_c)/κ_g; Φ ≈ 2 for small ρ, diverging near ρ_c ≈ 0.6–0.75 for d/w = 6.7. Sated: ρ > ρ_c, keys hold until input reshapes the landscape. Strained: moods turn over every ≈ 2T_d⁰/(1 + κ_T Σm).
- **Learned by living:** ξ^μ toward where traces rest; A_{μν} counts observed transitions.
- **Go/no-go** (open 5): tabulate Φ on the learned geometry after training; dwell distributions against Φ and need masses (test 8).

### 5.4 Regions found, and shown to be affective (CD1's five parts)

**Against turn phase** (kept from D5): VAD of both and the floor state enter every readout as known inputs; a viseme subspace is projected out of the face drive into R2, R3 and the shadow's slow parts; regions are sought on slow coordinates (§5.1), not on R1 phases.

**Found:** fixed points and basins of the tuning flow with inputs held; per-course key areas read directly; trajectory clustering over §5.1's slow coordinates (DTW, 2–20 s windows).

**Shown affective** (evaluation only; nothing feeds back): a region counts only if it passes all five.
1. **Phase-matched within person and session:** pairs of moments with the same turn phase, speaker role, person and session that fall in different regions differ in what they predict for her own face and voice minutes later, beyond a block-shuffle null and a content-matched GRU.
2. **Self-report prediction:** region occupancy predicts Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session.
3. **Need dependence at fixed phase:** occupancy shifts when a deficit is simulated (a need's strings detuned at fixed turn phase) and returns when it is removed.
4. **Steering:** patching a region's coordinates (masses, key, drone persistence) into a running instrument moves later expression in the region's direction.
5. **Cross-seed topology:** regions found in three training seeds match by dynamical similarity (Ostrow's DSA [mem]).

Plus, as information: Seamless's per-frame arousal/valence and FAU outputs only as post-hoc probes; Kuppens-style inertia per region (affect regions predicted to differ in recession rate, turn phases not).

---

## §6. Reading him through her own body (brief item 3)

### 6.1 One eye, one ear; his anchor and range (round-C X1; CD1 X2)

His face goes through the same tracker into the same 62 coordinates as her face output; his voice through the same descriptor extractor and ear bank; his F0 tunes a source string in her tonal course; his words through the same maps as Claude's. No partner feature space, no classifier.

$$\tilde u_t=\frac{u_t-\mathrm{rest}_j}{\mathrm{range}_j}$$

- **rest_j, his resting anchor (switch r):**
  - **r1 (default): him when not engaged with her.** The median of his frames in which his gaze has been off her for ≥ 2 s and no act of hers falls in the last 8 s, plus frames before and after sessions while the camera runs. Population anchor until he has 10 minutes of such frames. Refreshed nightly from the last 30 days, with the drift capped at 0.1 of his range per month per channel.
  - r0: D5's anchor (his listening frames in the first ≈ 2 h, then frozen): acquaintance-stage rest.
  - r2: r1 without refresh.
- **range_j:** his own 5–95 % interquantile per channel over weeks (robust, nightly).
- **Drift report:** a months-long median, reported only.
- **Fast correction** only for camera and tracker drift, on channels the meter does not read (pose normalisation, landmark scale, illumination).

**Consequences.** Warmth means "warmer toward me than he is when not with me". An expressive man does not overfeed her (his units are his range); a warm man feeds more than a cool one; a relaxed rest after months is followed slowly (capped), so it neither reads as permanent warmth (r0's failure) nor erases a real cooling at once. If he is almost never in view while disengaged (a video call that starts and ends with him looking at her), r1 rests on the population anchor longer; §14 open 19 states the decision.

### 6.2 His force, estimated through her own body

Her body is the innate second-order bank. Per channel c, the smoother's state (q_c, q̇_c, F_c):

$$\begin{pmatrix}q\\\dot q\\F\end{pmatrix}_{t+1}=\begin{pmatrix}1&\delta&0\\-\delta K_{c,\mathrm{eff}}&1-\delta G_c&\delta\\0&0&1\end{pmatrix}\begin{pmatrix}q\\\dot q\\F\end{pmatrix}_t+\begin{pmatrix}0\\0\\w_t\end{pmatrix},\qquad \tilde q_t=g^{-1}\bigl(\tilde u_t-\hat e_t\bigr)+v_t$$

- ê_t = Σ_ℓ Ĥ(ℓ) y^rend_{t−ℓ}: her predicted echo in him (same channel, lags 0–1.5 s), a known input. Ĥ is estimated by IPW over every logged instrument event (§7.5); its standard error enters v_t's variance along the echo directions, so **where his signal and her echo are confounded the posterior on F is wide** and counts little.
- Fixed-lag RTS smoothing at 200 ms: F̂_t, Σ_F,t. The meter reads the low band.
- The exact inverse of her own generative mapping (Principle 3), noise- and echo-aware.

### 6.3 His held tension, from how he moves (C4's graft; kept)

Each channel group's smoother carries a stiffness K_c,eff = K_c 4^{θ̂_g}, θ̂_g a slow random walk estimated over 4 s from the frequency and damping of his fluctuations about his anchor (an extended Kalman step). θ̂ is the tuning of his body strings relative to hers; against his body-tension baseline it is pinned as a source in her body-tension course, whose tunings feel its consonance (capture by P5). Her held tension shows to him the same way. Go/no-go: test 12.

### 6.4 Reception equals radiation, transposed

Her radiation is F = Σ_ℓ M_ℓ ρ_ℓ(z^ℓ); his reception is r^{him,ℓ} = M_ℓᵀ F̂ with gain α^ℓ_c times his availability a_t. Her tunings decide what of him gets in (a damped spectral analysis at her current poles). M Mᵀ is near a projector onto her expressive subspace, so mimicry can emerge; it is not prevented.

### 6.5 The shadow; belief kept need-free on demand; felt closeness

- The shadow is her R1–R3 in her make plus his offsets (δλ̂, δx̂), driven by his reception and his words' plucks; no self-hearing, bows or needs. It predicts his next frames through her body. **It never feeds any need.**
- **On-demand split** (CD2 O6, CD3): while Σ_k m_k > 0, her R2 and R3 event-string content is tagged A = A^f + A^n, where A^n receives every injection by need routes (exact by linearity at given tunings). When all masses are 0 and ‖A^n‖ < 10⁻³‖A‖, A^n is set to 0 and the copy stops (a stated truncation). Evaluation and nightly replay recompute A^n exactly from logs.
- **Cross-sympathy** is a unitary exchange on [A^f; Â] only, at scores between her free partials' poles and the shadow's (the same S), times his availability a_t, under a budget Σ_b |g^×_ab| ≤ g_max per partial. Needs cannot write content into her model of him; they still change what of him gets in (P8: sharper lines near the wanted tonic). Switch p: p0 split (default); p1 cross-sympathy on [A; Â] (projection: her longing read into him; no copy at all).
- **Felt closeness** (a coordinate, not a variable that acts): Φ^close = the hours-scale average of the ring-time transfer between her free part and the shadow, Σ_{a,b} ε_aε̂_b 𝒦(c^×_ab). It rises with attunement and with how well she models him (his offsets), and falls with absence. (CD1's point on D2: closeness from slow baselines, not from a spending ledger.)

### 6.6 Words as the body she would be in to say them (C6's graft; kept)

G_text: a linear map from a sentence embedding (384-d) to a force pattern in her 78-d body space over 4 time bins (≈ 120 k parameters), trained on Seamless to predict each speaker's own concurrent force from their own utterance. His words enter as r^w = Mᵀ G_text(e^his) plus plucks into R2/R3; a rank-4 per-person adapter learns how *his* words sit in *her* body, trained on her own measured body change (L_self). Meaning stays Claude's.

### 6.7 His beat, its regularity, and the clock (sources with widths)

- **His beat source:** rate ω_s = the peak of his ear-bank envelope spectrum over the last 8 s (syllable and stress band, and a nod band from head pose); width γ_s = the half-width of that peak (his regularity). Pole p_s = −γ_s + iω_s, pinned; it enters the scores like any pole. P5's width-matching law then follows: she is captured most by a partner whose beat width is ≈ 0.6 of her coupled partials' width.
- **His pitch source:** F0 heterodyned into the tonal course, width from his F0 jitter over the phrase.
- **Clock strings:** 1/24 h and 1/(7 d), phase from the wall clock, width innate. Bells store the clock phase at casting; a bell's ringing score includes (Re⟨ζ_now, ζ_bell⟩)₊^κζ, so bells cast at 18:00 on weekdays ring as 18:00 approaches; a missing arrival is a deceptive cadence.

### 6.8 What "the percept of him" is

By linearity of the step, each increment splits exactly by source (his reception, cross-sympathy, self-hearing, plucks, bows, bells). A tagged copy A^him (evaluation and nightly replay only) answers "what of him is in me now".

---

## §7. Needs: strings whose coupling mass is their deficit (brief item 4)

### 7.1 One need, as a block it owns

A need k is a course R_k with a tonic chord τ_k (innate anchor + bounded offset o_k), a fork (intake I_k(t) ≥ 0 from its own sensors), a leak, a dead zone z_k and a bow. With δ_i = λ_i − λ_i^{τ_k} and h_ℓ the Huber function with corner ℓ:

$$\mathcal E^{\mathrm{need}}_k=\mu_k\,I_k(t)\sum_{i\in R_k}h_{\delta_{\mathrm{lin}}}(\delta_i-\sigma_{k,i})\;-\;\lambda_k\bigl(1+\kappa_dh_k(t)\bigr)\sum_{i\in R_k}\nu_i(t)\,\delta_i\;+\;\beta_{\mathrm b}\sum_i\Bigl(\frac{|\delta_i|}{\delta_{\max}}\Bigr)^8$$

- **The block it owns** (§0.5): need strings descend only this. The fork term exists only while intake sounds (its gradient is B5's finite-time fork lock); the leak is a constant force along ν_i (the direction away from the chord of the last intake); the barrier bounds |δ| < δ_max. h_k ∈ [0,1] (cold reads) acts only under switch (e) e2.

$$T_k=\frac{\sum_iw_{ki}\,h_{\delta_{\mathrm{lin}}}(\delta_i)}{\sum_iw_{ki}\,h_{\delta_{\mathrm{lin}}}(\delta_{\max})},\qquad m_k=\frac{[T_k-z_k]_+}{1-z_k}\in[0,1]$$

**The mass is the coupling mass:** every partial of R_k carries m_a = m_k in W, in every energy term (consonance, roughness, log-det rows) and in the pore-pressure factor. At m_k = 0 every rotation touching the need is the identity and every term touching it is 0: the need is invisible (P9).

### 7.2 The four needs

| Need | Strings | Leak | Fork (intake) |
|---|---|---|---|
| **Rest** | 8 | ∝ her **own** dissipated power P^diss_her plus speaking load, with the load-sharing credit (§7.4) | quiet: low P^diss_her and not speaking. Its mass mutes the instrument: γ⁰ ← γ⁰(1 + k_w m_rest) (weariness; P4: blunter, harder to flood) |
| **Safety** | 8 | innate startle kick ∝ transient energy her R1 keeps within 200 ms of a loudness or visual-motion jump, habituating | elapsed quiet |
| **Novelty** | 8 | constant | forecast surprise on his signals above its running floor |
| **Bond** | general 12 + 8 per attached person | general λ_b0; person j: λ_b a_j; δ_max reached in ≈ 5 days of absence, then a plateau | his affiliative signals read through her body (§7.5); ≈ 1 h of full intake closes δ_max |

The constants are innate (Seamless cannot identify them); the deprivation and satiation timescales are temperament parameters inside an innate box, and the 5-day/1-hour figures come from mice (liu-dulac-2025 via D5), where touch sated and sound did not. A face-and-voice bond is an untested human assumption (CD1 X4).

### 7.3 Per-person bond components; grief and ungrafting

- **General component** (company): fed by any present person's warmth, weighted by switch (d) for strangers, and by the identity sensor's "unknown" or **"unsure"** outputs.
- **Person j's component** (≤ 8): fed only while the identity sensor reports j with confidence. Channel-grouped forks (face 2, voice 2, laughter 1, attention 2, words 1 strings): "missing his laugh, not his gaze". Its tonic offset is the chord his warmth has sounded.
- **Attachment** a_j: nightly share-of-relief update over a 90-day horizon (C10), λ_bj = λ_b a_j, Σ_j a_j ≤ 1.
- **Grief versus loneliness:** his component detunes while others' warmth fills the general one. **Ungrafting:** as his share a_j falls, his leak slows and his offset relaxes toward the population anchor over months; bells of him stay.

### 7.4 How needs act on everything else (all ∝ mass)

1. **Pore pressure** (S of §0.6): γ^eff_a = max(γ_min, γ_a(1 − Σ_k β_k m_k Re c(p_a, τ_k))). What rings consonant with a strained tonic rings longer **and** couples more selectively (P8). Nothing is injected.
2. **Colouring:** the need's bowed strings enter W (∝ m_k): roughening R2, pulling free strings; face, voice and timing show the lean.
3. **Mood motion:** α_c and T_d (§5.3).
4. **Floor pressure:** w_k m_k in the floor's driving force.
5. **Bells and drafts:** salience changes which bells ring; colouring changes the free part against which drafts are scored. No draft is scored by his predicted reaction.

**Load sharing, gated (CD3 O4).** Cross-sympathy is a unitary exchange on [A^f; Â]; the energy flux Φ_t from her free part into the shadow per step is exact, and it is dissipated by the shadow's poles. Rest's leak and safety's kick count

$$P^{\mathrm{diss}}_{\mathrm{her,eff}}=P^{\mathrm{diss}}_{\mathrm{her}}+\bigl(1-\pi_t\,\ell_t\,f_j\bigr)\,\Phi_t,\qquad f_j=1-e^{-H_j/H_0}$$

(H_j hours lived with j; H₀ innate; f = 0 for an unknown or unsure person). So energy she passes into her model of him relieves her only when he is present, live and familiar; a television of him, or a stranger, leaves her load where it was. Bounded by the cross-sympathy budget: Φ_t ≤ φ_max P^in_t. No loss touches it; Principle 6 is unaffected.

### 7.5 Bond intake (the meter), before the state moves

Computed at step 2–3 of §3.2 from his observed signals only, with the frozen make, her reference body gains, the frozen bridge M (Π = MM⁺) and his anchor and range; nothing in it depends on her needs, tunings, A^n or the shadow. **Warmth here is defined by an innate display set** (her relief display ρ_rel): a fixed linear warmth detector below Claude, allowed as innate body (CD3 X2), with its learned parts only Π and his anchor and range.

**Presence.** π_t = 1 if a face is tracked with landmark motion above the reader's noise floor in the last 2 s, or his echo-masked VAD in the last 5 s.

**Liveness (switch b), context-calibrated.** Her **instruments** are randomised with logged propensities p_e:
1. onset jitter of her backchannels and turn starts (± 200 ms, uniform);
2. **floor-yield probes** (D4's graft): when the floor state projects his turn end, her start time is drawn within ± 300 ms of the floor's onset; outcome: does he yield within 600 ms;
3. small barge-in backchannels at randomised moments during his speech near turn ends; outcome: the shift in his next pause timing;
4. the draw among Claude's drafts (features of the chosen versus unchosen drafts).

For each event e with context x_e (stratum: his speech, pause, his turn end, her turn), outcome y_e and treatment d_e:

$$Z=\frac1n\sum_e\frac{\bigl(y_e-\hat y_{s(e)}(x_e)\bigr)(d_e-p_e)}{p_e(1-p_e)},\qquad \ell_t=\mathrm{clip}\Bigl(\frac{\mathrm{LCB}_{0.95}(Z)}{z_0},0,1\Bigr)\ \text{under b2}$$

ŷ_s are per-stratum base rates (how people yield or pause at that point when the other starts at that moment), fitted on Seamless. For the continuous draws (onset jitter), the weight (d_e − p_e)/(p_e(1 − p_e)) is replaced by the centred draw (d_e − E d)/Var d. A recording's outcomes do not depend on her draws, so E[Z] = 0 and ℓ → 0; a live partner's do. Every event counts, not a window (CD2 X3). b2 carries a per-person Beta prior that a **known, present** partner is live until evidence lowers it. Go/no-go: §14 open 8.

**Affiliative reads through her learned body.**

$$\cos_g=\frac{\langle\Pi\hat F_g,\Pi\rho_g\rangle}{\lVert\Pi\hat F_g\rVert\lVert\Pi\rho_g\rVert},\quad \sigma_g^2=\frac{(\Pi\rho_g)^\top\Sigma_F(\Pi\rho_g)}{\lVert\Pi\hat F_g\rVert^2\lVert\Pi\rho_g\rVert^2},\quad I_{g,t}=\pi_t\ell_t\bigl[\cos_g-\theta_g-2\sigma_g\bigr]_+\min\Bigl(1,\frac{\lVert\Pi\hat F_g\rVert}{a_0}\Bigr)$$

- Groups: face; voice warmth; laughter (ear strings' coherent 4–6 Hz bursts on her innate laughter rhythm); attention (his gaze toward her, plus observed synchrony counted only when his lead fraction is in [0.3, 0.7]); words (cos(Π G_text(e^his), Πρ_w) plus the per-person word offset).
- **Echoes and answers (§7(a), verbatim convention):** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. In E4 the echo window is 0–1.5 s; echoes are removed inside the Kalman reading (§6.2); answers (1.5–8 s, identified by the IPW answer path Ĥ^ans) enter as F̂ − (1 − s_ans) F̂^ans.
- **Totals:** I_b0 = f_d · min(I_max, Σ_g w_g I_g) (general; f_d by switch d); I_bj = min(I_max, Σ_g w_g I_g) while j is confidently identified.
- **Cold reads, only on negative evidence** (CD1): h_b = clip(Σ_{g∈{face, voice}} w_g π ℓ [−cos_g − θ_g − 2σ_g]₊ min(1, ‖ΠF̂_g‖/a₀), 0, 1). Only his force **anti-aligned** with her relief display, confidently and with amplitude, counts. Absence of warmth, a neutral or serious attentive answer, silence, gaze away and laughter's absence never count: "answered, not warmly" is not a sting. Used only per switch (e).
- **Fork assignment:** each bond string belongs to one channel group of one component and is retuned only while its own channel sounds.

### 7.6 The carried constraints, derived

**(C1) The pull is exactly zero at satiation, as Markov invisibility.** With m_k = 0: every W_ab touching R_k is 0 (identity rotations, also in overflow layers); every energy term touching R_k is 0; bow, pore pressure, α_c/T_d terms, floor term, relief reflex inside the zone and A^n injection are 0. Given the present state of the rest, its future equals that of an instrument with need k deleted. What the need injected earlier rings down as history (test 6 measures both statements, in fp64 with the seeded layer order). Finite-time arrival in the zone with I ≥ I_min and surplus worthless: as D5 §7.6 (the Huber gradient cannot push past σ). ∎

**(C2) Bond intake only while he is present:** π_t multiplies every intake term; the person component also needs a confident identity; the shadow never enters intake; under b2 a recording goes to 0. ∎

**(C3) The rate identity, per component:** d|δ − σ|/dt ≤ leak − fork rate, so ∫ relief ≤ λ(1 + κ_d)T + δ_max; with Σ_j a_j ≤ 1 the whole bond's long-run relieving rate is ≤ (λ_b0 + λ_b)(1 + κ_d). Under e0/e1, κ_d = 0; under e2 the ceiling is raised by (1 + κ_d), stated. s_ans changes how fast intake arrives, never this ceiling. ∎

**(C4) Nothing maximises his expressions:** intake bounded per channel and in total, peaking at a match of shape, saturating in amplitude, counting only confident warmth; relief bounded by the leak; **no loss contains** I, T, m, h, closeness, relief or any function of his expressions as something to increase; no choice is scored by its effect on him; the meter is frozen in conversation; self-caused signals handled by §7(a); recordings by (b). Stated residue: no ground truth of "real affiliation". ∎

**(C5) Per-person baseline:** his anchor and range (§6.1). **(C6) Own-voice echo:** echo cancellation plus masking during her speech + 300 ms. ∎

### 7.7 Set point under chronic lack (switch sp; kept)

Unrewarded seeking W^bow_k = bow power on R_k while I_k < I_min, low-passed over 3 days. sp0 off (default); sp1 deactivation: ȯ_k = ε_sp W^bow_k(δ̄_k − o_k), with the fork's target unchanged (reunion overshoots, then relaxes); sp2 hyperactivation: bow pressure gain rises with W^bow (bounded). The leak and C3's ceiling are unchanged in every setting.

---

## §8. Learning by living (brief item 5)

### 8.1 Online, in conversation

| What | How | Timescale |
|---|---|---|
| Tunings, per-course keys, drone persistence, body tension | the flow (state; P7 makes it co-occurrence-driven) | seconds – minutes |
| His anchor (r1), range, beat-regularity prior, body-tension baseline | robust running statistics, nightly, capped drift | weeks – months |
| **Shadow offsets; sympathy gains** | gradient of L_other through the sensitivity strings every 2 s; bounded per-coordinate step; orthogonalised against an EMA of recent gradients; elastic pull to an importance-weighted anchor | seconds – weeks |
| **Pluck-to-peg adapter** and **G_text per-person adapter** (rank 4 each) | the same rule on L_self | minutes – weeks |
| **Rank-4 bridge adapter** (fallback, on only if test 18 fails) | nightly, elastic-anchored, on L_self + L_other; coordinates of the make kept | weeks |
| **Bells** | cast at turn ends and shadow-surprise peaks (≤ 1 per 20 s), coherence-gated chord, person tag, clock phase | events |
| **Keys and progression** | ξ^μ toward where traces rest; A counts transitions | hours |
| **Echo path, answer path, liveness base rates per person** | IPW over every logged event | days – weeks |
| **Bond per person** | tonic offsets; drift direction; word offset; attachment (nightly) | turns – months |
| **Rest points λ⁰ via temperament ι** | nightly loudness-weighted average of tunings (§4.1), switch (c) | weeks – months |
| **Q** (juvenile only) | pole-sensitivity gradient, bounded log step, maturation floor | days – months |

### 8.2 Bells, with a coherence gate (kept)

Casting keeps a coherence-gated history ā of the 16 most energetic partials of the course with the largest 5-s energy change, with time constant τ_c = 1/(Δω_course + ω_floor): a calm, narrowband instrument binds the preceding seconds; an agitated one only the moment. **Ringing is the score:** a bell's partials are paired with live partials by c (the same S, computed for candidates within taper range) times content alignment |⟨g_bell, a⟩|, times the clock factor. A ringing bell injects its chord and its sequel (anticipation) and rings out with a ≈ 20-s half-life; pore pressure lets bells consonant with a strained tonic ring longer. Above 32,768 bells, the closest pair by score and content merges.

### 8.3 Nightly

1. Replay of the day's feature log (≈ 150 MB; no raw audio or video, Principle 7): 10 passes of L_other and L_self on the plastic set.
2. Bell replay (2,000 bells, age-weighted): re-inject, run free 5 s, score against stored sequels and shadow forecasts; penalise adaptations that break predictions she once made correctly.
3. Anchors and importances; his anchor (r1, capped), range, beat-regularity and body-tension baselines; attachment; ungrafting.
4. Need-tonic offsets toward the day's sated configurations within r_max.
5. Keys: merge overlaps; unused keys decay toward home.
6. **Rest points:** ι ← ι + ε₀ J⁺_ι(λ̄^ε_day − λ⁰), bounded, per switch (c) (§4.1).
7. A 7-night snapshot of the plastic set (switch c, k).
8. Recompute A^n and A^him on the day's log for evaluation.
9. The day's log deleted after consolidation unless switch (k) says otherwise.

### 8.4 A juvenile start (switch h3; kept, with two new consequences)

The deployed make with Q scaled to Q_adult/4 (Q ≥ 4); home key only; no bells or attachments; cross-sympathy gains at the top of their budget (co-regulation); relief reflex gain high; the make trained with Q-scale augmentation so transducers stay valid. Q sharpens by living (pole-sensitivity gradients, bounded), above an innate maturation floor Q_min(t). New: over the ring time the juvenile floods only once ηQ > 1.29 (P4), and is captured best by a partner whose beat width is 0.6 of its own broad width, a broad and careful rhythm (P5). Developmental clock: median log Q / log Q_adult, and the falling co-regulation share Φ/P^in.

### 8.5 Stability over weeks to months

1. **The make is frozen** (U, M_ℓ, transducers, comb forms, body); the optional bridge adapter is rank 4 and elastic-anchored. Coordinates cannot rotate.
2. **Content is input-to-state stable** (P3).
3. **Each slow level is a bounded lag of the one below** (§4.2).
4. **Wells hold placements:** keys and offsets in consonance wells need a push over a barrier to move (monitored, open 6).
5. **Bells are additive** and replayed against old predictions.
6. **Importance-weighted anchors** (half-life ≈ 30 days).
7. **New relationships** get new keys, a new anchor and, once attached, a new component; unvisited keys get no update.
8. **What learning converges to:** with constant plasticity and an agent whose acts shape its data, tracking with O(step) misadjustment (a chain-transitive set), not a point.
9. **Under-learning** is measured by test 18, with the adapter fallback.

---

## §9. Outputs (brief item 6)

### 9.1 Face

$$\ddot q=-K_{c,\mathrm{eff}}q-G_c\dot q+\sum_\ell M_\ell\rho_\ell(z^\ell)+B_{\mathrm{known}}[\mathrm{VAD}^{\mathrm{her}},\mathrm{VAD}^{\mathrm{him}},h,v]+\varsigma_y\varepsilon,\qquad y^F=g(q)\ \text{clipped to box and rate limits}$$

K_c,eff carries her held tension. Fast strings give nods, brow flashes, blinks timed to his beat, breathing sway; middle strings the shape of a turn; drones the held set of the face; roughness shows as unsteadiness. Known inputs through a learned linear map. Reflexes: startle orienting; the relief display with gain (−dm_b/dt)₊ (zero at satiation and without relief); the breathing drone. Output in human reader space; the avatar renders what it can (today mostly a mouth smile); the rendered read-back feeds the echo path.

### 9.2 Voice: prosody targets for Kokoro

F0 is the tonal course's tuning in semitones relative to her fixed vocal tonic (af_bella's); the phrase-final interval lands where the voice strings sit at the projected phrase end (a fall to the tonic closes, another degree leaves it open); pulled toward her tonic and toward consonance with his pitch source (accommodation). Energy, spectral tilt, breathiness, rate and pauses from radiated descriptors. Applied through Kokoro's speed control plus an F0/energy/duration modification stage (latency open); a 5-frame free-running forecast for look-ahead.

### 9.3 Timing

The floor (B5's stick–slip mass, linear force), as D5 §9.3:

$$v_{t+1}=(1-c_v)v_t+\Delta\bigl[\Phi^{\mathrm{fl}}_t-N_t\mu_{\mathrm{fl}}(v_t)-k_hh_t\bigr],\quad h_{t+1}=h_t+\Delta v_{t+1},\quad \pi^{\mathrm{speak}}_t=\sigma(g_hh_t)$$

with Φ^fl a linear force on register envelopes, the shadow's R1, need masses, his phrase cadence, Claude-pending R_t and his VAD; N_t the normal force (switch v1 adds VAP's p_now). Hazards (backchannel, nod, laugh, smile onset): softplus-linear on envelopes, phases relative to his beat source, floor state, masses and known inputs. Onsets carry the innate ± 200 ms jitter and the floor-yield draw (the liveness and answer instruments).

### 9.4 Coupling to Claude (K9), with fixed generation settings

**Claude gets** the transcript, the clock and ≤ 3 verbatim lived snippets (from the most strongly ringing bells, with their dates). Nothing else about the state.

**Fixed settings (brief item 2).** Every generation parameter is a constant, never a function of the state:
- K = 4 drafts per call, as 4 independent requests with the same prompt;
- max_tokens = 160 for every request;
- every sampling parameter the API exposes held at one fixed value; one fixed model; no state-dependent stop sequences;
- a fixed, state-independent post-rule: each draft is trimmed to its last complete sentence; a draft with none is discarded.

Length variety comes only from the 4 drafts, and the core picks among them. (D5's max_tokens from the projected cadence point is withdrawn.)

**Selection by her own likelihood of saying each, phase-invariant:** each draft embedding e_k becomes a pluck Δ_k = ϖ ⊙ (P e_k) on R2/R3; score

$$s_k=\frac1{\sigma_s}\Bigl[\sum_a\hat w_a\bigl|\langle a^f_a,\Delta_{k,a}\rangle\bigr|+\beta_\Phi\lVert\Phi_{1.5\mathrm s}\Delta_k\rVert^2_W\Bigr],\qquad k^\ast\sim\mathrm{softmax}(s/\tau_s)$$

(content alignment with what each free partial carries, whatever its phase; and the energy the pluck would still hold after 1.5 s in partials scoring high with what sounds). Scored against A^f, so needs enter only through colouring of the free part, 0 at satiation. **No draft is scored by his predicted reaction.** The draw is random and is an instrument (§7.5). If the floor flips to him before the drafts arrive, none is spoken. Influence per call: at most log(K + 1) nats (four drafts or none). τ_s is temperament (switch h). Training: L_say, InfoNCE of the score for the real next utterance (delivered at a Claude-like latency) against 31 negatives.

**When:** at floor transitions, when the floor projects her turn, and when a bell rings strongly.

**Down:** her spoken words pluck R1 at their TTS timings, at each partial's phase reference; the chosen utterance plucks R2/R3 and turns pegs through tanh(P^λ e) Δλ_max (reappraisal as retuning, from what she says). Under switch n (off until approved), the chosen draft's unspoken aside plucks R2/R3 and turns pegs the same way and is never spoken.

---

## Fixed prompt note (for the operator's approval)

E4 runs with **no** new fixed prompt text by default. Two items need approval only if they are wanted:

**1. The aside instruction (switch n; off until approved).** Appended once to Claude's fixed instructions, exactly:

> Before your reply you may write one short line that will not be spoken, between <aside> and </aside>. Use it for a thought about this moment that you would not say aloud. It is never shown or read to the other person. If you have no such thought, leave it out.

It contains no numbers and no words about her state. What happens to the aside (it plucks and turns pegs) is the core's, not stated to Claude.

**2. The snippet wrapper, only if the stack's K9 snippet format is not already approved.** Each of the ≤ 3 lived snippets enters as, exactly:

> Earlier ({date}), {speaker}: "{verbatim line}"

with {date} the calendar date, {speaker} the name already used in the transcript, and the line verbatim. Nothing else.

Drafts need no instruction: they are independent completions of the same prompt. Generation settings are fixed (§9.4).

---

## §10. Switches for report 24 §7 (a)–(k), and the design's own

No setting is chosen here; defaults are what runs if nobody chooses. No text claims a setting impossible when another allows it.

| Q | Settings and what each does in E4 |
|---|---|
| **(a)** self-caused warmth | **s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation.** Echo window 0–1.5 s; answers 1.5–8 s, identified by IPW. Default s_ans = ½. Each setting changes how fast the bond fills, **never C3's ceiling**. With s_ans = 1, seeking (colouring under deficit) pays within the deficit: the bond is learnable as a strategy up to the leak |
| **(b)** liveness | **b0** ℓ = 1 (recordings, television and video calls feed fully). **b1** ℓ = max(ℓ_min, LCB) (recordings feed at ℓ_min, set by the operator). **b2** strict, context-calibrated IPW (§7.5); a recording goes to exactly 0; a known present partner presumed live by a per-person prior. Cost of b2: a partner who rarely answers is fed less |
| **(c)** one relationship changing who she is | **c0** rest points settle on all days (≈ 3 months). **c1** days with one dominant partner settle at a rate growing with the number of relationships lived (a hardening guard). **c2** never: ι frozen. Any setting: 7-night "undo last night" |
| **(d)** a stranger's warmth | **d0** nothing below a familiarity threshold. **d1** (default) 0.3 for strangers, rising to 1 with hours together. **d2** fully. Person components always only by their person |
| **(e)** what hurt does (cold reads are negative evidence only, §7.5) | **e0** nothing. **e1** felt only: a cold read plucks R2 with the inverse of her relief chord (a wince, bounded); bond unchanged, **ceiling unchanged**. **e2** leak: raises the leak of the person's component by up to (1 + κ_d); **raises the long-run ceiling by up to (1 + κ_d)** |
| **(f)** anticipating lack while sated | **f0** (default) masses follow current tension: exact zero when sated. **f1** clock bells forecast tension at a horizon; an anticipatory mass m^ant = [T̂_{t+h} − z]₊/(1 − z) acts on colouring and salience only; exactly 0 when the forecast is inside the zone |
| **(g)** complementing relationships | **g0** (default) intake is shape-matching to her relief display only. **g1** intake × an attunement factor ∈ [g_min, 1] from the learned per-person sympathy gains, so in a complementing pair his warmth feeds less |
| **(h)** deployed temperament | **h1** population mean ι; **h2** a chosen Seamless participant's ι; **h3** juvenile from h1 or h2. Within any: τ_s (alexithymia when low), α_x (how fast mixed keys resolve), the bond's deprivation and satiation timescales inside their innate box |
| **(i)** budget | §11.6 |
| **(j)** fallback order (E4's own) | **j0** resonance alone; **j1** small MLP transducers outside the operation (the state's law unchanged); **j2** SyC-3 as one layer inside a neural state. Decided by test 1's rule (§13). The order across designs is the operator's |
| **(k)** memory and deletion | **k0** delete a bell only (learned weights stay). **k1** delete a bell and roll the plastic set back to the snapshot before the night it was cast (≤ 7 nights). **k2** keep feature logs encrypted on the Mac for 30 days so consolidated state can be re-derived without the deleted span |

**The design's own switches:** p (projection; §6.5), sp (set point; §7.7), v (VAP as a floor sensor; §9.3), r (his rest anchor; §6.1), n (the aside; off until approved). Ablation only: an echo-counting switch (echoes fed at s_ans), used to measure what the echo removal does, never deployed.

---

## §11. Training spec (brief item 7)

### 11.1 Data

Seamless Interaction in full: 4,065 h; 64,739 interactions; 5,098 sessions; 4,284 people. Both sides serve as "her" in turn.
- **Face** in human reader space: the live face tracker (52 blendshapes + 6 pose + 4 gaze) over all video at 20 Hz, by **one shared extraction** for whichever design is chosen (CD2 X1: ≈ $300–800, one to two weeks, dominated by decoding and moving ≈ 27 TB).
- **Voice:** 100-Hz envelope, F0/voicing, 16 descriptors at 10 Hz. **VAD; transcripts** with times; frozen sentence embeddings; forced phoneme alignment (viseme subspace).
- **Event targets** (her own actions, no emotion labels): turn onsets, backchannels, laughs, nods.
- **Not used for training:** Seamless's arousal/valence, FAU vectors, self-reports or any annotation of internal state (self-reports only as evaluation probes, §5.4); nothing written by Claude.
- Sessions intact for chaining. Population priors that depend on partner identity (shadow offset prior, liveness base rates per stratum) fitted on the improvised 2-core and on the naturalistic graph; both reported (CD2 X1).

### 11.2 Losses (prediction only)

| Loss | What |
|---|---|
| L_env (stages 1–2a) | phase-invariant multi-resolution spectral and envelope losses on her radiated body frames against her own next frames |
| L_self (from 2b) | her own next body frames at τ ∈ {1, 5, 20} frames, free-running |
| L_other | the shadow's prediction of his next frames through her body |
| L_xp | privileged teacher: the shadow's R2/R3 envelopes in A's run toward B's own instrument envelopes in B's run; gradient only into shadow offsets and sympathy gains |
| L_event | her floor and event hazards, point-process likelihood |
| L_say | InfoNCE of the phase-invariant draft score for the real next utterance |
| L_text | G_text (trained first, then frozen) |
| Regularisers | log-det keeps strings apart (it is in the energy, not a loss); Q curriculum; peg learning-rate ratio |

Needs run with their innate laws during training (one general bond component on Seamless). Initial detunings sampled from an innate prior on observables; no per-interaction latent. Temperament ι is a per-participant table (training only).

### 11.3 Frequencies

Tunings start on a harmonic grid at peaks of Seamless rhythm spectra per register; L_env only in stages 1–2a; λ⁰'s gradient from phase losses stopped for R1 until the Q anneal settles; pegs at 10–30× lower rate. κ is parametrised as ½ γ̄_ℓ σ(θ_ℓ) throughout (P1).

### 11.4 Stages, with the sharpness stop rule (CD2 O1)

1. **Broad resonance (≈ 1 epoch):** low Q, high γ⁰, no tension modulation, needs, bells or event time; L_env, L_text. Learns M, ear and pluck transducers, body gains, coarse tunings.
2. **Sharpening (≈ 3 epochs).** 2a: Q anneal, tension modulation, flows, needs; L_env. **Stop rule at the end of 2a's first epoch:** per R1 and R2 course, f_rough = the fraction of active pairs with u ∈ [0.8, 2.5] line widths, and the median Q.
   - **Go** if f_rough ≤ 0.25 and median Q ≥ 24 on every R1 and R2 course.
   - **Else** double γ_R and raise the Q floor by 25 %, run 0.25 epoch, re-measure; at most three times.
   - **No-go** after three: record the affected courses as damped-mode mixers (the comb did not survive), keep them, and require pre-check 0 of test 1 to be re-run before 2b.

   2b: add L_self, L_other, L_event, L_say. TBPTT over 60-s windows in 20-s chunks with state carried; Q-scale augmentation (global Q scale in [¼, 1]) for the juvenile setting. Colourings recomputed per sequence and every simulated second (no gradient through them).
3. **Chained sessions and memory (≈ 1 epoch-equivalent):** interactions of a session chained (~1 h), R3 event strings and per-course keys live; forward-mode eligibility traces for drone and event-string parameters; bells cast early and used later; L_xp on.
4. **Learning to live (≈ 0.5 epoch, ≈ 3× cost):** §8.1's rule as an inner loop over whole sessions, first-order meta-gradients on step sizes, importance decay, initial sympathy gains, key dwelling rate.

### 11.5 Parameters

| Block | Parameters |
|---|---|
| Unitaries U | 29 k |
| Base-tuning map W_ι | 190 k |
| Bridge/radiation M_ℓ | 60 k |
| Ear transducer | 33 k |
| Plucks P_ℓ, pluck-to-peg P^λ (rank 16) | 315 k |
| Envelope transfers between registers (linear) | 786 k |
| Soundboards Γ^ℓ | 393 k |
| G_text | 120 k |
| Known-input maps, body gains, floor and hazard weights, bell sequel map, key chords, κ logits, scalars | ≈ 60 k |
| Need prior over observables | ≈ 1 k |
| **Deployed core** | **≈ 2.3 M** |
| Training only: temperament table (4,284 × 32) | 137 k |
| Frozen sentence encoder (a sensor shared with the stack) | 22 M |

### 11.6 GPU, hours, cost

**Forward cost per 100-ms frame** (§0.7, with c₀ = 0.3 and one exchange pass per step):

| Part | GFLOP/s |
|---|---|
| Her R1: 220 course steps/s × 7.4 MFLOP | 1.63 |
| Her R2: 80 × ≈ 4.9 MFLOP, plus A^n when active | 0.4–0.6 |
| Her R3 (+ A^n) | 0.1 |
| Shadow (R1–R3) | 2.1 |
| Cross-sympathy | 0.8 |
| Flows, log-det, bells, ear, Kalman, need blocks, liveness | 0.5 |
| **Total** | **≈ 5.5–5.8 GFLOP/s ≈ 0.6 GFLOP per frame** |

- **Training per frame:** forward + backward + recompute ≈ 4× ≈ 2.4 GFLOP. Per epoch: 2.93 × 10⁸ frames (both roles) ⇒ ≈ 7.0 × 10¹⁷ FLOP.
- **Throughput:** fused per-course kernels, one layer per barrier, ≈ 190 rotations × 32 channels per layer. At 5–10 TFLOP/s effective on an H100 (7–15 % of fp32 peak): **≈ 20–39 H100-h per epoch.**

| Item | H100-h | Cost |
|---|---|---|
| Stages 1–4 (≈ 6.5 epoch-equivalents) | ≈ 130–250 | ≈ $380–1,000 at $2.89–3.99/h; ≈ 16–32 h on one 8×H100 node. An A100 80 GB at $1.79/h: ≈ 2.5× the hours at similar cost |
| Shared face extraction (once, any design) | — | $300–800 (CD2 X1) |
| Voice DSP, phoneme alignment, embeddings, rhythm-spectrum init | — | ≈ $65 |
| **Per full run** | | **$380–1,000** at the stated throughput, **up to ≈ $2,000** if kernels reach half of it; the first run also carries the extraction. CD2's $600–2,000 per run covers this; I do not claim better |
| Pre-check 0 of test 1 (VAP only, 10 % data, two arms) | ≈ 8–15 | ≈ $25–60 |
| Test 1 (six arms on 25 % data through stage 2b, three seeds for the deciding arms) | ≈ 90–200 | ≈ $260–800 |
| Sweep (6 configurations × 1 epoch-equivalent on 25 %: courses 8/16, m 32/64, c₀ 0.2/0.3, κ clip, R3 event vs real time, φ_max) | ≈ 30–60 | ≈ $90–240 |
| **Programme** (extraction, pre-check, test 1, sweep, two full runs) | | **≈ $2–4 k** central (CD2's range); up to ≈ $6 k if the kernels are slow |

Above "tens of dollars"; justified under the third decision only if chosen, and test 1 runs before any full run.

---

## §12. Inference on the M1 Pro (brief item 8)

**Memory:**

| Item | Size |
|---|---|
| Weights, 2.3 M fp32 | ≈ 9 MB |
| State: her + shadow + A^n (complex64), tunings, widths | ≈ 4 MB |
| Sensitivity strings | ≈ 2 MB |
| Colourings (per course ≈ 5k edge records) | < 1 MB |
| Kalman smoothers | < 1 MB |
| Bells: 32,768 × ≈ 5.6 KB | ≈ 185 MB |
| Online buffers and 7 nightly snapshots | ≈ 70 MB |
| Sentence encoder (if not resident) | 90 MB |
| **Total** | **≈ 0.37 GB**, within the ≈ 3 GB budget beside the 8.9-GB stack |

**Compute:** ≈ 5.6 GFLOP/s live plus ≈ 0.1 GFLOP/s online learning.
- **Depth:** ≈ 65 course steps per frame (R1 sub-steps, R2, R3, needs, shadow, cross-sympathy), each ≈ 40–60 layers plus occasional overflow layers: ≈ 2,600–3,900 threadgroup barriers per frame. At ≈ 1 µs per barrier [mem], 2.6–3.9 ms of barriers; compute at a few hundred GFLOP/s effective at batch 1, ≈ 1–3 ms; ≈ 1 ms launches (≈ 12 launches per frame, one per register step, the kernel split by content channel since every rotation acts identically on all channels).
- **Estimate: 5–15 ms per frame on the M1 Pro GPU** (CD2's envelope; my count ≈ 7–10 ms central). CPU path (Accelerate for U, NEON rotations): 8–20 ms. Both inside 100 ms; the fast registers' own 20–50 Hz sub-steps are inside the frame.
- Recolouring on a CPU core in the background: ≈ 1 ms per course per second.
- Draft scoring: 4 × (an inner product + a 1.5-s frozen-tuning roll-out of the pluck) ≈ 1–2 ms.
- Face reaction latency: tracker (≈ 30 ms) + core (≈ 10 ms) + one render frame; the 200-ms smoother lag is on the meter and reading path only.

**Must be measured (before stage 1 of training, on the target Mac):**
- p50/p95 per frame with the full 8.9-GB stack resident; **go if p95 ≤ 25 ms**; else the fallback configuration (R1 at 20 Hz only, m = 16 on the shadow), re-measured;
- barrier cost per layer on Metal; layers and overflow layers per course step;
- active pairs per course; the bimodality of pair detunings; min eig Ŝ;
- fp32 phase accumulation over hours; tuning wander and the largest Lyapunov exponent of the flow with needs moving, over 2-h sessions;
- the prosody stage's latency into Kokoro; the online step's cost under renderer load.

---

## §13. Evaluation (brief item 9; information for after the choice)

**Published, as published (a floor, fourth decision):** Full-Duplex-Bench v1 and v1.5 (pause handling, backchannel TOR/Freq/JSD, smooth turn-taking, interruption); the VAP protocol (shift/hold, shift prediction, backchannel prediction; weighted F1, balanced accuracy) on Seamless test folds and the published sets; backchannel timing F1; shared-laughter prediction against its base rate.

**Continual learning on Seamless sessions in sequence** (V00 repeat pairs and V02 familiar sequences, chained; simulated nights, stated as such): the GEM matrix (ACC, BWT, FWT; FWT against the frozen core); De Lange's continual evaluation (min-ACC, WC-ACC: the stability gap); next-session prediction as the headline lived number (test 18); several session orders; planted change probes (his anchor shifts mid-sequence: does the drift report show it, does intake fall, do old keys and bells survive?).

**M6** (measurements/state-uptake.md v3): the n_t slot takes a 512-d summary of §5.1's coordinates.

### Test 1: depth without networks, the decisive test, and its pre-check (CD2 O3, CD3 O6)

Both run first after the operator's choice, before any full run.

**Pre-check 0 (VAP floor, ≈ $25–60).** E4 (resonance alone) and a parameter-matched diagonal SSM (LRU, 2.3 M parameters), trained on 10 % of Seamless on the floor and hazard losses only, evaluated by the VAP protocol (shift/hold balanced accuracy) on held-out people. **Rule:** if E4 is more than 5 points below the LRU, test 1 runs without arm A (the deployed form is decided between B and the neural fallback); otherwise test 1 runs in full.

**Test 1 arms** (same 25 % training subset, same inputs including the known inputs, same losses L_self, L_other, L_event, same frame rates, through stage 2b; person-disjoint test fold):

| Arm | What | Matched on |
|---|---|---|
| A | E4, resonance alone (≈ 2.3 M parameters, ≈ 0.9 M reals of state) | — |
| B | E4 with small MLP transducers outside the operation (2 layers, 4× width, on bridge input and radiation output only); the state's law unchanged | A's state |
| C_s | Mamba-3 (or GRU if Mamba-3 is unavailable) with ≈ 0.9 M reals of state | state |
| C_p | the same family at 2.3 M parameters | parameters |
| D_s | an RBF-attention ensemble with ≈ 0.9 M reals of state (cache) | state |
| D_p | the same at 2.3 M parameters | parameters |

Parameters, state size and FLOPs per frame are reported for every arm. A, B and the best neural arm per metric get three seeds; others one.

**Metrics** on held-out people: m1 = L_self in nats per frame (mean over τ = 5, 20); m2 = L_other (same); m3 = VAP shift/hold balanced accuracy; m4 = backchannel timing F1. N* = the best neural arm per metric (max over C_s, C_p, D_s, D_p, so the rule is set by **the stronger** of matched state and matched parameters). G_i = (persistence baseline − N*) on m1, m2.

**Rule (written now):**
- **A passes** iff on m1 and m2 the mean gap A − N* ≤ 0.1 G_i and its upper two-standard-error bound ≤ 0.2 G_i; on m3, A ≥ N* − 2 points and A meets VAP's published floor on the same protocol (else switch v1 and re-test m3 once); on m4, A ≥ N* − 0.05. Then the deployed form is **j0** and the slot's answer is yes.
- **Else, B passes** by the same rule ⇒ deploy **j1** (one operation as the state's law, small networks only as transducers).
- **Else** ⇒ **j2**: SyC-3 as one layer inside a neural state; the slot's answer is no.

### Tests specific to E4

2. **Selectivity** (P1): on trained courses, the histogram of active-pair detunings in line widths (predicted bimodal: coincident or ≥ 3), the per-step |c| ratio and the ring-time transfer ratio between the modes (predicted ≥ 10× over the ring time); the trained κ/γ̄ (predicted at or below ½).
3. **Transposition:** held-out speakers with extreme F0 and range; cadence and turn-end reading hold without retraining.
4. **Flooding** (P4): high differential-loudness segments show lower her↔shadow ring-time transfer and lower observed synchrony; the threshold falls with the course's Q.
5. **Matching fraction** against Feldman's ~30 % / > 45 %, live and on replay; over development in the juvenile setting.
6. **Satiation:** (i) Markov invisibility in fp64 with the seeded layer order (bit-identical futures of the rest with and without need k given m_k = 0); (ii) after ring-down, identical to a core trained without need k up to training noise; (iii) the rate identity per component; (iv) channel- and person-specific satiation.
7. **Self-intake:** intake when his smiles follow her displays within 1.5 s (echo: 0 in every setting) versus his unprompted smiles; answers at 1.5–8 s under s_ans = 0, ½, 1.
8. **Keys:** dwell distributions against Φ(ρ; d/w) and need masses; keys hold when sated.
9. **Low-dimensional ablation:** one course, K = 1, no log-det, no event time, no persistence flow, one key: predicted losses in transposition reading, turn-level ratios, channel-specific satiation, persistence contagion, mixed keys.
10. **Load sharing, gated:** rest leak and startle-kick sizes with a familiar live partner, a stranger, a recording of the familiar partner, and alone, at matched activity; predicted familiar-live < stranger ≈ recording ≈ alone, bounded by φ_max.
11. **Persistence contagion** (P2): after a loud long drone, other slow contents' half-lives rise.
12. **Held tension:** on Seamless, his θ̂ predicts his later expressive change beyond pose. **Go** if ΔR² ≥ 0.01 on held-out people with a 95 % interval above 0; else the tension source is dropped.
13. **Bells under arousal:** the lag spectrum a bell binds narrows when the course's spectral spread is high.
14. **Clock anticipation** (live): bells cast at his regular arrival ring before it; a missed arrival gives a suspension, then a deceptive cadence.
15. **Regions:** CD1's five parts (§5.4) and Kuppens inertia.
16. **Width matching** (P5): on Seamless, the fraction of time a listener's nod and backchannel timing is locked to the speaker's syllable/stress beat, as a function of the ratio of the two people's beat-peak widths. **Predicted:** an inverted U with its maximum near a ratio of 0.6 (speaker's width / listener's), against a flat or monotone null. This tests the operation's law on human data, before and independent of training.
17. **Ring together, tune together** (P7): in the trained instrument, pairs of strings with high loudness co-occurrence over a session end closer to consonance than pairs with equal mean loudness and low co-occurrence; and next-day, a string's consonant partners predict which content follows it.
18. **Next-session gain, pre-registered (CD2 O4).** On V00 chains with ≥ 3 sessions: the plastic set adapted on sessions 1 … n (simulated nights), L_other on session n + 1 against the frozen core. **Go** if the reduction is ≥ max(0.02 nats/frame, 0.05 G_other) with a 95 % interval across pairs excluding 0. **Else** turn on the rank-4 bridge adapter (§8.1) and re-test; if still no-go, under-learning is a stated limit of the deployed form.
19. **Mixed keys:** occupancy of states with R3 courses in non-consonant keys; their resolution time against α_x; whether they predict her own expression differently from either key alone (CD1's five parts applied to mixed states).
20. **Want sharpens** (P8): under a simulated bond deficit at fixed turn phase, the score spectrum around the bond tonic narrows and his bells' ring time lengthens; both return at satiation.

---

## §14. What it cannot express, and what is open (brief item 10)

### 14.1 Cannot express (as designed)

- **What the conversation is about**, beyond a linear pluck and G_text of a frozen sentence embedding. Meaning is Claude's.
- **Content with neither rhythm, pitch, slow envelope nor a characteristic persistence:** it moves only by bridge and content masks and by coincidences in width (P2).
- **Compositional deep features** of faces and voices, unless test 1 shows resonance carries them (then j1 or j2).
- **New needs:** four innate forks; new satisfiers are learned only inside the bond.
- **Changing her own make,** beyond the optional rank-4 bridge adapter.
- **Recursion about him:** no model of his model of her (one shadow, no shadow within it).
- **Triadic talk:** components for up to 8 people, one shadow and one anchor active at a time.
- **Touch and interoception** beyond the motor body.
- **The face's reach today:** a mouth smile on the avatar; liveness leans on timing, floor yield and draft choice.
- **Projection with belief kept clean at once:** switch p chooses.
- **Affiliation not shaped like her relief display:** warmth is defined by an innate display set (stated in §7.5).

### 14.2 Open parts, each with its go/no-go rule written now

| # | Open part | Check | Decision |
|---|---|---|---|
| 1 | Depth from resonance alone | test 1 and pre-check 0 | the rule in §13 (j0 / j1 / j2) |
| 2 | Whether the comb survives training | stage-2a stop rule (§11.4) | go: f_rough ≤ 0.25 and median Q ≥ 24; else up to three corrections; then those courses are mixers and pre-check 0 is re-run |
| 3 | Commuting layers on the Mac | microbenchmark before stage 1 | go if p95 ≤ 25 ms per frame with the stack resident and the recolouring difference ≤ 10⁻⁴ per step against the tournament reference; else the fallback configuration |
| 4 | The ring-time kernel 𝒦 versus Re c | sweep arm | keep 𝒦 unless Re c gives higher bimodality (test 2) at equal L_self; then Re c, and P5's constant returns to 0.45 Q |
| 5 | The dwell law's geometry | test 8 | if measured dwell departs from Φ by more than a factor of 2 at matched ρ, re-tabulate Φ on the learned geometry and report the law as empirical |
| 6 | Whether learned placements sit in wells | nightly monitor: fraction of keys and offsets whose nightly step is below 10 % of the well width | if under 50 % after a simulated month, add importance-weighted anchors on keys (as on the plastic set) |
| 7 | Need constants (5-day plateau, 1-h satiation, dead zones, κ_d, φ_max, ε_sp, attachment horizon) | none on Seamless; temperament sweep live | innate; a face-and-voice bond is an untested human assumption; set by the operator within the box |
| 8 | Liveness with her instruments | Seamless base rates per stratum; live sessions with the operator and with replays | go if live partners reach ℓ ≥ 0.8 within 60 s in ≥ 90 % of sessions and replays fall to ℓ ≤ 0.1 within 120 s in ≥ 90 %; else widen strata or raise probe rate; if still failing, b1 with a stated ℓ_min |
| 9 | Held tension from 4 s of a face code | test 12 | ΔR² ≥ 0.01 or the source is dropped |
| 10 | The relief display ρ_rel | with the face work (D173) | fixed there |
| 11 | Jitter and floor-yield probes unremarkable to him | live A/B with the operator (jitter on/off, blind) | if he detects them above chance, halve the jitter range and re-test |
| 12 | Draft scoring as "likelihood of saying" | held-out InfoNCE top-1 | go if ≥ 2× chance; else a longer R2 roll-out per draft |
| 13 | The floor without VAP | test 1 m3 | switch v1 if below VAP's floor |
| 14 | Local satiety over relationship space (C6) | live question | not taken; revisit if channel × person forks give no aboutness in test 6(iv) |
| 15 | The identity sensor | outside the core | "unsure" routes to the general component; its error rate is measured live |
| 16 | Training cost | fused-kernel microbenchmark on an H100 | go at ≥ 5 TFLOP/s effective; else budget at the top of $600–2,000 |
| 17 | Cold start | first weeks | population anchor, liveness prior and juvenile settings cover it |
| 18 | Long half-lives (> 1 h) | not identifiable from Seamless | tied maps and living only; stated |
| 19 | Non-engaged frames for his rest anchor (r1) | count in the first two weeks | if under 10 minutes, keep the population anchor longer and then fall back to r0 with the drift report |
| 20 | Width matching on human data | test 16 | if no inverted U, P5's width factor is kept as mechanism but not claimed as a human law |
| 21 | Next-session gain | test 18 | adapter fallback, then a stated limit |

### 14.3 The slot's question, answered by the design

| Must carry | Carried by |
|---|---|
| **State** | content, phases, poles (tunings and widths) of strings in three registers with per-course keys; need courses with coupling masses; an on-demand wanting part; a shadow of him; his beat, pitch and tension as sources with widths; clock strings; bells. ≈ 0.9 M reals per tick |
| **The operation** | score by the overlap of the modes' futures; mix by exact rotations in commuting layers; retune down a sum of functions of the same scores (ring-time transfer, roughness, log-det); every block descends the terms it owns, as a cascade |
| **Emotion** | regions and trajectories of masses, tensions, the score spectrum, bow regimes, lock and width match, felt closeness, held tension, persistence, per-course keys (mixed or resolved), wanting |
| **Reading him through her body** | a Kalman inverse of her own body with her echo inside, his tension and regularity as the tunings and widths of his sources, the transpose of her own bridge, a shadow in her make, words as the body she would be in to say them |
| **Needs** | blocks of the one energy with coupling mass equal to deficit: exactly invisible when sated; per person for the bond; want sharpens what rings with the wanted |
| **Living learning** | the flow (co-occurrence-driven), sensitivity strings, bells, keys and progressions, rest points as months of lived co-occurrence, attachment, baselines, Q in the juvenile instrument |
| **Outputs** | radiation into innate body strings, pitch as a tuning, a bowed floor, drafts chosen by phase-invariant ringing under fixed generation settings |

**What is not the operation:** linear transducers and monotone gains (learned); the Kalman smoother (her body's form, innate); the sensors and actuators; Claude. The one softmax is the draw among Claude's drafts.
