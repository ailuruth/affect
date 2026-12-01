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
4. **No 766-round chain.** The exchange runs in **commuting layers**: an edge colouring of the active pairs with at most Δ + 1 colours (about 40–60 per course step instead of 766), recoloured with a hysteresis band so no active pair is ever missing, order alternated every step so two steps form a symmetric product. Unitarity is exact; recolouring changes the product by O(g³) [scratch: ×8 per halving of the angle].
5. **"Needs only by descending the one energy" restated** (CD3): every block descends exactly the terms of the one energy it owns; needs own only their own block; the whole is a **cascade** (needs drive the ensemble, never the reverse), not a gradient flow. That asymmetry is what forbids imagined satiety, and it is now stated as such, with the bound on how fast a moving need can raise the ensemble's energy.
6. **New derived properties** that constrain the design: entrainment is strongest to a partner slightly **more regular** than she is (capture peaks at his line width ≈ 0.6 × hers) [scratch]; **want sharpens**: a strained need narrows the lines that ring with its tonic, so they ring longer and exchange more selectively [scratch]; **ring together, tune together**: averaged over seconds, the flow is driven by the co-occurrence of loudness, so strings that sound together come into consonance and keys store what has sounded together [scratch]; rest points, averaged over months, become temperament from lived co-occurrence.
7. **Mixed feelings.** Each slow course has its own key, coupled to the others by the same consonance: two courses in different keys is a mixed state ("glad for him, sad for me"), resolution is their keys converging (CD3's "cannot express a mixture of keys").
8. **Fixed generation settings.** max_tokens, temperature, K and stops are constants. D5's state-set max_tokens (a C11 graft) is withdrawn. Length variety comes only from the K drafts.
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

**Depth.** About 40 layers for R1 courses (Δ ≈ 39 at c_col = 0.3; ≈ 60 at c_col = 0.2 for the hysteresis set), against 766. A layer holds about P/2 ≈ 190 rotations × 32 channels, enough to fill a threadgroup.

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
