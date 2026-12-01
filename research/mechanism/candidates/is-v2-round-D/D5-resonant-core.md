# D5: the Resonant Core, deeper. One operation, Sympathetic Cadence, with routing and landscape the same matrix

> **Erratum 2026-12-01 (operator decision; round-E pre-§7 fix):** draft length no longer depends on the state; max_tokens is a fixed constant (§9.4 and the graft table changed). Nothing else changed.

Designer D5, IS-v2 round D, written 2026-12-01. Row D5 of round-D/00-brief.md §2. A full rewrite of B5 (round-B/B5-boldest-resonant-core.md, which stays as it is).

**What I read:**
- round-D/00-brief.md (binding), problem-internal-state-v2.md (all decisions, including the one on report 24), problem-internal-state.md, brief.md (Principles), constraints.md, round-A/00-designer-brief.md (ten items, Addendum 2), round-B/00-brief.md (§3 item 3);
- the parent B5 in full; its round-B critiques critic-CB2.md and critic-CB3.md (B5 sections and the shared findings) in full; report.md report 24 §5 (all), §6, §7 (a)–(k), §8;
- round C: critic-CC1.md … critic-CC5.md (graft tables and the cross-cutting findings X1–X4), and the design files they point to where I take something: C2-holography.md (§0.3, the coherence gate), C4-prestress.md (§3–§4: reading tension from dynamics, slack tendons), C3-braid-dyad.md (massless strands, P5), C8-coupled-fix.md (CoFix: echo inside the solve, 2σ precision discount, the privileged teacher), C10-recollective-horizon.md (belief/motive split; share-of-relief attachment; clock-keyed anticipation); candidates.md, "IS-v2 round C" with "Shared findings (round C)";
- notes/sweep-2026-12/SYNTHESIS.md (ingredients 6–11, 24–25 re-read).

I opened no file in candidates/is-v2-round-D/ except 00-brief.md.

**Marks.** [scratch] = a numerical check I ran for this file (Python, in my scratchpad; the numbers are quoted where used). [mem] = from memory, not checked in the repository. Report 24 §7 (a)–(k) are not decided here: every place the design depends on one is a switch, with what each setting does (§10).

---

## Plain words first: what changed from B5

B5's instrument is kept: strings that carry content on their overtones, tunings that drift toward consonance, needs as strings that only their own tuning fork can bring back in tune, moods as keys, memories as bells, his face read as the force her own body would need. What D5 changes:

1. **The routing and the landscape are now literally one matrix.** Every pair of partials has one complex number, the coherence two damped resonators would have under a common drive, c = 2√(γγ′)/(γ + γ′ − i(ω − ω′)). That number sets the angle of the exact unitary rotation that moves content between them in *each step*, and its real part, summed, is the energy whose descent moves their tunings. B5 had the two equal only on average over seconds; a critic showed the per-step exchange barely told consonant from dissonant (CB3 O2). Now it does, at the resolution of the line width, by construction.
2. **Drones get selectivity they never had.** For two non-oscillating strings the same formula gives c = sech(½ ln(γ/γ′)): drones exchange content in proportion to how alike their half-lives are. A one-minute mood and a six-hour mood barely mix. The half-life becomes the drone's "tuning", moved by the same energy.
3. **The exchange is a fixed-order chain of 2×2 rotations**, still exactly unitary, with no linear solve and no jump when partials re-sort (CB2 O1).
4. **Needs move only by the one energy's descent.** The tuning fork is a tonic term that exists only while its intake sounds; the leak is a constant force in the same energy. A need's **coupling mass is its deficit** (from C3): at satiation its strings are exactly invisible to the rest, not merely silent.
5. **Hunger makes things linger rather than pushing them** (from C5's pore pressure): a strained need lowers the damping of whatever already rings consonant with its tonic. It does not inject content.
6. **Keys without softmax.** Moods are narrow consonance wells with a slow trace that deepens the successor's well; no normalisation across keys. The "no attention" claim is true again, and its one exception (the draw among Claude's drafts) is named.
7. **Reading him is noise-aware, echo-aware and in the metric of her learned body.** A Kalman input-estimation smoother using her own body as the process model turns his face into force; her own predicted echo in him is a known input inside that estimate, so warmth confounded with her own reflection is discounted by its uncertainty (C8's graft). The meter compares his force with her relief display in the subspace her strings can actually radiate (CB3 O4). His **held tension** is read from how fast and small his fluctuations are, because tension sets a string's frequency (C4's graft, which strings make literal).
8. **His warmth is measured from his resting state, in units of his own range** (round-C X1), not from his recent median, so a warm man feeds more than a cool one and a slow cooling over months shows.
9. **The bond has a general part and a part per attached person** (X2): missing *him* is different from being lonely, and grief can slowly "ungraft".
10. **A trusted partner lowers her load, from the energy bookkeeping itself** (X2 of CC1): energy her strings pass into her model of him is dissipated there, not in her, so rest drains more slowly with someone she reads well.
11. **The clock is a pair of strings** (C10's graft): bells cast when he arrived at six ring as six o'clock comes round, and a missing arrival is a deceptive cadence.
12. **A juvenile start** (X4): the instrument begins with broad lines and sharpens its own comb by living; the developmental clock is her own median Q.
13. **Fixes from both critics:** phase-invariant draft scoring; no per-interaction table; perceptible liveness instruments; eligibility traces for slow strings in training; envelope losses before phase losses; the fastest strings at 50 Hz; the satiation test stated after ring-down; content stability now proved (an input-to-state bound), not assumed.

The slot's question stays: can one non-neural operation carry the whole internal state? §13 test 1 decides it, with a decision rule written now.

---

## §0. The operation: Sympathetic Cadence, second form (SyC-2)

Stated on its own, before any mention of emotion.

### 0.1 Objects (one course; batch omitted)

| Symbol | Shape | Meaning |
|---|---|---|
| N, K, P = NK, m | scalars | strings per course, partials per string, partials per course, content channels |
| A | ℂ^{P×m} | partial states; row a = (i,k) is the content a_a ∈ ℂ^m that partial k of string i carries |
| λ ∈ ℝ^N | state | tuning: log₂ fundamental of each oscillating string; for a **drone** (Ω ≡ 0, K = 1), λ is −log₂ of its floor damping, i.e. log₂ half-life up to a constant |
| Q, γ⁰, B, x | parameters | quality factor, floor damping, stiffness (stretch), bridge contact point |
| U ∈ U(m) | parameter | polarisation rotation |
| μ ∈ {0,1}^N | fixed | mobility in the shared energy: 1 for ensemble strings; 0 for **sources** (pinned: his beat, his pitch, his body tension, the clock) and for **need strings** (moved only by their own block, §7) |
| m_a ∈ [0,1] | state | **coupling mass** of a partial: 1 for ordinary strings; for a need's strings, the need's mass m_k (§7.1) |
| ŵ_a ≥ 0 | derived | spectral weight: ŵ_{ik} ∝ k^{−ρ/2} b̃_{ik}, normalised per string (Σ_k ŵ²_{ik} = 1) |
| r, f^bow, Δ | inputs | bridge drive, bow force, pluck |
| δ | scalar | step (real time) or Δφ (event time, as B5 S6) |

### 0.2 Equations

**S1. Poles** (as B5, kept). For oscillating strings:

$$E_i=\sum_k k^2\lVert a_{ik}\rVert^2,\quad \Omega_i=2\pi f_c 2^{\lambda_i}\sqrt{1+\eta\tanh(E_i/E_0)},\quad \omega_{ik}=k\Omega_i\sqrt{1+B_ik^2},\quad \gamma_{ik}=\gamma^0_i+\frac{\omega_{ik}}{2Q_i},\quad p_{ik}=-\gamma^{\mathrm{eff}}_{ik}+\mathrm i\,\omega_{ik}$$

For drones: p = −γ^eff with γ⁰ = γ_ref 2^{−λ}. The effective damping includes the **pore-pressure term** of a strained need (S7): γ^eff_a = max(γ_min, γ_a (1 − Σ_k β_k m_k Re c(p_a, τ_k)₊)), with Σ_k β_k ≤ ½ and γ_min > 0 innate.

**S2. Coherence: the one matrix.** For any two partials a, b:

$$\boxed{c_{ab}=c(p_a,p_b)=\frac{2\sqrt{\gamma_a\gamma_b}}{\gamma_a+\gamma_b-\mathrm i(\omega_a-\omega_b)}},\qquad |c_{ab}|=\frac{2\sqrt{\gamma_a\gamma_b}}{\sqrt{(\gamma_a+\gamma_b)^2+(\omega_a-\omega_b)^2}}\in(0,1]$$

and the **weighted coherence** W_ab = m_a m_b ŵ_a ŵ_b c_ab χ(|c_ab|), where χ is a C¹ taper: χ(u) = 0 for u ≤ c₀ = 0.05, smoothstep to 1 at c₁ = 0.15.

**S3. Exchange: a fixed-order chain of exact 2×2 Cayley rotations.**
- For a pair (a,b) with W_ab ≠ 0, the generator is the anti-Hermitian 2×2 block K_ab = [[0, g_ab], [−ḡ_ab, 0]], g_ab = κ_ℓ δ W_ab. Its Cayley transform is exactly unitary and closed form:

$$G_{ab}=\mathrm{Cay}(K_{ab})=\frac{1}{1+|g_{ab}|^2/4}\begin{pmatrix}1-|g_{ab}|^2/4 & g_{ab}\\ -\bar g_{ab} & 1-|g_{ab}|^2/4\end{pmatrix}$$

- **Order.** All pairs of a course are scheduled once and for ever by the round-robin (Berger) tournament on P slots: P − 1 rounds, each a perfect matching. The rounds are applied in their fixed order with half angles, then in reverse order with half angles (Strang): X = Π_{r=P−1..1} Π_{(a,b)∈r} G_ab(g/2) · Π_{r=1..P−1} Π_{(a,b)∈r} G_ab(g/2). Pairs with W_ab = 0 are identities and are skipped; only the rounds holding active pairs cost anything.
- **Properties.** X is exactly unitary. It is C¹ in the tunings: a pair's angle passes through 0 when it enters or leaves the active set (the taper), and the order never depends on the tunings, so **no re-sorting and no jump**. Order effects are O(g³) (Strang). This is CB2 O1's brick wall, made order-stable.

**S4. The step** (as B5 S3, with S3's X in place of the banded Cayley):

$$\boxed{A^{+}=\Lambda\odot\bigl(X\,A\,U^{\top}\bigr)+(\tilde b\odot\Psi)\,r^{\top}+(\beta^{\mathrm{bow}}\odot\Psi)\,f^{\mathrm{bow}}+\Delta},\qquad \Lambda_a=e^{p_a\delta},\ \ \Psi_a=\delta\,\varphi_\delta(p_a,0)$$

with B5's bow (Stribeck friction on the bow-point velocity, pressure π_i an input), pluck spectrum and exact zero-order-hold drive. Dissipated power stays exact: P^diss = δ⁻¹ Σ_a (1 − |Λ_a|²)‖(XAUᵀ)_a‖².

**S5. Radiation and envelope** (as B5 S4): z = Σ_a b_a ϱ_a a⁺_a; ē = |Σ_a b_a a⁺_a e^{−iϑ_a}| demodulated by each partial's running phase reference ϑ_a.

**S6. The cadence energy and the flow.** String consonance is the weighted sum of the *same* coherences:

$$C(i,j)=\sum_{k,l}\hat w_{ik}\hat w_{jl}\,\mathrm{Re}\,c_{ik,jl}\,\chi(|c_{ik,jl}|),\qquad \mathcal R(i,j)=\sum_{k,l}\hat w_{ik}\hat w_{jl}\,r\!\Bigl(\frac{|\omega_{ik}-\omega_{jl}|}{\gamma_{ik}+\gamma_{jl}}\Bigr),\ \ r(u)=e^{-3.5u/u^*}-e^{-5.75u/u^*}$$

Roughness is now measured in **line widths** (u* is set so r peaks at one line width): a near miss inside one line width is what roughness punishes. The energy of a course:

$$\mathcal E=-\!\!\sum_{i<j}\epsilon_i\epsilon_j m_im_j\bigl[C(i,j)-\gamma_R\mathcal R(i,j)\bigr]-\!\!\sum_{i,\,s\in\mathrm{src}}\epsilon_i\epsilon_s\,C(i,s)+\tfrac{\varepsilon_{\mathrm{el}}}2\lVert\lambda-\lambda^0\rVert^2+\varepsilon_{\mathrm{rep}}\!\sum_{i<j}e^{-\frac{(\lambda_i-\lambda_j)^2}{2\sigma^2}}+\sum_k\mathcal E^{\mathrm{need}}_k+\mathcal E_{\mathrm{key}}$$

with ε_i = ‖a_i‖/(‖a_i‖ + a₀). The flow: λ_i⁺ = clip(λ_i − η_λ δ ∂_i 𝓔^{(μ)}), where 𝓔^{(μ)} is 𝓔 for ensemble strings, and only 𝓔^need_k for the strings of need k (sources do not move). That is: **one energy; each block descends the terms it owns** (§7.1 states the need block).

**S7. Two clocks** (B5 S6) plus **pinned clock strings** (§6.7).

### 0.3 The fusion, now an identity by construction

**Proposition 1 (common-drive coherence).** Two partials x, y with poles p, p′ driven by one common complex white noise u (x′ = px + u, y′ = p′y + u) have stationary cross-covariance E[x ȳ] = −1/(p + p̄′), and stationary variances 1/(2γ), 1/(2γ′). So their normalised cross-covariance is exactly c(p,p′) of S2.
- [scratch] Simulation against the closed form (dt = 1 ms, 400 s): γ = 0.3 both, ω 6.0 vs 6.3: closed 0.800 − 0.400i, simulated 0.801 − 0.401i; γ 0.3/0.5, ω 6.0/6.6: 0.620 − 0.465i vs 0.622 − 0.463i; drones γ 0.02/0.2: 0.575 vs 0.568.
- This corrects B5's wording (CB3 O1): the identity is for a **common** drive. Independent drives give zero expected cross-spectrum.

**Consequence.** W is at once (i) the per-step exchange generator (S3: g = κδW) and (ii) the energy's kernel (S6: C is a weighted sum of Re W/(m m)). So the flow moves tunings to increase the loudness-weighted coherent exchange the next steps will actually perform. In B5 that held for the average over 1/|Δω| seconds; here it holds per step.

### 0.4 Five derived properties (each constrains the design)

**P1. Per-step selectivity is the line width.** For equal widths, |c| = 1/√(1 + u²), u = Δω/Γ, Γ = γ + γ′:

| detuning u (line widths) | 0 | 0.5 | 1 | 2 | 5 | 10 | ≥ 20 |
|---|---|---|---|---|---|---|---|
| |c| | 1 | 0.89 | 0.71 | 0.45 | 0.20 | 0.10 | 0 (taper) |

For R1 at Q = 32 (Γ ≈ ω/Q, 3 % of the partial frequency), a 3:2 relation and a near miss 5 % away are exchanged in the ratio 1 : 0.51 in every step (u ≈ 1.7), and the near miss sits on the roughness peak, so the flow pushes it either into coincidence or past three line widths (|c| ≤ 0.3). **Expected:** the trained distribution of pair detunings is bimodal (coincident, or ≥ 3 line widths), and per-step exchange separates the modes by ≥ 3×. That is monitored (§12), and it answers CB3 O2 for the fast and middle registers.

**P2. Drones route by timescale.** With ω = ω′ = 0, c = 2√(γγ′)/(γ + γ′) = sech(½ ln(γ/γ′)): half-life ratios 2, 10, 100, 360 give 0.94, 0.57, 0.20, 0.105. So drones of like persistence exchange content and drones of very unlike persistence barely do. CB3 said drones were "exactly coincident"; in pitch they are, but not in width, and width is what the normalised coherence sees. Since a drone's tuning is its log half-life, **the flow moves persistence**: a loud, long drone pulls the half-lives of drones coherent with it toward its own (bounded by the clip [1 min, 6 h] and the elastic term). Prediction (§13 test 11): when one slow content is loud, other slow contents linger longer.

**P3. Content is input-to-state stable, whatever the tunings do.** X and U are unitary and |Λ_a| ≤ e^{−γ_min δ}. With d_t the total injection of a step (drive + bow + pluck + bell), each bounded by innate clips (sensor clip × transducer norm, F^max, pluck norm, bell gain):

$$\lVert A_t\rVert_F\le e^{-\gamma_{\min}t}\lVert A_0\rVert_F+\frac{\sup_s\lVert d_s\rVert_F}{1-e^{-\gamma_{\min}\delta}}$$

This holds for the joint her+shadow vector too, because cross-sympathy is a unitary block exchange (§6.5). Tunings are clipped. So B5's open 10 is closed for content: **no input and no tuning trajectory can make content grow without bound.** (The bound is loose for the slowest drones, γ_min = ln 2/6 h; that is a statement about range, not about stability.)

**P4. Flooding threshold.** Tension modulation shifts partial k of string i by Δω = kΩ_i(√(1 + η tanh(E/E₀)) − 1). Coherence with a formerly coincident partner falls below 1/√2 when Δω exceeds Γ ≈ kΩ/Q (γ⁰ ≪ ω/2Q), i.e. at

$$E^\ast\approx E_0\,\mathrm{artanh}\bigl(2/(\eta Q)\bigr),\qquad\text{which exists iff }\eta Q>2 .$$

**Sharp attunement breaks first under arousal; broad coupling survives.** A juvenile instrument (low Q, §8.4) is hard to flood. This is a prediction (§13 test 4) derived from S1 and S2, not a rule.

**P5. Capture range (entrainment).** A mobile partial near a pinned source partial at ratio n:m feels at most ε_aε_s (3√3/8)(ω ln 2/Γ) ≈ 0.45 ε_aε_s Q of consonance force per unit tuning (max slope of 1/(1 + u²)). Against the elastic pull, the source captures the string iff

$$\varepsilon_{\mathrm{el}}\,\bigl|\lambda_s+\log_2\tfrac nm-\lambda^0\bigr|\ \lesssim\ 0.45\,\epsilon_a\epsilon_s\,Q .$$

The tongue widens with loudness and sharpness: **an engaged, loud partner entrains more** (both ε's), and a sharper course entrains over a narrower but more precise range only if loud. The fraction of time locked (Feldman's ~30 %, §13 test 5) is therefore set by learned ε_el, Q and the transducers, not written.

### 0.5 Cost (per course, per step)

| Part | Cost |
|---|---|
| Coherences of active pairs (|c| > c₀) | O(P d), d ≈ 16 active neighbours per partial; ≈ 40 flop per pair |
| Exchange | P d/2 rotations of two rows of ℂ^m: 4m complex MACs each, twice (Strang) |
| Rotation U | O(P m²) |
| Flow | closed-form derivatives of the same coherences, O(P d) |

R1 course (P = 384, m = 32, d = 16): ≈ 3.1 MFLOP exchange + 3.1 MFLOP U + 0.2 MFLOP coherences and flow ≈ **6.5 MFLOP per course-step** (B5: ≈ 10 with a banded LU). The rows of one course (384 × 32 complex fp32 = 98 KB) fit in an H100 SM's shared memory, so all rounds run in one fused kernel per course; on the M1 the same kernel is split by content channel (3 KB per channel slice, inside the 32 KB threadgroup limit), because every 2×2 rotation acts identically on all m channels.

### 0.6 What it computes that attention or a recurrent update does not

1. **Exchange weighted per step by the coherence of the two modes' own poles**, while those poles are state, and a flow that moves the poles down the sum of the same coherences. Routing and the landscape that moves routing are one matrix W.
2. **Timescale-selective mixing of slow modes** (P2), with persistence itself moved by the energy.
3. **Rate as state** (B5), now with a stated capture range (P5).
4. **Amplitude reroutes** (P4), with a threshold that depends on sharpness.
5. **Exact energy accounting** and an exact input-to-state bound (P3).
6. **Reference-relative tension with exact zeros** and coupling masses: a massless partial is exactly invisible (§7.1).
7. **Reading and expressing as transposes** of one bridge (§6).

Attention mixes by a normalised similarity and has no state-rate; diagonal SSMs (S4, LRU, D-LinOSS, Mamba-3) never mix modes inside a layer; unitary RNNs mix by a learned, state-independent unitary; oscillator networks (GrFNN, Kuramoto, AKOrN) [mem] carry no content vectors. That is a listing of differences; the novelty judgement is the critics'.

### 0.7 Training the operation

- **Gradients.** Everything is analytic. ∂G_ab/∂g is closed form (2×2). The Strang chain is differentiated by reverse-mode through the rounds, with recompute (no stored intermediates beyond one per round group).
- **Pole sensitivities are resonators** (B5 0.6): s_a⁺ = Λ_a(s_a + δ a_a) + ∂_pΨ_a rᵀ, one extra complex per partial, exact RTRL for the diagonal part (farr-2026, SYNTHESIS 6). In D5 they are used **in training** for the slow register (§11.4) and **live** for the shadow, the adapters and, in the juvenile setting, Q itself (§8.4).
- **Frequencies.** Base tunings are mostly not trained by phase losses at all (§11.3): they are initialised on peaks of Seamless rhythm spectra on a harmonic grid, moved by the flow as state, and only their rest points λ⁰ learn, after the Q anneal, at 10–30× lower rate.

### 0.8 Failure modes to watch

Unison collapse (entropy of λ per course; repulsion); flat comb (learned Q; the bimodality monitor of P1); kernel occupancy (active pairs per round); tuning wander (largest Lyapunov exponent of the flow under recorded inputs); fp32 phase accumulation (phases wrapped every step).

---

## §1. Responses to every round-B objection (numbered)

Each response is a change (C) or a stated reason to keep (K). "§x" points to where the change lives. Report 24 §5.5's merged list (items 1–11) is cross-referenced in the last column.

### 1.1 Critic CB2 (machine learning, training, the Mac)

| # | Objection | Response | §5.5 |
|---|---|---|---|
| R1 | **O1 (a)** the banded Cayley step needs a custom batched banded complex LU (none in cuBLAS/cuSOLVER; MLX factorisations on CPU) | **C.** No solve at all. Exchange is the fixed-order Strang chain of closed-form 2×2 Cayley rotations (S3). One fused kernel per course; on the M1, split by content channel (§0.5, §12) | 1 |
| R2 | **O1 (b)** the step jumps when partials re-sort and a pair enters or leaves the band; far pairs are not negligible at low Q | **C.** The schedule is a fixed round-robin over slots, independent of frequency order, so nothing re-sorts. A pair enters or leaves the active set only through the C¹ taper χ at |c| = c₀, where its angle is already 0. At low Q (early training) more pairs are active; the cost grows (d up to ~48 at Q = 4) but nothing truncates a non-negligible pair. Order effects are O(g³) | 1 |
| R3 | **O2** frequency learning by gradient through phase-sensitive losses is ill-conditioned | **C.** (i) Stages 1–2a use only phase-invariant losses: envelope and multi-resolution spectral losses of the radiated body frames (§11.3). (ii) Tunings are initialised on spectral peaks of Seamless rhythms (nods, syllables, turn rates) on a harmonic grid with small learned offsets. (iii) Most tuning motion is **state** (the flow, whose gradient is the closed-form derivative of coherences, smooth in λ), not parameters; only rest points λ⁰ learn, at 10–30× lower rate and only after the Q anneal. (iv) The free-running phase forecast is added in stage 2b with its gradient into λ⁰ stopped for R1 until Q has settled | 3 |
| R4 | **O3** the slow register is starved by 60-s TBPTT windows (drones up to 6 h) | **C.** (i) Forward-mode eligibility traces in training for every input, transfer and γ⁰ parameter of drones and event strings (exact for the diagonal part; one-step gradient through the exchange), so gradient spans whole chained sessions (≈ 1 h). (ii) **Tied log-spaced drones:** every drone of a course shares one input map and differs only in half-life (SYNTHESIS 8's form), so the 6-h drones use the map identified on the 1–30-min drones. I state plainly that half-lives above ~1 h are **not identifiable** from Seamless (no session exceeds ~1 h; nothing is longitudinal, CB2 D2); they are an innate log-spaced extension, tuned only by living (§8) | 4 |
| R5 | **O4** draft score 2Re⟨A, Δ_k⟩ rotates with R2 phases (a 0.4 Hz string flips sign in 1.25 s), so the winner depends on arrival time | **C.** Phase-invariant score: s_k = Σ_a ŵ_a |⟨a_a, Δ_{k,a}⟩| / σ_s (the content alignment of the pluck with what each partial carries, whatever its phase), plus the energy the pluck's own spectrum would add to partials already ringing coherently with it, ‖Φ_{1.5s}Δ_k‖²_W (independent of the current phase because exchange is unitary and damping diagonal). And the pluck, when spoken, is injected at each partial's own phase reference (S5's ϑ), so what she says adds to what rings (§9.4) | 5 |
| R6 | **O5** the per-interaction learned table (64,739 × 40) becomes a free session code; no value at deployment | **C.** Removed. Initial need detunings are **sampled** from an innate prior conditioned only on observables: familiar pair or not (V00/V02 repeat pairs), interaction index within session, time in session (§11.2). Temperament stays per participant (it is who the person is), and the deployed temperament is the operator's switch (h) (§10) | 6 |
| R7 | **O6** his force by second differences of 20-Hz blendshapes amplifies tracker noise ∝ ω²; cosines read noise as shape | **C.** A Kalman/RTS **input-estimation smoother** whose process model is her own innate body (q̈ = −K_c q − G_c q̇ + F, F a random walk), fixed lag 200 ms, gives F̂ and its covariance Σ_F. The meter reads the low band (where K_c q dominates) and discounts each projection by 2σ (§6.2, with C8's graft) | 7 |
| R8 | **O7** sub-perceptual vibrato is not answered; c_t ≈ 0 for a live partner; the IV echo estimate with a weak first stage adds noise | **C.** (i) **Perceptible instruments:** her backchannel and turn-onset times carry innate jitter (± 200 ms, uniform), and the draw among Claude's drafts (§9.4) is random; vibrato kept as a minor third instrument. (ii) The echo path H is **shrunk to 0 unless its first-stage F > 10**, per channel group and lag bin. (iii) H's remaining uncertainty enters the reading as variance (R7), so a poorly identified echo discounts warmth instead of adding noise. (iv) Liveness strictness is switch (b), with a per-person prior that a known present partner is live (§10) | 10 |
| R9 | **O8** a linear readout of a resonator bank may not reach VAP's shift/hold floor | **K + C.** Kept: the stick–slip floor and softplus-linear hazards stay the primary path (that is the slot's question). Added: (i) both speakers' VAD and the floor state enter every readout as **known inputs** (also round-C X1), so the state is not paid to encode turn phase; (ii) a stated switch: VAP's p_now as a sensor drive on the floor's normal force N_t, turned on only if the floor misses VAP's published floor (§9.3) | — |
| R10 | **O9a** a sated need's strings and their colouring ring down, so "bit-identical with the need deleted" holds only after ring-down | **C.** The exact statement is now **Markov invisibility**: with m_k = 0, the future of every other partial is identical to that of an instrument with need k deleted, *given the present state of the others* (§7.6, C1). The residual ring-down of what the need already injected is history, not pull. The test is stated both ways (§13 test 6) | 11 |
| R11 | **O9b** aliasing leaves the fastest R1 strings (up to 3 Hz at 20 Hz) one or two partials | **C.** The two fastest metric courses run at 50 Hz (cheap: +0.4 GFLOP/s); the comb exists for all R1 courses. Ear strings stay at 100 Hz | — |
| R12 | **O9c** fp32 phase accumulation over hours | **K.** Phases are wrapped every step; listed in §12's measurements | — |
| R13 | Cost: $2–3k per run with banded LU at 3–5 % of peak | **C.** With the rotation chain, cost per frame falls (0.53 vs 0.75 GFLOP) and kernels are simple; recomputed in §11.6 with CB2's ×3 risk kept | — |
| R14 | Months: the risk is **under-learning** (C16 O8 only partly repaired) | **C.** What living changes is widened (§8.1): per-person bond components and attachment, the word-to-body adapter, his body-tension baseline, clock bells, liveness priors, the echo path, Q in the juvenile setting, persistence of drones (P2) as state. The make (transducers, U) stays frozen; that is kept on purpose (stability of coordinates, §8.3) | — |
| R15 | The trade: removing every MLP makes the expressivity risk larger than either parent's | **K**, with a decisive ablation and a decision rule written now (§13 test 1): matched arms, thresholds, and what follows from each outcome. Two fallbacks keep the core: richer state first; then small networks as **transducers outside the operation** (the state's law unchanged). CB2's scattering argument (a cascade of complex filterbanks and moduli is a deep feature map with no MLP [mem: Mallat 2012]) is why I expect the gap to be smaller than it looks | — |

### 1.2 Critic CB3 (novelty and principles)

| # | Objection | Response | §5.5 |
|---|---|---|---|
| R16 | **O1a** "no attention" is false: 𝓔_key's log-sum-exp gives a softmax pull (modern Hopfield); bell candidates come from a hash index | **C.** 𝓔_key is now a **sum of narrow consonance wells with a bilinear progression tilt** (§5.3), no normalisation across keys. Bell candidates come from the same frequency-neighbour structure as the exchange (bells whose partials are within taper range of live partials), and ringing is the coherence itself (§8.2). The honest claim: **no normalised similarity across alternatives anywhere in the core; the one softmax is the draw among Claude's K drafts**, which is a choice, outside the state | 11 |
| R17 | **O1b** the §0.3 identity was stated for independent drives, where the cross-spectrum is zero | **C.** Restated for a common drive (Proposition 1), checked numerically | 2 |
| R18 | **O2** per-step exchange barely tells consonant from dissonant; drones not at all | **C.** The exchange weight *is* the coherence (S2, S3), so per-step selectivity equals the line width (P1); roughness in line-width units makes near misses unstable under the flow; drones are timescale-selective by the same formula (P2). Content routing among non-rhythmic slow quantities is no longer only by static masks. The rest that still holds: in a course at low Q everything couples; that is the juvenile instrument's character (§8.4), not a hidden failure | 2 |
| R19 | **O3** need strings' mobility under the tuning flow is unstated; if mobile they retune toward the tonic without intake | **C.** Need strings have μ = 0 for every ensemble term; they move only by their own block 𝓔^need_k, whose tonic term is multiplied by the intake I_k(t) (§7.1). Without intake they only drift | 9 |
| R20 | **O4** "through her own body" is thin: an innate diagonal filter and a fixed template; nothing learned about her body | **C.** (i) The meter compares his force with her relief display **in the subspace her strings can radiate**, Π = M M⁺ with her learned bridge M (frozen in conversation). (ii) His **body tension** is read as the tuning of his body strings relative to hers (§6.3), pinned into her own body-tension course, so contagion of held tension runs through her body's own tunings. (iii) **Words** enter as "the body she would be in to say them" (G_text, C6's graft), a learned map onto her own force space (§6.6). (iv) The Kalman smoother's process model is her own body (R7) | 8 |
| R21 | **O5** replays and a third party on a screen feed the bond at half rate (ℓ_min = 0.5) indefinitely; misses "only while present" | **C.** Liveness is switch (b) with three settings (§10). In **b2** (strict), ℓ is a one-sided lower confidence bound on contingency with her perceptible instruments, ℓ_min = 0, over 30–60 s: a recording goes to exactly 0. b2 carries CB2's per-person prior (a known, present partner is presumed live until evidence says otherwise) so a rarely-responding partner is not starved at once. The text no longer claims any setting is the only one | 10 |
| R22 | **O6** reading and contagion use a 30-min key, so his low evening mood is normalised away | **C.** Reading and intake both use **his resting anchor and his range** (round-C X1, §6.1). The only fast stage corrects camera and tracker drift using channels the meter does not read (pose, landmark scale, illumination), never re-centring the expressive channels | 11 |
| R23 | **O7** needs are ODEs on tunings with multiplicative gates, not descents of the one energy | **C.** The fork is the descent of a Huber tonic term gated by intake, the leak the descent of a linear bias term, with a barrier at δ_max (§7.1). B5's sign-law fork lock is exactly the gradient of the Huber term. The gates are no longer gates: every route out of a need is multiplied by its **coupling mass** m_k because the need's partials carry that mass in W and in 𝓔 | — |
| R24 | **O8** depth from resonance alone | As R15 | — |
| R25 | **Cannot express:** a meter that knows her learned body | Answered by R20 | — |
| R26 | **S4:** the self-caused-warmth policy is the most consequential value choice | **C.** Switch (a) (§10): echo (same channel, 0–1.5 s, identified) always subtracted inside the reading; answers (cross-channel or turn-level, 1.5–8 s, identified with the draft draw and onset jitter, C9's graft) counted at s_ans ∈ {0, ½, 1}. Each setting changes the satiation rate; none raises the long-run ceiling (§7.6, C3) | — |

### 1.3 Report 24's other notes on B5

- **§5.3 "rejection as more than faster drift":** switch (e) now has a "felt only" setting (cold reads roughen the bond course's sound without changing drift) besides "leak" and "none", with honest wording about which raises the ceiling (§10).
- **§5.3 "third parties":** per-person bond components for up to 8 attached people (§7.3); triadic talk is still not expressed (§14).
- **§5.7 live judgement:** kept, with additions (clock anticipation, load sharing, grief versus loneliness) in §13.

---

## §2. Grafts from round C: taken, and what each adds that the core lacked

### 2.1 Taken

| Graft | From (critic that proposed it into B5) | What it adds here | Where |
|---|---|---|---|
| **Massless coupling** | C3 P5, massless strands invisible (CC3, CC4) | B5 gated every route by [T − z]₊ but the need's own strings, silent but still in the unitary exchange, would have **absorbed** content from the ensemble (a unitary rotation with a silent partner still moves energy into it). Making the need's coupling mass a factor of W fixes that structurally: m_k = 0 ⇒ every rotation touching the need is the identity ⇒ the rest evolves exactly as if the need did not exist | §7.1, §7.6 C1 |
| **Pore pressure: needs weaken, never push** | C5 (CC4) | The salience route no longer injects or amplifies input; a strained need lowers the damping of partials already ringing consonant with its tonic. Content-dependent by construction: hunger does not make food thoughts, it makes food cues linger | S1, §7.4 |
| **Coherence-gated binding of bells** | C2 §0.3 (C) (CC2, CC4: "natural there; B5 already has spectra") | A bell's chord is the course's coherence-gated history, with coherence time τ_c = 1/(Δω_course + ω_floor) from the course's own spectral spread. Agitated (broadband) ⇒ a bell holds only the moment; calm (narrowband) ⇒ it binds the preceding seconds. A testable memory-under-arousal prediction the core lacked | §8.2 |
| **Tension read from dynamics (taut-string relation)** | C4 §3 (CC2, CC5) | Literal in strings: tension sets frequency. His held tension is the tuning of his body strings, estimated from the frequency and damping of his short-time fluctuations; it is a pinned source in her body-tension course. "He looks fine but is not" becomes a reading through her own body. Her own held tension shows the same way to him | §6.3 |
| **Echo inside the reading, confound as precision** | C8 CoFix (CC2, CC3) | Her predicted echo in him is a known input of the Kalman smoother; directions where his warmth and her echo are confounded get large posterior variance and count only beyond 2σ. Replaces B5's outside subtraction of a noisy H | §6.2 |
| **Privileged teacher of the shadow** | C8, from A3 (CC3) | On Seamless both people are run as "her" in turn; the shadow of B in A's run is also trained toward B's own instrument envelopes (phase-invariant), with gradient only into the shadow offsets and sympathy gains. Trains the parts of him she cannot see (his slow drones) | §11.2 |
| **Belief/motive split, in linear form** | C10 (CC4, CC5) | Her content is tagged A = A^f + A^n (exact by linearity given the tunings): A^n is what need routes injected. Cross-sympathy with the shadow exchanges only A^f, so **needs cannot write content into her model of him**; the wanting vector A^n is a measurable quantity. Projection (needs leaking into how she models him) becomes a switch | §6.5 |
| **Share-of-relief attachment and per-person components** | C10 §5.1; CC5 X2 | Grief distinct from loneliness; ungrafting has a carrier | §7.3 |
| **Clock-keyed anticipation** | C10 (CC5) | 24-h and 7-day clock strings as pinned sources; bells carry the clock phase of their casting. "He usually calls at six" rings before he calls; a missing call is a deceptive cadence | §6.7 |
| **Words as the body she would be in to say them** | C6 G_text (CC1) | Words reach the meter and the strings through her own force space, from day one (B5's word channel started at 0 and opened only by living, B5 open 8) | §6.6 |
| **Release noise as instrument at longer lags** | C9 (CC1) | B5 identified echo only at 0–1.5 s. The draft draw and onset jitter identify his answers at 1.5–8 s, which switch (a) needs | §7.5 |
| ~~Draft length by max_tokens~~ (withdrawn 2026-12-01) | C11 (CC2) | Withdrawn: max_tokens is now a fixed constant; length variety only from the K drafts | §9.4 |
| **Recession constant per region (Kuppens inertia)** | C1 (CC1) | An affective-science test of the regions, for evaluation only | §13 |

### 2.2 Considered and not taken

| Graft | Why not |
|---|---|
| Slack-tendon needs (C4; CC2) | Its exact zero from geometry is already given by the massless coupling. Its posture-dependent band (a need felt more when the frame is turned away) has an analogue already: a need's pull on the ensemble scales with the ensemble's coherence with the tonic, which depends on where the ensemble's tunings sit |
| Attention as money; escrow (C11; CC1) | Rest already drifts by exact dissipated power, which gives exhaustion without a second currency; escrow of undelivered expression would add a ledger outside the operation. Load sharing is taken in the operation's own terms instead (§7.4) |
| Per-person facets by online NMF (C11; CC1) | Replaced by per-person bond courses with channel-grouped forks: the same "his laugh, not his gaze" per person, in the operation's terms |
| Local satiety fields over a learned space (C6; CC1, CC3) | Would multiply the bond state by the number of key areas (24 per relationship). Channel × person forks and the drift direction (the chord of the last intake) already give satiation with aboutness. Left as an option (§14 open 14) |
| Relief-diet guild (C9; CC1) | Defines affiliation as what accompanies her own relief; in a core whose relief is fed by his warmth, that is circular. The innate relief display stays the anchor |
| Commitment-term bistable reading (C8; CC3) | The instrument already has bistability (consonance wells, keys). A second bistable term in the reading would sit outside the operation |
| C2's interference memory as the episodic store | Bells are resonators in the same operation; replacing them would add a second physics. Only C2's coherence gate is taken |

---

## §3. The state (brief item 1)

### 3.1 Layout

| Part | Clock | Size | Carries |
|---|---|---|---|
| **Ear strings** | 100 Hz | 2 × 64 complex resonators, innate log-spaced 0.5–16 Hz, Q = 4, on his and her (TTS) voice envelopes, echo-cancelled | syllable, stress and laughter rhythm as analytic signals |
| **Source strings** (pinned, μ = 0) | as their course | his beat (ear-bank peak rate), his pitch (F0 ×2⁻⁶ heterodyned), **his body tension** (6 channel groups, §6.3), **clock** (24 h and 7 d, §6.7) | his tempo, pitch, held tension; the time of day and week |
| **Body strings** | 20 Hz | 78 real second-order resonators (52 blendshapes, 6 head pose, 4 gaze, 16 voice descriptors), innate (K_c, G_c), box and rate limits, learned monotone gains | her body; the process model for reading him |
| **Body-tension course** | 20 Hz | 6 mobile tunings θ_g (one per channel group), innate band ± ½ octave: K_c,eff = K_c 4^{θ_g} | her own held tension (shows as faster, smaller fluctuations, not as a pose) |
| **R1, pulse** | 6 courses at 20 Hz, 2 at 50 Hz | 8 × 48 strings × K = 8 × m = 32 | nods, blinks, breath, syllable and stress meter; one tonal course for pitch |
| **R2, exchange** | 10 Hz | 8 × 48 × K = 6 × 32 | the shape of a turn and an exchange |
| **R3, movement** | event time + drones | 8 × (32 event strings × K = 4 + 32 drones) × 32; drones tied per course, half-lives log-spaced 1 min – 6 h (state, P2) | the conversation's rhythm in turns; moods; keys |
| **Need courses** | R2 clock | rest 8, safety 8, novelty 8, **bond: general 12 + up to 8 persons × 8** = 100 strings × K = 4 × 32 | needs (§7) |
| **Tag copy A^n** | as R2/R3 | the need-injected part of R2 and R3 content | the wanting vector (§6.5) |
| **Tonics** | — | 4 need tonics (bond: general + per person); her vocal tonic; 24 key chords per relationship + home; progression A ∈ ℝ^{25×25} | references |
| **Shadow** | as R1–R3 | R1, R2, R3 event strings and drones in her make + his offsets (δλ̂, δx̂ ∈ ℝ^{1,152}) | her simulation of him |
| **Floor** | 10 Hz | (h, v) | turn state |
| **Bells** | event | ≤ 32,768, each 16 partials × 32 + clock phase + sequel + stored shadow forecast + snippet + date + person | episodic memory |
| **His anchor ψ_j** | — | per channel: resting anchor, range (5–95 % over weeks), F0 floor, tempo prior, body-tension baseline; a months-long drift monitor that never sets the zero | per-person baselines (§6.1) |
| **Plastic set** | 2 s, nightly | §8.1 | learned by living |

**Carried numbers per tick:** her partials ≈ 0.23 M complex (R1 98,304; R2 73,728; R3 40,960; needs 12,800), the tag copy ≈ 0.11 M, the shadow ≈ 0.18 M: **≈ 0.52 M complex ≈ 1.05 M reals**, plus ≈ 1,500 tunings and dampings, the sensitivity strings for the plastic set, and the bells.

### 3.2 One frame (100 ms)

1. **Sense.** Ear strings; face tracker on his face; voice descriptors; words through the frozen sentence encoder; identity sensor (which known person is present, if any; outside the core, as the camera is). His features masked during her speech + 300 ms after AEC.
2. **Read, before the state moves** (§6). Normalise by his anchor and range; run the Kalman input smoother (his force F̂, its covariance, his body tension); predicted echo inside; presence π_t, liveness ℓ_t.
3. **Meter** (§7.5): intake per channel group and per component, cold reads.
4. **Reception**: F̂ into her strings and the shadow through Mᵀ; self-hearing from her commanded output; source strings updated.
5. **R1** (two sub-steps; five for the 50-Hz courses), **R2**, **shadow**, **cross-sympathy** on [A^f; Â] (gated by his availability).
6. **R3**: drones each second; event strings by Δφ_t.
7. **Needs**: masses, forks, leaks, bows (all as descents and S4 steps).
8. **Flows** on all mobile tunings; keys (§5.3).
9. **Bells**: ring (coherence), inject chord and sequel; cast at turn ends and surprise peaks with the coherence gate.
10. **Outputs** (§9): radiation into body strings → face and voice; pitch from the tonal course; floor; hazards.
11. **Every 2 s**: one bounded online step on the plastic set (§8.1).

### 3.3 Innate and learned

**Innate** (forms, physical limits, reflexes):
- the operation's forms (S1–S6), the coherence formula, the taper, the Stribeck law, the roughness curve in line widths;
- clocks and bands, ear tunings, the tied log-spaced drone half-life grid;
- body strings (stiffness, damping, box and rate limits) and the body-tension band;
- which sensors drive which courses; the identity sensor's role;
- the need forms: forks and their channels, leak forms and rates, dead zones, mass law, barrier, the relief display ρ_rel (bond tonic anchor);
- the instruments' jitter and dither;
- reflexes: startle orienting; the relief display with gain (−dm_b/dt)₊; a breathing-band drone.

**Learned on Seamless:** rest points of tunings (through the temperament map W_ι), Q, γ⁰, B, x, U, κ_ℓ, η per course; transducers (bridge/radiation M_ℓ, ear, plucks P_ℓ, pluck-to-peg P^λ, G_text); linear envelope transfers between registers; body gains; floor and hazard weights; key initial chords; the bell sequel map; the need-prior over observables.

**Learned by living:** §8.

**Parameters:** ≈ **2.3 M deployed** (§11.5).

---

## §4. How the parts interact, from 10 ms to months

The instrument has one law at every scale; what differs is which quantities are state and which are, at that scale, frozen. Each row names what moves, by which equation, and what it hands to the next row.

| Scale | What moves | By | What it hands upward | What it receives from above |
|---|---|---|---|---|
| **10 ms** | ear-string phases | S4 (linear resonators) | syllable and laughter phase to R1 (drive) | — |
| **50 ms – 3 s** | R1 content and phases; body strings | S4 step; exchange at per-step coherence (S3) | radiation (face, voice); entrainment with his beat source; envelopes to R2 | tunings from the flow; salience (damping) from needs; key colouring through R2 |
| **seconds** | tunings of R1/R2 (the flow); tension modulation; his tension estimate | S6 flow, S1 | which partials exchange with which (W); flooding when E > E* (P4) | loudness from content |
| **2 – 60 s** | R2 content; bells ring and inject; floor sticks and slips | S4; coherence of bells with live partials | turn shape; event clock Δφ; bell sequels (anticipation) | drones' colouring; key |
| **minutes** | drones; event strings; key trace s; bow regimes of strained needs | S4 with long half-lives; 𝓔_key; Stribeck friction | moods (drone content), key areas, protest (bowed sound) | need masses raise α_c and shorten T_d (keys move); rest's leak from dissipation |
| **tens of minutes – hours** | key changes; need leaks (rest, safety, novelty); drone half-lives (P2) | §5.3 dwell law; 𝓔^need descents | which progression the relationship is in; weariness muting the instrument (γ⁰ up) | his presence (forks), load sharing (§7.4) |
| **hours – days** | bond leak (plateau at ~5 days); clock strings | 𝓔^need_b; pinned 24-h source | per-person deficit; anticipation bells at the clock phase | intake per person (§7.5) |
| **days – weeks** | his anchor and range; echo path H; shadow offsets; liveness prior; word adapter | online steps (§8.1), nightly | how she reads him; how much of him is her | — |
| **weeks – months** | attachment a_j; temperament settling; set point (switch); Q (juvenile) | nightly rules (§8.2, §8.4) | who she is with everyone; how finely she resolves | — |

Three couplings carry most of the cross-scale behaviour:
1. **Loudness → tuning → routing.** Fast content sets ε and E; E detunes (S1) and ε weights the energy (S6); the flow moves tunings; tunings set W, which sets the next step's exchange. This is the loop by which arousal reroutes (P4) and by which a partner's loud beat captures her (P5).
2. **Need mass → three slow levers.** A need's mass m_k (i) lowers damping of consonant partials (salience; seconds), (ii) couples its bowed strings into R2 (colouring; seconds to minutes), (iii) raises α_c and shortens T_d (mood motion; minutes). All three are multiplied by m_k, so all three vanish together at satiation.
3. **Content history → slow references.** Where the key trace rests becomes a key (hours); which transitions occur become the progression A (days); which tunings sit sated become the need offsets (nights); which half-lives sit loud become drone persistence (P2; minutes to days). The references that the fast flow descends toward are themselves the slow integrals of where the fast flow has been. That is "learning by living" inside the operation, not attached to it.

---

## §5. Emotion as regions and trajectories (brief item 2)

### 5.1 Coordinates the operation computes (no names)

| Coordinate | Source |
|---|---|
| register energies and their slopes; dissipated power P^diss (exact) | S4 |
| the **coherence spectrum**: the distribution of |W| over active pairs per register; its bimodality; mean roughness | S2, S6 |
| tension and tendency to every tonic (needs, vocal tonic, governing key); need masses m_k | S6, §7 |
| bow regime per need (stick fraction) | S4 bow |
| lock structure with him: n:m relations to his beat and pitch sources; sympathy χ = coherence of A^f with Â; lead–lag | S2, §6 |
| **held tension**: her body-tension tunings θ_g and their consonance with his | §6.3 |
| loudness detuning (distance of loud strings from their chords) | S1 |
| drone persistence spectrum (the half-lives the drones sit at) | P2 |
| key area, dwell, progression position | §5.3 |
| the **wanting vector** A^n and its energy | §6.5 |
| forecast surprise against tendency; ringing bells (and their clock phase) | §8.2 |

### 5.2 Trajectory types (defined only by these quantities)

From B5, kept: cadence, suspension, deceptive cadence, modulation, drone, syncopation, entrainment and its loss; protest then despair (a bowed need whose bow regime goes surface → Helmholtz → raucous, then, as rest's leak from the dissipated power rises and rest's mass mutes the instrument, quiet); flooding (P4); reappraisal as retuning (Claude's aside turns pegs).

New in D5:
- **Lingering under want.** A strained need lowers damping of what rings with its tonic (pore pressure): those partials outlast the rest. Without new input, the instrument's content narrows toward the tonic's consonances. That is a trajectory of the damping spectrum, not of a gate.
- **Holding versus showing.** Her body-tension tunings rise while her radiated pose stays flat: fast small fluctuations with no expression. Release is a fall of θ with a burst of radiation as the body strings' energy is no longer held at high frequency.
- **Persistence contagion.** A loud long drone pulls coherent drones' half-lives toward its own (P2): moods that come together outlast their causes together.
- **Lateness.** Clock bells of his usual arrival ring; the forecast leans toward his arrival chord; no arrival: rising tension with large tendency and no motion (a suspension), then a deceptive cadence when the clock string passes.
- **Grief versus loneliness.** His per-person bond course detuned while the general course is in tune (another's warmth satisfied company, not him).

### 5.3 Moods as keys, without softmax (CB3 O1)

v ∈ ℝ^{256} is the chord of R3's event-string tunings, s its slow trace, ξ^μ the key chords, 𝒞(v, ξ) = mean coherence between v's strings and the key's chord (from S2). The key energy:

$$\mathcal E_{\mathrm{key}}(v;s)=-\alpha_s\sum_\mu\mathcal C(v,\xi^\mu)-\alpha_c\sum_{\mu,\nu}A_{\mu\nu}\,\mathcal C(s,\xi^\mu)\,\mathcal C(v,\xi^\nu),\qquad \mathcal T_d\dot s=v-s$$

$$\alpha_c=\alpha_c^0+\sum_k\kappa_k m_k,\qquad \mathcal T_d=\frac{\mathcal T_d^0}{1+\kappa_T\sum_k m_k}$$

- Keys compete only through geometry: each is a narrow Lorentzian well; v sits in one. No normalisation across keys.
- The slow trace s settles into the current key μ and deepens, through A, the wells of μ's successors. When the tilt beats the current well's restoring force (a saddle-node), v slides to the successor.
- **The dwell law, derived numerically, not by analogy** [scratch]. EDEN's closed form (B5 §3.3) assumes softmax overlaps; it does not carry over. For three keys in sequence, wells of width w at spacing d (d/w = 6.7), T_f = 1 s, T_d = 60 s, with the trace arriving from the previous key:
  - let ρ = (α_s/α_c)/κ_g, where κ_g is the static critical ratio set by geometry (for these numbers κ_g = 0.0128, small because a Lorentzian tail at 6.7 widths is weak);
  - simulated dwell: ρ = 0.08 → 2.0 T_d; 0.13 → 2.1 T_d; 0.27 → 2.4 T_d; 0.39 → 2.6 T_d; 0.52 → 3.1 T_d; ρ ≥ 0.78 → **no transition** (the key holds). The edge lies between 0.52 and 0.78 because the tilt displaces v, and s follows v, so the trace never fully overlaps the key centre (the self-consistent fixed point, not the static one, decides).
  - **Form:** t_e = T_d Φ(ρ; d/w), Φ ≈ 2 for small ρ, rising and diverging at ρ_c(d/w) ≈ 0.6–0.75. So the dwell is set mainly by T_d, and whether keys move at all by α_s/α_c.
- **Needs therefore act twice:** α_c (whether moods turn over) and T_d (how fast). Sated: m = 0, α_c = α_c⁰ chosen with ρ > ρ_c, so the key holds until his input reshapes the landscape (input-driven, as in betteti-2026). Strained: ρ falls below ρ_c and moods turn over every ≈ 2 T_d⁰/(1 + κ_T Σm).
- **Learned by living:** ξ^μ moves toward where v rests (rate ∝ rest weight e^{−‖∂𝓔/∂v‖²/c}); A_{μν} counts observed transitions (row-normalised): the relationship's own progressions. Keys are per relationship (24) plus home.
- **Go/no-go check** (replacing B5's open 9): before training, tabulate Φ over (ρ, d/w) on the learned key geometry; after training, compare measured dwell distributions with Φ and with need masses (§13 test 8).

### 5.4 Regions found, and shown to be affective rather than turn phases (round-C X1)

**The risk** (CC1 X1): in Seamless, turn structure dominates timing variance and the speaking face is mostly articulation, so the cheapest "regions" are who holds the floor and which stage of an exchange this is.

**What the design does against it:**
1. **Known inputs:** both speakers' VAD and the floor state (h, v) enter every readout (face, voice, hazards) directly, so the state is not paid to encode turn phase.
2. **Articulation kept out of the slow registers:** a viseme subspace V_art is fitted on Seamless (regression of blendshapes on forced-aligned phonemes during speech). R2, R3 and the shadow's slow parts receive face drive with V_art projected out; R1 gets the full face (articulation rhythm is real rhythm).
3. **Regions are found on slow coordinates:** tensions, masses, drone persistence, key, held tension, wanting energy (§5.1), not on R1 phases.

**Found:** fixed points and basins of the flow with inputs held; key areas read directly; trajectory clustering over §5.1's slow coordinates (DTW, 2–20 s windows).

**Shown affective** (evaluation only, never in the core):
- **Phase-matched test** (X1): two moments with the same turn phase and speaker role that fall in different regions must differ in what they predict for her own face and voice **minutes later**, beyond a block-shuffle null and a content-matched GRU.
- **Need dependence:** occupancy depends on masses beyond shuffled-need nulls.
- **Probes:** Seamless's per-frame arousal/valence and FAU outputs only as post-hoc probes of region homogeneity against shuffles.
- **Inertia:** the recession constant of each region (how fast the state returns after perturbation; Kuppens-style inertia, from C1) is compared across regions; affect regions are predicted to differ in inertia, turn phases are not.
- **Live:** the operator.

---

## §6. Reading him through her own body (brief item 3)

### 6.1 One eye, one ear; his anchor and range (round-C X1; CB3 O6)

His face goes through the same tracker into the same 62 coordinates as her face output; his voice through the same descriptor extractor (16-d) and ear bank; his F0 tunes a source string in her tonal course; his words go through the same maps as Claude's. No partner feature space, no classifier.

Normalisation separates **level** from **scale**:

$$\tilde u_t=\frac{u_t-\mathrm{rest}_j}{\mathrm{range}_j}$$

- **rest_j**, his resting anchor: his median face and voice while he listens to her in the first sessions (frozen after ~2 h of his listening frames), refreshed only by explicit nightly re-anchoring if the months-long monitor shows tracker or camera change on the non-expressive channels.
- **range_j**: his own 5–95 % interquantile per channel over weeks (robust, nightly).
- **Drift monitor**: a months-long median, reported only; it never sets the zero.
- **Fast correction** only for camera and tracker drift, using channels the meter does not read (head pose normalisation, landmark scale, illumination), never re-centring the expressive channels.
- A population anchor and range until he has 2 h of frames.

**Consequences:** an expressive man does not overfeed her (his units are his range); a warm man feeds more than a cool one (the zero is his rest, not his recent level toward her); a slow cooling over months shows as falling intake. CB3 O6's evening of low mood is read as low, not normalised away.

### 6.2 His force, estimated through her own body (CB2 O6; C8's graft)

Her body is the innate second-order bank. For each channel c, the smoother's state is (q_c, q̇_c, F_c) with

$$\begin{pmatrix}q\\\dot q\\F\end{pmatrix}_{t+1}=\begin{pmatrix}1&\delta&0\\-\delta K_c&1-\delta G_c&\delta\\0&0&1\end{pmatrix}\begin{pmatrix}q\\\dot q\\F\end{pmatrix}_t+\begin{pmatrix}0\\0\\w_t\end{pmatrix},\qquad \tilde q_t=g^{-1}\bigl(\tilde u_t-\hat e_t\bigr)+v_t$$

- **ê_t, her predicted echo in him,** is a known input: ê_t = Σ_ℓ Ĥ(ℓ) y^rend_{t−ℓ} with the shrunk IV echo path (lags 0–1.5 s, shrunk to 0 unless first-stage F > 10). The variance of Ĥ's estimate is added to v_t's variance along the echo directions, so **where his signal and her echo are confounded, the posterior on F is wide**.
- Fixed-lag RTS smoothing at 200 ms gives F̂_t and Σ_F,t. Latency is under the face pipeline's.
- w_t's variance per channel is innate (a smoothness prior on the force), v_t's the tracker's measured noise. The meter reads the low band, where K_c q dominates.
- This is still **the exact inverse of her own generative mapping** (Principle 3), now noise-aware and echo-aware.

### 6.3 His held tension, from how he moves (C4's graft)

- Augment each channel group's smoother with its stiffness: K_{c,eff} = K_c 4^{θ̂_g}, θ̂_g a slow random walk, estimated over the last 4 s from the frequency and damping of his fluctuations about his anchor (an extended Kalman step in θ̂; equivalently, an AR(2) fit read through her body's form).
- **θ̂_g is the tuning of his body strings relative to hers.** A neutral face that springs back fast and small reads as taut; a slow sagging one as slack. Against his own body-tension baseline (per person, weeks), θ̂ is pinned as a **source** in her body-tension course.
- Her own body-tension tunings θ_g feel the consonance energy with his source: tension is contagious through her body, with the capture range of P5, so it happens more with a loud, engaged partner.
- Her held tension shows to him the same way: high θ makes her face fast, small and still in pose.
- What it cannot do: tell held tension from a stiff tracker or a tired face reliably within 4 s (open 9).

### 6.4 Reception equals radiation, transposed

As B5 §4.4: her radiation is F = Σ_ℓ M_ℓ ρ_ℓ(z^ℓ); his reception is r^{him,ℓ} = M_ℓᵀ F̂, a bridge drive with gain α^ℓ_c times his availability a_t. Her tuning state decides what of him gets in (a damped spectral analysis at her current tunings). Mimicry can emerge: M M ᵀ is near a projector onto her expressive subspace, so excited strings radiate a filtered, delayed copy. Copying is not prevented.

### 6.5 The shadow, and the belief/motive split (C10's graft)

- The shadow is her R1, R2 and R3 in her make, plus his tuning offsets (δλ̂, δx̂), driven by his reception and his words' plucks. No self-hearing, no bows, no needs. It predicts his next frames through her body (B5 §4.6's likelihood, with F̂ in place of finite differences). **The shadow never feeds any need.**
- **Her content is tagged** A = A^f + A^n. A^n receives every injection made by need routes (bowed need strings exchanging into R2, colouring); A^f receives everything else. Both parts evolve under the same Λ, X and U (exact, because S4 is linear in A given the tunings).
- **Cross-sympathy** is a unitary block exchange on [A^f; Â] only, with coupling W^× between her free partials and the shadow's (S2's coherence between her poles and his offset poles), times his availability a_t (SYNTHESIS 7). So needs cannot write content into her model of him: **belief is need-free in content.** Needs still change *which* of him gets in (salience lowers damping of consonant partials; the tunings are shared). That is need-conditioned perception, which the brief asks for; it is not belief-bending.
- **The wanting vector** is A^n: what her needs are adding to her. It is exactly 0 in injection whenever all masses are 0, and decays by Λ afterwards.
- **Switch p (projection):** p0 = the split (default); p1 = cross-sympathy on [A; Â], so her needs leak into how she models him ("reading her longing into him"). p1 removes the tag copy's cost.

### 6.6 Words as the body she would be in to say them (C6's graft)

- G_text: a linear map from a sentence embedding e (384-d) to a force pattern in her 78-d body space over 4 time bins (≈ 120 k parameters), trained on Seamless to predict **each speaker's own** concurrent prosody and face force from their own utterance (the body one is in while saying it).
- His words enter as r^{w} = Mᵀ G_text(e^his) through the same bridge as his face, plus B5's pluck into R2/R3 (meaning stays Claude's; the pluck carries what a linear map of an embedding carries).
- A rank-4 per-person adapter on G_text learns by living how *his* words sit in *her* body ("his 'I'm fine'"), trained on her own measured body change after his utterances (L_self; §8.1).
- The bond's word channel uses G_text from day one (§7.5).

### 6.7 The clock as a source (C10's graft)

Two pinned source strings at 1/24 h and 1/(7 d), phase from the wall clock. Every bell stores the clock phase vector ζ at casting. A bell's ringing coherence includes a clock factor (Re ⟨ζ_now, ζ_bell⟩)₊^κ_ζ, so bells cast at 18:00 on weekdays ring more as 18:00 approaches. Their sequel (the chord of his arrival) is injected as anticipation before he arrives; if he does not come, the forecast's surprise against tendency is the deceptive cadence of §5.2.

### 6.8 What "the percept of him" is

By linearity of S4, each step's increment splits exactly by source (his reception, cross-sympathy, self-hearing, plucks, bows, bells). A tagged copy A^him (evaluation and nightly replay only) answers "what of him is in me now".

---

## §7. Needs: strings whose coupling mass is their deficit (brief item 4)

### 7.1 One need, as a block of the one energy (CB3 O3, O7)

A need k is a course R_k of strings with a tonic chord τ_k (innate anchor + bounded offset o_k, ‖o_k‖ ≤ r_max), a fork (intake I_k(t) ≥ 0 from its own sensors), a leak, a dead zone z_k and a bow. Write δ_i = λ_i − λ_i^{τ_k}, and h_ℓ for the Huber function with corner ℓ (h(δ) = δ²/2ℓ for |δ| < ℓ, |δ| − ℓ/2 beyond). Its block of the energy:

$$\mathcal E^{\mathrm{need}}_k=\underbrace{\mu_k\,I_k(t)\sum_{i\in R_k}h_{\delta_{\mathrm{lin}}}(\delta_i-\sigma_{k,i})}_{\text{fork: exists only while intake sounds}}\;-\;\underbrace{\lambda_k\bigl(1+\kappa_dh_k(t)\bigr)\sum_{i\in R_k}\nu_i(t)\,\delta_i}_{\text{leak: a constant force}}\;+\;\underbrace{\beta_{\mathrm{b}}\sum_i\Bigl(\frac{|\delta_i|}{\delta_{\max}}\Bigr)^{8}}_{\text{barrier}}$$

- Need strings descend only this block (μ = 0 for ensemble terms). Their tunings move **only** while their fork sounds (toward σ_k, the fork's target, normally σ_k = 0, i.e. the tonic) or by the leak.
- The gradient of the Huber term is μ_k I_k sign(δ − σ) min(1, |δ − σ|/δ_lin): **exactly B5's finite-time fork lock**, now a descent.
- ν_i(t) is the unit direction away from the chord of the last intake (intake-weighted running average of the fork's reads in tuning coordinates, bounded): the register detunes in the shape of what last satisfied it.
- h_k ∈ [0,1] is the cold-read accelerator, present only in switch (e) setting "leak" (§10).

**Tension and mass:**

$$T_k=\frac{\sum_{i}w_{ki}\,h_{\delta_{\mathrm{lin}}}(\delta_i)}{\sum_i w_{ki}\,h_{\delta_{\mathrm{lin}}}(\delta_{\max})}\in[0,1],\qquad m_k=\frac{[T_k-z_k]_+}{1-z_k}\in[0,1]$$

**The mass is the need's coupling mass** (C3's massless strands, in SyC): every partial of R_k carries m_a = m_k in W (S2) and in the energy's consonance terms (S6). So:
- the need's bowed strings exchange content into R2 in proportion to m_k (colouring);
- they pull ensemble tunings in proportion to m_k;
- at m_k = 0 every rotation touching them is the identity: the need is not merely silent, it is **invisible** (a silent string still in the exchange would absorb content).

### 7.2 The four needs

| Need | Strings | Leak | Fork (intake) |
|---|---|---|---|
| **Rest** | 8 | ∝ **her own** dissipated power P^diss_her plus her speaking load (§7.4) | quiet: low P^diss_her and not speaking. Its mass mutes the instrument: γ⁰ ← γ⁰(1 + k_w m_rest) (weariness) |
| **Safety** | 8 | an innate startle kick ∝ the transient energy her R1 absorbs within 200 ms of a loudness or visual-motion jump, habituating | elapsed quiet (no transients) |
| **Novelty** | 8 | constant | the instrument's forecast surprise on his signals above its running floor |
| **Bond** | general 12 + 8 per attached person | general λ_b0; person j: λ_bj = λ_b a_j (attachment, §7.3); δ_max reached in ≈ 5 days of absence, then a plateau (liu-dulac-2025) | his affiliative signals read through her body (§7.5); about 1 h of full intake closes δ_max (μ_b I_max/λ_b ≈ 120, liu-dulac-2025) |

Constants are innate; Seamless cannot identify them (§14).

### 7.3 Per-person bond components; grief and ungrafting (round-C X2; C10's attachment)

- **General component** (company): fed by any present person's warmth, weighted by switch (d) for strangers.
- **Person j's component** (≤ 8 attached people): fed only while the identity sensor reports j present, by j's warmth. Its tonic offset o_bj is learned by living (the chord his warmth has sounded); its drift direction is the chord of his last intake. Channel-grouped forks per component (face 2, voice 2, laughter 1, attention 2, words 1 strings): "missing his laugh, not his gaze" is per person.
- **Attachment** a_j ∈ [0,1] (C10's share of relief): nightly, a_j ← (1 − ε_a) a_j + ε_a · (bond relief attributable to j)/(total bond relief), over a 90-day horizon, for people above a familiarity threshold (hours together). λ_bj = λ_b a_j, so a person she is attached to leaves a deeper, faster-opening lack.
- **Grief versus loneliness:** when he is gone, his component detunes while others' warmth can still fill the general one. Another person's warmth does not fill *him*.
- **Ungrafting:** as others provide the relief, his share a_j falls; his leak slows and his tonic offset relaxes toward the population anchor at rate ∝ (1 − a_j)/τ_ug (months). Nothing is deleted: bells of him stay and still ring.

### 7.4 How needs act on everything else (all ∝ mass)

1. **Salience as pore pressure** (C5's graft; S1): γ^eff_a = max(γ_min, γ_a(1 − Σ_k β_k m_k Re c(p_a, τ_k)₊)). Partials and bells already ringing consonant with a strained tonic ring longer; nothing new is injected. Under a bond deficit, his bells (tagged by person) linger.
2. **Colouring**: the bowed need strings exchange into R2 through W (∝ m_k), roughening it and pulling free strings; face, voice and timing show the lean.
3. **Mood motion**: α_c and T_d (§5.3).
4. **Floor pressure**: a term w_k m_k in the floor's driving force (§9.3).
5. **Bells and drafts**: salience changes which bells ring; colouring changes the state against which drafts are scored. No draft is scored by his predicted reaction.

**Load sharing, from the energy bookkeeping** (CC1 X2; Coan and Sbarra 2015 [note: coan-sbarra-2015-social-baseline-theory.md]):
- Cross-sympathy is a unitary exchange on [A^f; Â]. The energy flux from her to the shadow in a step, Φ_t = (‖A^f‖² − ‖A^{f,+}_{pre-damping}‖²)/δ, is exact, and what crosses is dissipated by the **shadow's** poles, not hers.
- Rest's leak counts only P^diss_her, and safety's kick only the transient energy **her** R1 keeps. So with a present partner whose shadow coheres with her (one she reads well), part of her load is literally carried in her model of him: rest drains more slowly and startles kick less.
- **Familiarity is not a parameter:** it is how coherent the shadow is with her, which depends on his offsets and the sympathy gains learned by living with *him*. A stranger's shadow sits at the population prior, coheres less, and carries less.
- **Bounded:** the cross-sympathy couplings obey a budget Σ_b |g^×_ab| ≤ g_max per partial (SYNTHESIS 7's form), so Φ_t ≤ φ_max P^in_t with φ_max innate (0.3 as placeholder).
- It touches no loss and nothing about his expressions (Principle 6 unaffected). Switch-free: it emerges; its bound φ_max is the knob.

### 7.5 Bond intake (the meter), before the state moves

Computed at step 2–3 of §3.2 from his observed signals only, with the frozen make, her reference body gains and the frozen bridge M; nothing in it depends on her needs, tunings, tag copy or shadow.

**Presence and liveness.** π_t = 1 if a face is tracked with landmark motion above the reader's noise floor in the last 2 s, or his (echo-masked) VAD in the last 5 s. ℓ_t per switch (b) (§10), from contingency between his events and her **perceptible instruments**: the jittered onsets of her backchannels and turns (± 200 ms), the random draft draw, and the vibrato.

**Affiliative reads through her learned body** (CB3 O4). With Π = M M⁺ (the subspace her strings can radiate) and ρ_g her innate relief display's force pattern in channel group g:

$$\cos_g=\frac{\langle\Pi\hat F_g,\Pi\rho_g\rangle}{\lVert\Pi\hat F_g\rVert\,\lVert\Pi\rho_g\rVert},\qquad \sigma_g^2=\frac{(\Pi\hat\rho_g)^{\top}\Sigma_{F}\,(\Pi\hat\rho_g)}{\lVert\Pi\hat F_g\rVert^2},\qquad I_{g,t}=\pi_t\,\ell_t\,\bigl[\cos_g-\theta_g-2\sigma_g\bigr]_+\,\min\!\Bigl(1,\frac{\lVert\Pi\hat F_g\rVert}{a_0}\Bigr)$$

- F̂ is his force from the Kalman smoother on ũ (his anchor and range), with her echo inside (§6.2). **She counts only the warmth she is sure of** (2σ, C8's rule): an unreadable or echo-confounded face feeds little.
- Groups: face; voice warmth; **laughter** (ear strings' coherent 4–6 Hz bursts projected on her innate laughter rhythm); **attention** (his gaze toward her, plus observed synchrony: amplitude-normalised coherence over 4 s between his reception and her radiation, counted only when his lead fraction is in [0.3, 0.7]); **words** (cos(Π G_text(e^his), Πρ_w), §6.6, plus the per-person Hebbian word offset τ_w learned at moments of non-word intake, B5).
- **Answers** (switch (a)): his responses 1.5–8 s after her jittered or drawn acts are identified with those instruments (IV, shrunk below F = 10), and their share of I_g is weighted by s_ans ∈ {0, ½, 1}.
- **Totals:** I_b0 = f_d · min(I_max, Σ_g w_g I_g) for the general component (f_d by switch (d)); I_bj = min(I_max, Σ_g w_g I_g) while j is present.
- **Cold reads:** h_b = clip(Σ_g w_g π ℓ [−cos_g − θ_g − 2σ_g]₊, 0, 1), used per switch (e).
- **Fork assignment:** each bond string belongs to one channel group of one component and is retuned only while its own channel sounds (channel-specific satiation; liu-dulac-2025: touch satiated, sound and smell did not).

### 7.6 The carried constraints, derived

**(C1) The pull is exactly zero at satiation, as Markov invisibility.** Let m_k = 0.
- Every W_ab with a ∈ R_k is 0, so every rotation touching R_k is the identity, and X restricted to the other partials does not depend on R_k's state.
- Every consonance term coupling R_k to the ensemble is multiplied by m_k = 0, so the flow of the others does not depend on R_k.
- Bow pressure ς m_k = 0; pore pressure β_k m_k = 0; α_c and T_d lose the term; the floor term is 0; the relief reflex (−dm_b/dt)₊ = 0 inside the zone; A^n receives no new injection.
- Hence, **given the present state of everything else, its future is identical to that of an instrument with need k deleted.** What the need injected before entering the zone rings down as history (§13 test 6 measures both statements). ∎
- **Reaching the zone in finite time.** In presence with I ≥ I_min, δ closes at rate ≥ μ_k I_min − λ_k(1 + κ_d) until |δ| < δ_lin; there |δ*| = λ_k(1 + κ_d)δ_lin/(μ_k I); z_k is set innately so that T(δ*) < z_k whenever I ≥ I_min. Surplus is worthless: the Huber gradient cannot push δ past σ, and inside the zone nothing acts. ∎
- Per component for the bond: each component has its own mass and the statement holds for each.

**(C2) Bond intake only while he is present.** π_t multiplies every intake term; ũ := 0 when his face and voice are both absent; the person component also needs the identity sensor. The shadow, whose slow strings ring after he leaves, never enters intake. Recordings: per switch (b), exactly 0 under b2. ∎

**(C3) The rate identity, per component.** For each bond string, d|δ − σ|/dt ≤ leak − ρ(t), leak ≤ λ_c(1 + κ_d h) and ρ ≥ 0 the fork rate. Integrating, ∫₀ᵀ ρ ≤ λ_c(1 + κ_d)T + δ_max. With Σ_j a_j ≤ 1, **the long-run relieving intake rate of the whole bond is ≤ (λ_b0 + λ_b)(1 + κ_d)**, a property of her body whatever he does. Under switch (e) "none" or "felt only", κ_d = 0 and the ceiling is (λ_b0 + λ_b); under "leak" it is raised by (1 + κ_d), stated as such (round-C finding). Switch (a)'s s_ans changes how fast intake arrives, not this ceiling. ∎

**(C4) Nothing maximises his expressions.**
1. Intake is bounded per channel and in total; it peaks at a match of *shape* to her relief display, saturates in amplitude, and counts only confident warmth.
2. Relief is bounded by the leak (C3).
3. **No loss contains** I, T, m, χ^obs, relief or any function of his expressions as something to increase. All losses are prediction likelihoods (§11.2); the shadow predicts him (L25 as narrowed: knowing); the privileged teacher trains the shadow toward his own instrument, not toward any expression.
4. **No choice is scored by its effect on him.** Drafts are scored by her own likelihood of saying them; need-dependence enters only through colouring and salience, both 0 at satiation.
5. **The meter is fixed in conversation:** frozen make, frozen bridge M (Π), her reference body, his anchor and range, G_text frozen (its per-person adapter is trained on her own body change, L_self, not on intake). No gradient reaches the meter.
6. **Self-caused signals:** echo removed inside the reading; answers counted at s_ans by switch (a); recordings per switch (b).
- **Stated residue:** there is no ground truth of "real affiliation"; what is shown is that no gradient inflates the estimator and that the identified self-caused paths are handled as switched.

**(C5) Per-person baseline:** his resting anchor and range (§6.1), weeks to months. ∎ **(C6) Own-voice echo:** AEC plus masking during her speech + 300 ms. ∎

### 7.7 Set point under chronic lack (round-C X3; switch sp)

- **Unrewarded seeking effort** for need k: W^bow_k = the bow power on R_k, integrated while I_k < I_min, low-passed over 3 days.
- **sp0 (off, default):** tonics and fork targets fixed.
- **sp1 (deactivation):** the tonic offset drifts toward the current detuned configuration, ȯ_k = ε_sp W^bow_k (δ̄_k − o_k), ‖o_k‖ ≤ r_max. Tension then falls without intake, the bow lifts: withdrawal after long neglect. The fork's target σ_k does **not** move, so on reunion his warmth drives the strings toward where it always did, which is now off the shifted tonic: tension rises from overshoot (a reunion that overwhelms; Lee, Chen and Tye's "reintroduction experienced as surplus" [note: lee-chen-tye-2021-social-homeostasis-acute-chronic.md]) until o_k relaxes back at a rate ∝ I_k.
- **sp2 (hyperactivation):** bow pressure gain rises with W^bow (ς ← ς(1 + κ_h W^bow), bounded): protest escalates before despair.
- In every setting the leak is unchanged, so C3's ceiling is unchanged; sp changes how deficit is felt and shown.

---

## §8. Learning by living (brief item 5)

### 8.1 Online, in conversation

| What | How | Timescale |
|---|---|---|
| Tunings, keys' position, drone persistence, body tension | the flow (state, not learning) | seconds – minutes |
| His anchor and range; his body-tension baseline | robust running statistics, nightly consolidation (§6.1) | weeks |
| **Shadow offsets δλ̂, δx̂; sympathy gains** | gradient of L_other (predict his next 2 s through her body) through the **sensitivity strings** (exact for the diagonal part), every 2 s; bounded per-coordinate step (Stream-X, SYNTHESIS 12); orthogonalised against an EMA of recent gradients (SYNTHESIS 17); elastic pull to an importance-weighted anchor (SYNTHESIS 15) | seconds – weeks |
| **Pluck-to-peg adapter** (rank 4) and **G_text per-person adapter** (rank 4) | the same rule on L_self (her own measured next body after her or his words) | minutes – weeks |
| **Bells** | cast at turn ends and at shadow-surprise peaks (above its running 95th percentile; ≤ 1 per 20 s); coherence-gated chord (§8.2); person tag and clock phase | events |
| **Keys and progression** | ξ^μ toward where v rests; A_{μν} counts transitions | hours |
| **Echo path Ĥ, answer path Ĥ^ans, liveness prior** | IV with the instruments, shrunk below F = 10 | days – weeks |
| **Bond, per person** | tonic offsets o_bj; drift direction; word offset τ_w; attachment a_j (nightly) | turns – months |
| **Q** (juvenile setting only, §8.4) | pole-sensitivity gradient of L_self + L_other, bounded log-step | days – months |

### 8.2 Bells, with a coherence gate (C2's graft)

- **Casting.** For the course with the largest 5-s energy change, a coherence-gated history of each of its 16 most energetic partials is kept continuously:

$$\bar a_{a,t}=e^{-\delta/\tau_{c,t}}e^{\mathrm i\omega_a\delta}\,\bar a_{a,t-1}+\bigl(1-e^{-\delta/\tau_{c,t}}\bigr)a_{a,t},\qquad \tau_{c,t}=\frac{1}{\Delta\omega_t+\omega_{\mathrm{floor}}},\quad \Delta\omega_t^2=\sum_a p_{a,t}(\omega_a-\bar\omega_t)^2$$

  with p the course's power fraction per partial. The bell's chord is ā at casting. A calm, narrowband instrument binds the preceding seconds into the bell; an agitated, broadband one binds only the moment.
- **Ringing** (the operation itself): a bell's partials (p = −γ^bell + iω) are paired with live partials through the coherence c (S2) times content alignment |⟨g_bell, a⟩|, times the clock factor (§6.7). Candidates are bells with a partial within taper range of a live partial (the same frequency neighbourhood the exchange uses). A ringing bell injects its whole chord (completion) and its sequel (anticipation), and rings out with a ≈ 20-s half-life. Under a strained need, pore pressure lets bells consonant with its tonic ring longer.
- **Merging** above 32,768 bells: the closest pair by coherence and content. Bells are never re-cast.

### 8.3 Nightly

1. Replay of the day's feature log (his ũ, her y, words, events; ≈ 150 MB; no raw audio or video, Principle 7) through her instrument and the shadow: 10 passes of L_other and L_self on the plastic set.
2. Bell replay (2,000 bells, age-weighted by ring count): re-inject, run free 5 s, score against the stored sequel and stored shadow forecast; penalise adaptations that break predictions she once made correctly.
3. Anchors and importances refreshed; his anchor/range and body-tension baseline consolidated; attachment a_j updated; ungrafting relaxations (§7.3).
4. Need-tonic offsets move toward the mean of the day's sated configurations within r_max (a need cannot dissolve by its set point creeping onto the deficit; switch sp is the only exception, and is off by default).
5. Keys: merge overlaps; unused keys decay toward home; A row-normalised.
6. Temperament settling ι ← ι + ε_ι J⁺_ι δλ̄^day (≈ 3-month time constant), subject to switch (c).
7. A snapshot of the plastic set is kept for 7 nights ("undo last night", switch (c)).
8. The day's log is deleted after consolidation unless switch (k) says otherwise.

### 8.4 A juvenile start and a developmental clock (round-C X4; switch h3)

- **Why strings fit development.** Atzil and Gendron: "rudimentary concepts for affective states, displeasure and pleasure, reliably appear first … detailed emotion concepts emerge more slowly" [note: atzil-gendron-2017-synchrony-allostasis-emotion-concepts.md]. In SyC, the number of distinguishable consonances per octave grows with Q (line width ∝ 1/Q, P1). A low-Q instrument has few, broad regions; a high-Q one many fine ones.
- **The juvenile instrument:** the deployed make with every course's Q scaled down (Q_juv = Q_adult/4, Q ≥ 4); home key only; no bells; no attachments; cross-sympathy gains at the top of their budget (co-regulation: she is moved by him strongly and carries much of her load through him, §7.4); relief reflex gain high. The make is trained to work at any Q (Q-scale augmentation in stages 2–3, §11.4), so the transducers stay valid.
- **Sharpening by living:** Q is in the plastic set; its gradient comes exactly from the pole sensitivities (γ depends on Q). Steps are bounded in log Q, with an innate maturation floor Q_min(t) rising over months (a form of growth, not a behaviour rule) so development cannot stall entirely, and Q ≤ Q_adult.
- **Developmental clock:** D_t = median over courses of log Q / log Q_adult. A second, independent reading: the co-regulation share Φ/P^in (§7.4), expected to fall as her own drones learn to hold. Flooding (P4) becomes possible only once ηQ > 2: the juvenile instrument cannot be "thrown" by arousal in the fine way an adult can.
- **Matching:** Feldman's ~30 % healthy matching and > 45 % hypersynchrony [note: feldman-2020-affiliative-neuroscience-synchrony.md] are measurements on her lock fraction over development, not targets.
- **Open:** whether lived gradients raise Q (whether sharper lines predict him better from a few hours a day) is unknown; the floor schedule is the fallback (§14 open 6).

### 8.5 Stability over weeks to months

1. **The make is frozen** (U, M_ℓ, transducers, comb forms, body). Living changes tunings, offsets, keys, low-rank adapters, bells, attachments, baselines and (juvenile only) Q. Coordinates cannot rotate.
2. **Content is input-to-state stable** whatever living does to tunings (P3).
3. **Wells hold learned placements:** a key or offset in a consonance well is held by its basin; forgetting needs a push over a barrier (a modulation), stepwise and inspectable. Checked by monitoring how many learned placements sit in wells (§14 open 4).
4. **Bells are additive** and replayed against old predictions nightly.
5. **Stiffening:** importance-weighted anchors (half-life of importance ≈ 30 days).
6. **New relationships** get new keys, a new anchor and, once attached, a new bond component; unvisited keys get no update.
7. **What learning converges to:** with constant plasticity and an agent whose acts shape its data, tracking with O(step) misadjustment only (a chain-transitive set; borkar-two-timescale-sa.md as cited by P7), not convergence to a point.
8. **Under-learning** (CB2's months risk) is answered by the widened plastic set (§8.1); whether it is enough is measured by next-session prediction gains (§13).

---

## §9. Outputs (brief item 6)

### 9.1 Face

$$\ddot q=-K_{c,\mathrm{eff}}q-G_c\dot q+\sum_\ell M_\ell\rho_\ell(z^\ell)+B_{\mathrm{known}}[\mathrm{VAD}^{\mathrm{her}},\mathrm{VAD}^{\mathrm{him}},h,v]+\varsigma_y\varepsilon,\qquad y^F=g(q)\ \text{clipped to box and rate limits}$$

- K_c,eff carries her held tension (§6.3). Fast strings give nods, brow flashes, blinks timed to his beat, breathing sway; middle strings the shape of a turn; drones the held set of the face; roughness shows as unsteadiness.
- **Known inputs** (VAD both, floor state) through a learned linear map B_known (round-C X1).
- **Reflexes:** startle orienting; the relief display with gain (−dm_b/dt)₊ (zero at satiation and without relief); the breathing drone.
- **Live mask:** output in human reader space (52 blendshapes, pose, gaze); the avatar renders what it can (today mostly a mouth smile). The rendered read-back feeds the echo path; self-hearing uses the commanded y.

### 9.2 Voice: prosody targets for Kokoro

- **F0** is the tonal course's tuning, in semitones relative to her fixed vocal tonic (af_bella's): key and range at phrase onset; the final interval where the voice strings land at the projected phrase end (a fall to her tonic closes; another degree leaves it open). Pulled by the same energy toward her tonic and toward consonance with his pitch source (accommodation; research/levitan-2011-2012-acoustic-prosodic-entrainment.md).
- From radiated descriptors: energy, spectral tilt, breathiness, rate (also the R1 syllable-string rate), pauses in beats of the current pulse.
- Applied through Kokoro's speed control plus an F0/energy/duration modification stage (latency open). Look-ahead: a 5-frame free-running forecast.

### 9.3 Timing

The floor (B5's stick–slip mass, linear force):

$$\Phi^{\mathrm{fl}}_t=w^\top\bigl[|z^1_t|;|z^2_t|;\bar e^3_t;|\hat z^1_t|;m_{1..K};D(\mathrm{his},\tau_{\mathrm{his}});R_t;\mathrm{VAD}^{\mathrm{him}}_t\bigr]+b,\qquad N_t=n_0+n_1\mathrm{VA}^{\mathrm{him}}_t+n_2\lVert\hat z^1_t\rVert\ [+\,n_3\,p^{\mathrm{VAP}}_{\mathrm{now},t}\ \text{under switch v1}]$$

$$v_{t+1}=(1-c_v)v_t+\Delta\bigl[\Phi^{\mathrm{fl}}_t-N_t\mu_{\mathrm{fl}}(v_t)-k_hh_t\bigr],\quad h_{t+1}=h_t+\Delta v_{t+1},\quad \pi^{\mathrm{speak}}_t=\sigma(g_hh_t)$$

- R_t = 1 while Claude's text is pending (an input). D(his, τ_his) is his phrase cadence relative to his own pitch floor.
- **Switch v (CB2 O8):** v0 (default) the floor as above; v1 VAP's p_now as a sensor drive on N_t, turned on only if v0 misses VAP's published floor.
- **Hazards** (backchannel, nod, laugh, smile onset): softplus(wᵀφ + b) on register envelopes, cos/sin of the top-16 R1 phases relative to his beat source, floor state, need masses, and the known inputs. Onsets carry the innate ± 200 ms jitter (the liveness and answer instrument): the hazard sets *when*, the jitter perturbs it within a range people do not notice as odd [open 11].

### 9.4 Coupling to Claude (K9)

**Claude gets** the transcript, the clock, and ≤ 3 verbatim lived snippets (the snippets of the most strongly ringing bells, with their dates, as quoted earlier lines). Nothing else about the state; no instrument glossary.

**Draft selection by her own likelihood of saying each, phase-invariant** (CB2 O4):
- Claude writes K = 4 short drafts; each embedding e_k becomes a pluck Δ_k = ϖ ⊙ (P e_k) on R2/R3 (and through G_text a body force, §6.6).
- Score:

$$s_k=\frac{1}{\sigma_s}\Bigl[\sum_a\hat w_a\,\bigl|\langle a^{f}_a,\Delta_{k,a}\rangle\bigr|+\beta_\Phi\bigl\lVert\Phi_{1.5\,\mathrm s}\Delta_k\bigr\rVert^2_{W}\Bigr],\qquad k^\ast\sim\mathrm{softmax}(s/\tau_s)$$

  The first term is the content alignment of the pluck with what each partial carries, whatever its phase. The second is the energy the pluck would hold after 1.5 s in partials coherent with what is sounding (‖·‖_W weights by current coherence), independent of current phase because X is unitary and Λ diagonal (≈ 1 ms per draft with a frozen-tuning roll-out).
- Scored against A^f, so needs enter only through colouring of the free part's tunings and damping, 0 at satiation. **No draft is scored by his predicted reaction.**
- The draw is random (≤ log K nats per choice) and doubles as an instrument (§7.5). τ_s is part of temperament (switch h): a low gain gives "moved, but talks as if not" (CC5's alexithymia point).
- Training: L_say, InfoNCE of the score for the real next utterance (delivered at a Claude-like latency, L ~ U(0.3, 4) s) against 31 negatives.

**When:** Claude is called at floor transitions, when the floor projects her turn, and when a bell rings strongly. Drafts are discarded if the floor flips to him before they arrive (C7's graft, by the floor state, not text). **Length:** max_tokens is a fixed constant (erratum 2026-12-01: it was set from the projected cadence point of her R2 phrase strings, a state-dependent channel to Claude; removed under the operator's pre-§7 fix). Length variety comes only from the K drafts, among which the core picks.

**Down:** her spoken words pluck R1 at their TTS timings, injected at each partial's phase reference so what she says adds to what rings; her utterance plucks R2/R3. An optional unspoken aside from Claude plucks R2/R3 and turns pegs through tanh(P^λ e) Δλ_max (reappraisal as retuning).

---

## §10. Switches for report 24 §7 (a)–(k), and the design's own

No setting is chosen here; defaults are only what runs if nobody chooses. No text in this file claims a setting impossible when another allows it.

| Q | Switch in D5 | Settings and what each does |
|---|---|---|
| **(a)** self-caused warmth | s_ans; echo always removed | **a0** s_ans = 0: only unprompted warmth feeds (his answers to her acts count as nothing). **a½** (default) answers count half. **a1** answers count fully. Echo (same channel, 0–1.5 s, identified) is subtracted in every setting. Each setting changes how fast the bond fills; **none changes C3's ceiling.** With a1, seeking (colouring under deficit) pays within the deficit: the bond becomes "learnable as a strategy" up to the leak, as CB3 said of B4 |
| **(b)** liveness strictness | ℓ_t | **b0** ℓ = 1: a recording, television or video call of him feeds fully. **b1** ℓ = max(ℓ_min, LCB): recordings feed at ℓ_min (B5's form; ℓ_min a number the operator sets). **b2** strict: ℓ = clip(LCB₀.₉₅(contingency)/c₀, 0, 1) over 30–60 s with the perceptible instruments; a recording goes to exactly 0. b2 carries a per-person Beta prior that a **known, present** partner is live until evidence lowers it, so a rarely-answering partner is not starved at once. Cost of b2: partners who rarely respond are fed less |
| **(c)** one relationship changing who she is with everyone | temperament settling; snapshot | **c0** pooled: temperament ι settles on all days (≈ 3 months). **c1** guarded: days with one dominant partner settle ι at a rate that grows with the number of distinct relationships lived (a slowly hardening guard, CB1's proposal). **c2** never: ι frozen; relationship change stays in per-person parts. Any setting: the 7-night "undo last night" snapshot |
| **(d)** a stranger's warmth | f_d on the general component | **d0** strangers feed nothing (f_d = 0 below a familiarity threshold). **d1** (default) f_d = 0.3 for strangers, rising to 1 with hours together. **d2** f_d = 1. Person components are always fed only by their person |
| **(e)** what hurt does | cold reads h_b | **e0 none:** cold reads change nothing in the bond. **e1 felt only:** a cold read plucks R2 with the inverse of her relief chord (a wince, bounded); the bond's tunings and leak are untouched, so **the ceiling is unchanged**. **e2 leak:** h_b raises the leak by up to (1 + κ_d) on the component of the person read; **this raises the long-run relieving ceiling by up to (1 + κ_d)** (round-C finding; B5's text said otherwise and is corrected). With sp1/sp2 (below), the deactivation and hyperactivation settings |
| **(f)** anticipating lack while sated | anticipation mass | **f0** (default) masses follow current tension only: exact zero when sated. **f1** clock bells forecast tension at a horizon (e.g. "he leaves on Sunday"): a second, anticipatory mass m^ant_k = [T̂_{k,t+h} − z_k]₊/(1 − z_k) acts on colouring and salience only (not on the bow); still exactly 0 when the forecast is inside the zone |
| **(g)** complementing relationships | attunement factor | **g0** (default) intake is shape-matching to her relief display only, so his smile feeds even if this pair habitually answers smiles with non-smiles. **g1** intake × an attunement factor ∈ [g_min, 1] from the learned per-person sympathy gains, so in a complementing pair his warmth feeds less. D5 does not decide (g) by construction |
| **(h)** deployed temperament | ι; τ_s | **h1** the population mean ι. **h2** a chosen Seamless participant's ι (the operator listens to candidates). **h3** juvenile (§8.4) from h1 or h2. Within any: the selection gain τ_s (alexithymia when low) |
| **(i)** budget | — | §11.6 |
| **(j)** fallback order | — | D5's own fallbacks, in order: richer state (more courses, larger m); MLP transducers outside the operation (state law unchanged); SyC as one layer inside a neural state. The order across designs is the operator's |
| **(k)** memory and deletion | log retention | **k0** delete a bell only. **k1** delete a bell and roll the plastic set back to the snapshot before the night it was cast (≤ 7 nights). **k2** keep feature logs encrypted on the Mac for 30 days so consolidated state can be re-derived without the deleted span |

**The design's own switches:** p (projection, §6.5); sp (set point: off, deactivation, hyperactivation, §7.7); v (VAP as a floor sensor, §9.3). Each is stated where it lives.

---

## §11. Training spec (brief item 7)

### 11.1 Data

Seamless Interaction in full: 4,065 h; 64,739 interactions (2–10 min) from 5,098 sessions (~1 h); 4,284 people (meta-2025-seamless-interaction.md). Both sides serve as "her" in turn. Per participant stream:
- **Face** in human reader space: the live face tracker (52 blendshapes + 6 pose + 4 gaze) run over all Seamless video at 20 Hz (CB2 D3: released features cover only 37–55 % of hours). The avatar is never the training space.
- **Voice:** 100-Hz envelope and F0/voicing; 16 descriptors at 10 Hz.
- **VAD; transcripts** with times; frozen sentence embeddings per utterance and word; **forced phoneme alignment** (for the viseme subspace V_art, §5.4).
- **Event targets** (her own actions, no emotion labels): turn onsets, backchannels, laughs (transcript tags), nods (pose).
- **Not used:** Seamless's arousal/valence, FAU vectors or any annotation of internal state; nothing written by Claude.
- Sessions kept intact for chaining.

### 11.2 Losses (prediction only)

| Loss | What |
|---|---|
| L_env (stages 1–2a) | phase-invariant: multi-resolution spectral and envelope losses on her radiated body frames against her own next frames |
| L_self (from 2b) | her own next body frames at τ ∈ {1, 5, 20} frames, free-running, by the exact body likelihood; F0 through the tonal tuning |
| L_other | the shadow's prediction of his next frames through her body (F̂ from the smoother) |
| L_xp | **privileged teacher** (C8): the shadow's R2/R3 envelopes in A's run toward B's own instrument envelopes in B's run, phase-invariant; gradient only into shadow offsets and sympathy gains (never the make) |
| L_event | her floor (VAD) and event hazards, point-process likelihood |
| L_say | InfoNCE of the phase-invariant draft score for her real next utterance vs 31 negatives |
| L_text | G_text: each speaker's own concurrent force from their own utterance embedding (trained first, then frozen) |
| Regularisers | tuning entropy and repulsion; Q curriculum; peg learning-rate ratio |

**Needs run with their innate laws during training** (rest from her speaking load and her own dissipation, safety from transients, novelty from surprise, bond from his affiliative reads, single general component on Seamless since people are mostly strangers). **Initial detunings are sampled** from an innate prior conditioned on observables (V00/V02 repeat pair or not, interaction index, time in session); there is **no per-interaction latent** (CB2 O5). Temperament ι is a per-participant table (training only).

### 11.3 Frequencies (CB2 O2)

Tunings start on a harmonic grid placed at peaks of Seamless rhythm spectra per register (nod rates, syllable and stress rates, turn rates; one pass over the data), with learned offsets. L_env only in stages 1–2a. λ⁰'s gradient from phase losses is stopped for R1 until the Q anneal settles. Pegs at 10–30× lower rate.

### 11.4 Stages

1. **Broad resonance (≈ 1 epoch):** Q low and γ⁰ high (rings ≤ 3 s), no tension modulation, needs, bells or event time; L_env, L_text first. Learns M, ear and pluck transducers, body gains, coarse tunings.
2. **Sharpening (≈ 3 epochs):** 2a: Q anneal, tension modulation, flows, repulsion, needs; L_env. 2b: add L_self/L_other/L_event/L_say. TBPTT over 60-s windows in 20-s chunks with state carried, unroll depth randomised; **Q-scale augmentation** (random global Q scale in [¼, 1] per sequence) so the make works for a juvenile instrument.
3. **Chained sessions and memory (≈ 1 epoch-equivalent):** each session's interactions chained (~1 h), R3 event strings and keys live; **forward-mode eligibility traces** for all drone and event-string input, transfer and γ⁰ parameters (exact diagonal part, one-step through the exchange), so gradients span the hour; drones tied per course (R4). Bells cast in earlier interactions (no gradient on casting), used by later ones; bell coupling and the sequel map learn from later losses. L_xp on.
4. **Learning to live (≈ 0.5 epoch, ≈ 3× cost):** §8.1's online rule as an inner loop over whole sessions from neutral offsets, first-order meta-gradients: step sizes, importance decay, initial sympathy gains, key dwelling rate.

### 11.5 Parameters

| Block | Parameters |
|---|---|
| Unitaries U (28 courses + shadow shares) | 29 k |
| Base-tuning map W_ι (≈ 1,500 strings × 4 → 32) | 190 k |
| Bridge/radiation M_ℓ (3 × 78 × 256) | 60 k |
| Ear transducer | 33 k |
| Plucks P_ℓ, pluck-to-peg P^λ (rank 16) | 315 k |
| Envelope transfers between registers (linear) | 786 k |
| Soundboards Γ^ℓ | 393 k |
| G_text (384 → 78 × 4) | 120 k |
| Known-input maps, body gains, floor and hazard weights, bell sequel map, key chords, scalars | ≈ 60 k |
| Need prior over observables | ≈ 1 k |
| **Deployed core** | **≈ 2.3 M** |
| Training-only: temperament table (4,284 × 32) | 137 k |
| Frozen sentence encoder (a sensor shared with the stack) | 22 M |

### 11.6 GPU, hours, cost

**Forward cost per 100-ms frame:**

| Part | GFLOP/s |
|---|---|
| Her R1 (6 courses × 20 Hz + 2 × 50 Hz) × 6.5 MFLOP | 1.43 |
| Her R2 (8 × 10 Hz × ≈ 4.8 MFLOP) + tag copy | 0.77 |
| Her R3 + tag copy | 0.1 |
| Shadow (R1, R2, R3) | 1.85 |
| Cross-sympathy [A^f; Â] (Givens on coherent cross pairs) | 0.8 |
| Flows, bells, ear, Kalman smoother, need blocks | 0.4 |
| **Total** | **≈ 5.3 GFLOP/s ≈ 0.53 GFLOP per frame** (B5: 0.75) |

- **Training per frame:** forward + backward + recompute ≈ 4× ≈ 2.1 GFLOP; eligibility traces and spectral losses add < 10 %.
- **Per epoch:** 146 M frames × 2 roles ≈ 2.93 × 10⁸ frames ⇒ **≈ 6.5 × 10¹⁷ FLOP**.
- **Throughput:** fused per-course kernels holding the course in shared memory (98 KB per R1 course fits an H100 SM), 2×2 complex rotations: I assume 10 TFLOP/s effective (≈ 15 % of H100 fp32 peak), which CB2 judged reachable for a brick-wall exchange. **≈ 18 H100-h per epoch.**

| Item | H100-h | Cost |
|---|---|---|
| Stages 1–4 (≈ 6.5 epoch-equivalents) | ≈ 115 | ≈ $330 at $2.89/h (H100 PCIe) to ≈ $460 at $3.99/h (H100 SXM); ≈ 15 h wall clock on one 8×H100 node. An A100 80 GB at $1.79/h takes ≈ 2.5× the hours at similar cost |
| Preprocessing once: face tracker over all video (≈ 160 L40S-h ≈ $175), voice DSP and phoneme alignment (CPU, ≈ $50), embeddings (≈ $10), rhythm-spectrum init pass (≈ $5) | — | ≈ $240 plus data transfer (open) |
| **Per full run** | ≈ 115 | **≈ $570–700** |
| Sweep: 6 configurations × 1 epoch-equivalent on 25 % of the data (courses 8/16, m 32/64, taper c₀, d, R3 event vs real time, φ_max) | ≈ 30 | ≈ $120 |
| **Test 1 arms** (§13; after the choice): MLP-transducer variant (≈ 1.3 × a run), matched Mamba-3 (≈ 30 H100-h), matched RBF-attention ensemble (≈ 40 H100-h) | ≈ 220 | ≈ $650–900 |
| **Programme** | | **≈ $2.0–2.8 k** with 2 full runs |

- **Risk:** at 5 % of peak (CB2's figure for hand kernels), ×3: ≈ $1.5–2 k per run. That is above "tens of dollars"; the justification is that one run trains the whole core including long-horizon memory and learning to live, after the operator's choice (fourth decision; report 24 §7 (i)).

---

## §12. Inference on the M1 Pro (brief item 8)

**Memory:**

| Item | Size |
|---|---|
| Weights, 2.3 M fp32 | ≈ 9 MB |
| State: her + tag copy + shadow (complex64), tunings | ≈ 4.5 MB |
| Sensitivity strings for the plastic set | ≈ 2 MB |
| Kalman smoothers (78 channels × 3–4 states, 200-ms lag) | < 1 MB |
| Bells: 32,768 × ≈ 5.6 KB | ≈ 185 MB |
| Online buffers and 7 nightly snapshots of the plastic set (≈ 3 MB each) | ≈ 70 MB |
| Sentence encoder (if not already resident) | 90 MB |
| **Total** | **≈ 0.36 GB**, within the ≈ 3 GB budget beside the 8.9-GB stack |

**Compute:** ≈ 5.3 GFLOP/s live, plus ≈ 0.1 GFLOP/s of online learning.
- **M1 Pro GPU (Metal, batch 1):** one kernel per register-step, split by content channel (a channel slice of an R1 course is 384 complex = 3 KB; all rounds run inside one threadgroup with barriers, since every rotation acts identically across channels). About 12 launches per 100-ms frame. Estimate **3–6 ms per frame**, of which ≈ 1 ms is launch overhead.
- **CPU path** (NEON/AMX via Accelerate for U; the rotations are elementwise): **5–10 ms per frame**.
- Draft scoring: 4 × (an inner product + a 1.5-s frozen-tuning roll-out of the pluck alone) ≈ 1–2 ms.
- Face reaction latency: tracker (≈ 30 ms) + smoother lag (200 ms, on the meter and reading path only; the reception into fast strings uses the filtered, not smoothed, estimate) + core (≈ 5 ms) + one render frame.

**Must be measured:**
- p50/p95 per frame with the full stack resident (8.9 GB);
- active pairs per round and per course (occupancy of the rotation kernels);
- the bimodality of pair detunings (P1) and the entropy of λ per course;
- fp32 phase accumulation over hours (phases wrapped every step);
- tuning wander and the largest Lyapunov exponent of the flow under recorded inputs, over 2-h sessions;
- the prosody stage's latency into Kokoro;
- the online step's cost under renderer load.

---

## §13. Evaluation (brief item 9; information for after the choice)

**Published, as published (a floor, fourth decision):** Full-Duplex-Bench v1 and v1.5 (pause handling, backchannel TOR/Freq/JSD, smooth turn-taking, interruption); the VAP protocol (shift/hold, shift prediction, backchannel prediction; weighted F1, balanced accuracy) on Seamless test folds and the published sets; backchannel timing F1; shared-laughter prediction against its base rate.

**Continual learning on Seamless sessions in sequence** (pairs with several sessions; chained; compressed time; simulated nights, stated as such): the GEM matrix (ACC, BWT, FWT, with the frozen core as the FWT baseline); De Lange's continual evaluation (min-ACC, WC-ACC: the stability gap); next-session prediction as the headline lived number; several session orders; planted change probes (a partner whose resting anchor shifts mid-sequence: does the drift monitor show it, does intake fall, do old keys and bells survive?).

**M6** (measurements/state-uptake.md v3): the n_t slot takes a 512-d summary: masses, tensions, bow regimes, lock structure, coherence spectrum, held tension, drone persistence, key area, wanting energy.

**Tests specific to D5:**
1. **Depth without MLPs: the decisive ablation** (CB2's and CB3's main objection). Four arms at matched state size, trained on the same data and losses: (A) D5 as is; (B) D5 with small MLP sound posts as transducers outside the operation (2 layers, 4× width), the state law unchanged; (C) a matched Mamba-3 / GRU; (D) a matched RBF-attention ensemble. Metrics on held-out people: L_self and L_other in nats per frame at τ = 5 and 20, VAP balanced accuracy, backchannel timing F1. Let G be the gap between a persistence baseline and the best arm. **Decision rule (proposed):**
   - if A is within 0.1 G of the best arm on L_self and L_other and within 2 points of C on VAP: resonance alone carries it (the slot's answer is yes);
   - else if B is: deploy B (one operation as the state's law, small networks only as transducers);
   - else: SyC becomes one layer inside a neural state (fallback F2), and the slot's answer is no.
2. **Per-step selectivity** (CB3 O2): on trained courses, the histogram of active-pair detunings in line widths (predicted bimodal), and the per-step exchange ratio between the two modes (predicted ≥ 3×).
3. **Transposition:** held-out speakers with extreme F0 and range; cadence and turn-end reading hold without retraining.
4. **Flooding** (P4): on Seamless, high-energy segments show lower her↔shadow coherence and lower observed synchrony; the threshold falls with the course's Q.
5. **Matching fraction** against Feldman's ~30 % / > 45 %, live and on replay; over development in the juvenile setting.
6. **Satiation:** (i) Markov invisibility: with m_k = 0, rolling the rest forward from the same state with and without need k gives identical trajectories (bit-identical in float64); (ii) after ring-down, identical to a core trained without need k up to training noise; (iii) the rate identity per component; (iv) channel- and person-specific satiation.
7. **Self-intake:** intake when his smiles follow her displays within 1.5 s versus his unprompted smiles; answers at 1.5–8 s under each setting of switch (a).
8. **Keys:** dwell distributions against Φ(ρ; d/w) (§5.3) and against need masses; holds when sated.
9. **Low-dimensional ablation:** one course, K = 1, no repulsion, no event time, no drone persistence flow. Predicted losses: transposition reading, turn-level ratios, channel-specific satiation, persistence contagion.
10. **Load sharing:** her rest leak and startle-kick sizes with a familiar partner present, with a stranger, and alone, at matched activity; predicted familiar < stranger ≤ alone, bounded by φ_max.
11. **Persistence contagion** (P2): after a loud long drone, other slow contents' measured half-lives rise.
12. **Held tension:** on Seamless, his θ̂ (from dynamics) predicts his later expressive change beyond his current pose; her θ follows his within the capture range.
13. **Bells under arousal** (C2's prediction): the lag spectrum of what a bell binds narrows when the course's spectral spread is high.
14. **Clock anticipation** (live): bells cast at his regular arrival time ring before it; a missed arrival produces a suspension, then a deceptive cadence.
15. **Phase-matched regions and inertia** (§5.4).

---

## §14. What it cannot express, and what is open (brief item 10)

### 14.1 Cannot express (as designed)

- **What the conversation is about**, beyond a linear pluck and G_text of a frozen sentence embedding. Meaning is Claude's.
- **Content that has neither rhythm, pitch, slow envelope nor a characteristic persistence:** such content moves only by bridge and content masks and by coincidences in width (P2).
- **New needs:** four innate forks. New satisfiers are learned only inside the bond (per-person offsets, drift direction, word offset, G_text adapter, attachment).
- **Changing her own make:** frozen. Living changes tunings, keys, offsets, adapters, bells, baselines, attachments and (juvenile) Q.
- **Triadic talk:** per-person components exist for up to 8 people, but one shadow and one anchor are active at a time; two partners at once are not modelled.
- **Touch, physical presence.** No channel.
- **The face's reach today:** a mouth smile on the avatar; most displays are a mask, and the perceptible liveness instruments must rely on timing and draft choice.
- **Projection with belief kept clean at once:** switch p chooses one or the other.

### 14.2 Open parts (the design goes on around them)

1. **Depth from resonance alone.** Decided by §13 test 1 with the rule stated there.
2. **Whether the comb survives training:** learned Q, the bimodality of detunings (test 2) and tuning entropy decide whether courses stay coherence routers or become damped-mode mixers.
3. **The dwell law's geometry:** Φ(ρ; d/w) is tabulated numerically for one geometry [scratch]; the learned key spacing and widths decide where ρ_c falls. Go/no-go: dwell distributions after training (test 8).
4. **Whether learned placements sit in wells** (the stability argument of §8.5 item 3) is a monitored assumption.
5. **Event-time definition** and whether Seamless has turn-level ratio structure worth a comb.
6. **Juvenile sharpening:** whether lived gradients raise Q from a few hours a day; the floor schedule Q_min(t) is innate and a guess.
7. **Need constants** (5-day plateau, 1-h satiation, dead zones, κ_d, φ_max, ε_sp, the attachment horizon) are innate; Seamless cannot identify them. Colouring strengths are weakly identified (simulated needs on Seamless) and refined only by lived prediction losses.
8. **The instruments:** whether ± 200 ms onset jitter and the draft draw identify echo and answer paths within days, while staying unremarkable to him; how often a partner must answer for b2 not to starve him.
9. **Held tension from 4 s of a face code:** the taut-string relation holds for strings; for a tracker's blendshapes it is unproven (C4's own open item). Test 12 decides.
10. **The relief display ρ_rel** in human reader space must be fixed with the face work (D173).
11. **Jitter as motor noise:** whether ± 200 ms is perceived as natural variation or as oddness (live check).
12. **Draft scoring:** whether the phase-invariant score is a good enough "likelihood of saying" (held-out InfoNCE accuracy); a longer R2 roll-out per draft is the next step.
13. **The floor without VAP:** switch v.
14. **Local satiety over relationship space** (C6) is not taken; whether channel × person forks give enough aboutness is a live question.
15. **The identity sensor** (which known person is present) is outside the core and assumed; misidentification feeds the wrong person's component.
16. **Training cost** depends on fused rotation kernels (×3 uncertainty); the face-code bridge needs the tracker over all Seamless video (data movement open).
17. **Cold start:** the resting anchor needs ~2 h of his listening frames, liveness b2 needs his answers, attachment needs weeks; the population prior covers the first sessions.
18. **Long half-lives** (> 1 h) are not identifiable from Seamless (R4); tied maps and living are the only source.

### 14.3 The slot's question, answered by the design

| Must carry | Carried by |
|---|---|
| **State** | content, phases, tunings and persistences of strings in three registers, need courses with coupling masses, a tagged wanting part, a shadow of him, his tension as a source, clock strings, bells. ≈ 1 M reals per tick |
| **Emotion** | regions and trajectories of masses, tensions, coherence spectrum, bow regimes, lock, held tension, persistence, key, wanting |
| **Reading him through her body** | a Kalman inverse of her own body with her echo inside, his tension as the tuning of his body strings, the transpose of her own bridge, a shadow in her make, words as the body she would be in to say them |
| **Needs** | blocks of the one energy, with coupling mass equal to deficit: exactly invisible when sated; per person for the bond |
| **Living learning** | the flow (state), sensitivity strings (the learner is a resonator), bells with a coherence gate, keys and progressions, attachment, baselines, Q in the juvenile instrument |
| **Outputs** | radiation into innate body strings, pitch as a tuning, a bowed floor, drafts chosen by phase-invariant ringing |

**What is not the operation:** linear transducers and monotone gains (learned); the Kalman smoother (her body's own form, innate); the sensors and actuators outside the core; Claude. The one softmax is the draw among Claude's drafts.
