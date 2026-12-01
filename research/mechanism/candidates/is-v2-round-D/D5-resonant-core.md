# D5: the Resonant Core, deeper. One operation, Sympathetic Cadence, with routing and landscape the same matrix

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
| **Draft length by max_tokens** | C11 (CC2) | A state-set API parameter, not prompt text: the projected cadence point of her R2 phrase strings sets max_tokens | §9.4 |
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
