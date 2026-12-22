# EV2: the slow-manifold state run-ready (J-sm), with what it forgets proved, a hard-tanh arm, and J-sm·𝒮 on the body law of record

Designer EV2, round EV, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EV2 of op-round-EV/00-brief.md (deepens EU4, op-round-EU/EU4-slow-manifold-state.md; the body law and need port from EU2, op-round-EU/EU2-need-family-one-body-law.md, the module of record). Hosted as **[P-EV2]** on v10.7 (EV1, written in parallel; §12 says what this file needs from it). **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment.** This file has one operation in two settings and one reported arm:
  - **J-sm (main)**: (1) population, (2) slow state, (3) read. One state rule (z).
  - **Arm `sm.act = hardtanh`**: line (1) replaced by (1·h); (2) and (3) unchanged. One state rule.
  - **J-sm·𝒮 (the join with EU2's body)**: (1·𝒮) population and body (a tuple, R-S1 "independent components"), (2) slow state, (3·n) need-keyed read. Two state rules (z, b).
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column (R-R1, context); CCES1's R-S1 for the tuple. Tokens from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/CCEU1/ (the copy CCEU1 used), labels included; R on EU4's EQ6/ES3 footing (R sym. = displayed + 20 for x^r's (1s) definition; R wr. = R sym. + 83). CCEU1's `art.py` (the glue scan) finds no macro glued to a letter in any block of this file. A private count, not evidence.

| Setting | Lines (my run) | Weak / R sym. / R wr. | Against the EU parent (EU4, 209 / 229 / 312) | Other comparators, same footing | State rules |
|---|---|---|---|---|---|
| **J-sm (main)** | (1) 52, (2) 100, (3) 57 | **209 / 229 / 312** | **identical (0 tokens, 0 %)**: the bias renamed b → η (one token for one), and a_t's form changed from e^{−Δt^f/τ} to 1 − Δt^f/τ (three tokens for three) | J-vp (ET5 main) 372 / 392 / 475: −163 | 1 |
| arm `sm.act = hardtanh` (reported, never chosen by loss) | (1·h) 62, (2) 100, (3) 57 | 219 / 239 / 322 | **longer, +10 (+4.8 % / +4.4 % / +3.2 %)**: `clip(·, −1, 1)` for `tanh` (+8) and the label's "·h" (+2). CCEU1 estimated +7 | — | 1 |
| **J-sm·𝒮 (join)** | (1·𝒮) 272, (2) 100, (3·n) 137 | **482 / 529 / 612** | new join; **+273 / +300 / +300 against J-sm** (EU2's 𝒮 and ĝ strings byte-identical, the tuple, the need port, the twin key) | **EU2 B (J-vp-n) 619 / 666 / 749: shorter by 137 on each footing (−22.1 % / −20.6 % / −18.3 %)**; CCEU1's estimate for a body join (≈ 372 / 392 / 475) left out the need port and ĝ's definition | 2 |

**So this file is the same length as its parent in the main setting**, longer by 10 tokens in the arm, and its join is 137 tokens shorter than the record's other need-keyed join on the same footing. Weak footing for the join: ĝ's strong form (44 tokens) replaced by (m ⊙ f, m) (17), as EU2 and CCET1 did.

---

## The three equations

**J-sm, main setting** (EU4's lines; the bias renamed η so that b can name the body in the join; a_t is now the forward-Euler share, §4.1).

$$
\textbf{(1) population}\qquad p_t=\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) slow state}\qquad z_t=\bar z_0+e^{-r_{\min}\Delta t_t}\Big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1N\tilde V^{\top}p_t-\bar z_0\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_\tau)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Arm `sm.act = hardtanh`** (line (1) only; (2) and (3) as above):

$$
\textbf{(1·h) population}\qquad p_t=\operatorname{clip}\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta,\,-1,\,1\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

**J-sm·𝒮, the join with the body** (line (2) is J-sm's, unchanged; 𝒮, ĝ and d̂ are EU2's strings byte for byte):

$$
\textbf{(1·𝒮) population and body}\qquad \big(p_t,\ b_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) slow state}\qquad z_t=\bar z_0+e^{-r_{\min}\Delta t_t}\Big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1N\tilde V^{\top}p_t-\bar z_0\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_\tau)}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(z_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Under `strong` and `complete`** (unchanged from EQ6, ES3, ET5 and EU4): x^r_t = [R(y^r_t, m^r_t); m^r_t], with R written out on the R-wr. footing as ET5 prints it (+83).

### Where-list (EU4's holds item for item, except where marked ▲)

- **Seats and inputs.** r ∈ {∘ her, • him}; x^r_t the 49-d reading under `strong`/`complete` (65 cleaned features with validity under `weak`), after the one offline input stage (V1, V2.pk-d). E is EQ6's causal convolution over 8 frames (in → 128, GELU, 128 → 32 per seat; learned seat offset); ξ^r_t = 0 for an absent seat. ▲ E's 8-frame window is declared **`cleared_at_gap`** (CCEU1 EU1-m3): it is zeroed, never pushed, on the absence row.
- **(1).** N = 1,024 units; Ũ ∈ ℝ^{N×R} (right connectivity vectors), W ∈ ℝ^{N×64}, ▲ η ∈ ℝᴺ (the units' bias; EU4's b); R = 32. tanh is the primitive; under the arm, clip(·, −1, 1) (hard-tanh, a standard primitive).
- **(2).** Ṽ ∈ ℝ^{N×R}. The population's connectivity is ŨṼᵀ/N (rank R); z ∈ ℝᴿ is its position in Ũ's span.
  - **Normalisation (`sm.lip = one`, main):** Ũ = U·min(1, √N/σ_max(U)), Ṽ likewise. ▲ σ_max is computed as √λ_max of the R × R Gram matrix UᵀU (`num.sigma_exact`, CCEU2 EU4-T4: exact, deterministic, cheap), its gradient through the top eigenvector under stop-gradient; weight decay stays on U and V. Then T_ξ(z) = Ṽᵀ φ(Ũz + Wξ + η)/N is 1-Lipschitz in z for φ ∈ {tanh, clip} and every input. Arm `sm.lip = free` (factor ρ_L = 2) as EU4: reported only.
  - ▲ **a_t = 1 − Δt^f_t/τ_t** (the forward-Euler share of the step; §4.1 gives the reason). a_t ∈ [0.2, 1] always: on a real frame Δt^f = 0.1 s ≤ 0.8 τ_lo; on an absence substep Δt^f ≤ 0.8 τ_∅ by the schedule; on a pad Δt^f = 0 (a = 1).
  - ▲ **τ_t ∈ [τ_lo, τ_hi] = [0.125 s, 100 s]** (τ_lo was 0.1 s in EU4; raised so that every frame and substep has h = Δt^f/τ ≤ 0.8, one averaged-step bound everywhere; engineering, never by loss). τ reads the inputs only, never z. **τ_∅ = τ at ξ = 0 = τ_lo(τ_hi/τ_lo)^{σ(b_τ)}**, one scalar per model.
  - Δt_t, Δt^f_t: 0.1 s on a real frame; on substeps the clock's and the flow's shares (below); 0 on a pad (`iter.pad_identity`).
  - z₀ = z̃₀/max(1, ‖z̃₀‖); birth z ← z₀; full drain z ← z₀, whatever the pull. z̄₀ = z₀ at pull on, 0 at pull off (the operator's row). r_min the permanence-floor row (the operator's). At r_min = 0, z̄₀ cancels from (2) exactly.
- ▲ **The absence (the same line; `gap_form = substep` with the family's own line, A.11 N3's `own_line(n)`):** on the first real frame after a gap the harness's `W.own_time` gives three durations (CCEU2 O-1): Δ_raw (stamps), **D_clock = κ_u(Δ)** (every fade, the floor's included) and **D_flow = D_clock(1 − 𝟙^held_u)**. Lines (1)–(2) are applied n times at the absent input (ξ° = ξ• = 0), then once on the real frame. **n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap))**, with τ̂_∅ the value of τ_∅ read on the host once per optimiser step (detached; within a forward pass it equals τ_∅ exactly), so n is a schedule quantity (§4.2). Each substep has Δt^f = D_eff/n with **D_eff = min(D_flow, H)**, **H = 0.8·n_cap·τ_∅** (the absence horizon: flow time beyond H is not advanced; label), and Δt = D_clock/n (the floor's fade is exact at any length). **n_cap = 512 in training and in the main validation print; 4,096 live and in a validation print beside** (§4.3). Under "only fades" D_flow = 0 and one substep carries the floor alone. The real frame is never read with a gap flag; no parameter reads one.
- **(3).** D_θ, VIB, Π, κ_t, φ(τ) are the harness's; Π's input is R + 66 = 98 wide. ▲ Π's z-columns start at ×10 their default scale (engineering, by argument, never by loss: ‖z‖ ≈ 0.07 at birth, CCEU2 EU4-T5). VIB's noise is keyed by the real frame index (CCEU2 O-5); ticks never draw.
- **J-sm·𝒮 only.** b ∈ (0, 1)⁸ is her seat's body, stepped by **`body.BodyLaw` from EU2's module of record** (the one code object, `body.module_of_record`, CCEU1 EU1-S1), with EU2's constants, gap composition (absence at the absent frame with γ = 1 for D_flow, then the real frame at γ = 0), birth b ← b*(x_∅, 1), β_r = 10, T_a ≈ 10 s at birth, θ = 0.9σ(θ̃), ladder {×1, ×10} with base ×1. ĝ_t is EU2 B's body input (both seats through her body map). **The need port is `need.port` from the same module**: base = W_k[ξ°; ξ•] (W_k ∈ ℝ^{32×64}), W_d ∈ ℝ^{32×8} initialised 𝒩(0, 1/(8·32)), the port returning (q_t, q_t|_{d̂=0}) — the key and its twin, the twin being the key formed with d̂ = +0 — with W_d d̂ computed as its own product and added. Π_d ∈ ℝ^{256×32} (no bias, 𝒩(0, 1/32)), its product computed apart from Π's and added. **The body's rates read ĝ and γ only; z's line reads ξ only; nothing carried reads d̂, q or the read** (§6).

**Order at each frame:** 0. if a gap ends here, the absence substeps (z) and `BodyLaw.step`'s composed pair (b); 1. line (1) on the real frame; 2. line (2); 3. line (3) reads z_t (and, in the join, b_t's lack through the port).

### In words

- She carries 32 numbers: where a population of 1,024 units sits in a learned 32-dimensional space of slow patterns. Both people's faces and voices, read through her own body, push the population; its own recurrent connections decide which pushes last.
- Nothing writes a memory. What lasts is what the learned flow is slow to undo. **In the main setting the flow has exactly one resting point at any input, and this file proves how much of any difference between two pasts can survive a stretch of time: at most about √(8.4 τ/D) of the state's unit radius after D seconds of flow** (τ the time constant, at most 100 s). Persistence is therefore learned slowness with a proved ceiling, not a held line.
- **In the hard-tanh arm there is no such ceiling**: the flow can hold a direction for as long as the learned connectivity makes it slow, and at the boundary of its parameters it can hold a whole segment or flat of resting points exactly; over an absence it then keeps the projection of where it was onto that flat.
- An absence is the same line with an empty input, now run with steps that advance the learned flow by the clock's time to first order, on a schedule fixed before the chunk runs.
- In the join, her eight body numbers (EU2's one law) sit beside the slow state. Where a body number falls short of its learned level, the lack tilts which of the slow state's directions the read emphasises, and nothing else. When nothing is short, the join's read is the plain read bit for bit.

---

## 1. CCEU1's serious objection first: the main setting has one resting point; what each version forgets, proved

CCEU1 (EU4-S1) showed that under `sm.lip = one` with tanh, Fix(T_ξ) is a single point for every input, so EU4's P3 ("a segment, a flat or a point, of dimension at most R") was wrong as worded, and that near the marginal limit the decay is algebraic. This section keeps the main setting with that claim **relabelled and sharpened into a theorem of what it forgets**, adds the hard-tanh arm with the resting-set claim **made true where it can be true and its limits stated**, and tabulates what each version forgets over an absence at every `own.time` stance and floor.

Notation: T(z) = Ṽᵀφ(Ũz + c)/N with c = Wξ + η, ‖Ũ‖₂, ‖Ṽ‖₂ ≤ √N. One step of (2) with h = Δt^f/τ (so a = 1 − h) and floor factor c_f = e^{−r_min Δt}: z ↦ z̄₀ + c_f((1 − h)z + hT(z) − z̄₀). In flow units, Θ = Σ_k h_k (seconds of flow divided by τ). Private checks of every inequality below are in /tmp/claude-0/EV2/chk.py; none is evidence.

### 1.1 Main setting (tanh)

**Proposition R1 (one resting point at every input; CCEU1's proof, kept).** For every input, bias and rank, Fix(T) = {z*}. Existence by Brouwer (T maps the closed unit ball into itself, P1). Uniqueness: tanh is strictly 1-Lipschitz off a point, so for z ≠ z′ either Ũz ≠ Ũz′ and ‖Tz − Tz′‖ < ‖z − z′‖, or Ũz = Ũz′ and Tz = Tz′; either way two fixed points coincide. ∎ The averaged step S(z) = (1 − h)z + hT(z) is then a strict pairwise contraction on the compact ball, so by Edelstein's theorem (1962, from memory) every iteration of the absent step converges to z*_∅ from every start.

**Lemma R2 (a quantitative strict contraction).** For any two states z, z′ and any common input,

‖T(z) − T(z′)‖ ≤ 2 tanh(‖z − z′‖/2).

*Proof.* (i) For scalars, |tanh(x + d) − tanh x| ≤ 2 tanh(|d|/2): for fixed d > 0, f(x) = tanh(x + d) − tanh x has f′ = sech²(x + d) − sech²(x), zero only at x = −d/2, where f is largest; f(−d/2) = 2tanh(d/2). (ii) Let F(u) = 4tanh²(√u/2) on u ≥ 0; F is increasing and concave (checked on [0, 400] by second differences, private; analytically F′(u) = tanh(s)sech²(s)/s with s = √u/2, which decreases in s). With d = Ũ(z − z′), Σ_i d_i² ≤ N‖z − z′‖². Then ‖tanh(Ũz + c) − tanh(Ũz′ + c)‖² ≤ Σ_i F(d_i²) ≤ N·F(Σ_i d_i²/N) ≤ N·F(‖z − z′‖²) by (i), Jensen and monotonicity. With ‖Ṽ‖₂ ≤ √N, ‖Tz − Tz′‖ ≤ (1/√N)·√N·√F(‖z − z′‖²) = 2tanh(‖z − z′‖/2). ∎

Write ψ(u) = u − 2tanh(u/2) ≥ 0. On u ∈ (0, 2] (the diameter of the ball), ψ(u) ≥ c_ψ u³ with **c_ψ = ψ(2)/8 = 0.0596** (ψ(u)/u³ decreases from 1/12 at 0 to 0.0596 at 2; private check).

**Proposition F (fading with a ceiling: what any two pasts can keep apart).** Take two trajectories of (2) under the same inputs, the same rows and the same schedule (frames, substeps and pads alike), from z₀ and z₀′. After flow Θ (in units of τ),

‖z_Θ − z′_Θ‖ ≤ ( ‖z₀ − z₀′‖^{−2} + 2 c_ψ Θ )^{−1/2} ≤ (2 c_ψ Θ)^{−1/2}.

*Proof.* Let u_k = ‖z_k − z′_k‖. One step: u_{k+1} ≤ c_f((1 − h)u_k + h·2tanh(u_k/2)) ≤ u_k − hψ(u_k) ≤ u_k(1 − h c_ψ u_k²), with h c_ψ u_k² ≤ 0.8·0.0596·4 < 1. Then u_{k+1}^{−2} ≥ u_k^{−2}(1 − x)^{−2} ≥ u_k^{−2}(1 + 2x) = u_k^{−2} + 2c_ψ h, x = h c_ψ u_k². Summing gives the bound. ∎ Since τ ≤ τ_hi, **after D seconds of flow, ‖z − z′‖ ≤ √(τ_hi/(2c_ψ D)) = √(8.39·τ_hi/D)**, whatever the inputs. In session (τ_hi = 100 s): ≤ 0.48 after an hour, ≤ 0.099 after a day, ≤ 0.037 after a week, on a ball of radius 1.

**Corollary F1 (the absence under "moves", floor 0).** z*_∅ is fixed by the absent step, so with z′ ≡ z*_∅: after an absence of flow D_eff, ‖z − z*_∅‖ ≤ min(‖z_before − z*_∅‖, √(8.39·τ_∅/D_eff)). **Over an absence the main setting forgets everything but a remainder that falls at least as D^{−1/2}, the same from every start.** At the horizon (D_eff = H = 0.8·n_cap·τ_∅) the remainder is at most √(10.49/n_cap), independent of τ_∅: **0.143 at the training cap (512), 0.051 at the live cap (4,096).**

| τ_∅ | after 1 h of absence | after 1 day | after 1 week (live cap 4,096) |
|---|---|---|---|
| 3.2 s (EU4's birth value; 3.5 s here) | ≤ 0.086 (live) / 0.143 (train, truncated at 22 min) | ≤ 0.051 (horizon 2.9 h) | ≤ 0.051 |
| 30 s | ≤ 0.264 | ≤ 0.054 | ≤ 0.051 |
| 100 s (τ_hi) | ≤ 0.483 | ≤ 0.099 | ≤ 0.051 (horizon 3.8 days) |

**Corollary F2 (the marginal regime, leading order).** CCEU1's sm.py example (units at x* = 0, aligned norm-saturated loadings) is the slowest case: along a neutral direction u with w = Ũu/√N, the step's leading term is cubic, s ↦ s − hK s³ with K = (N/3)Σ_i w_i⁴ ≥ 1/3, so s(D)^{−2} = s₀^{−2} + 2K D/τ. The global bound above (c_ψ = 0.0596 ≤ K) is about four times looser than this example (private check: 0.0105 against the bound 0.041 after 5,000 τ), and the t^{−1/2} law CCEU1 found is exactly its shape.

**What R1 and F mean, as labels (0 tokens):**
- **The relabel (CCEU1's repair (a)), beside P3 and in §5's table:** "a unique learned resting point at every input; persistence is learned slowness toward it (exponential with τ_n ≈ τ/(1 − λ) where λ < 1); and a proved ceiling: no two pasts stay more than √(8.39 τ_hi/D) apart after D seconds of flow".
- **A ceiling on distance, not on information:** the state is deterministic and the step strictly non-expansive, so two different pasts never coincide exactly; what the read can still tell apart depends on its gain and on the input's noise. The ceiling bounds the state's amplitude, not its information.
- **A4 restated:** R = 1 can carry at most one slowly fading number across an absence, falling at least as D^{−1/2}.

### 1.2 Arm `sm.act = hardtanh`: the resting-set claim made true where it can be

Hard-tanh is 1-Lipschitz but not strictly, and bounded by 1, so **P1 and P2 hold unchanged** (|clip| ≤ 1 gives ‖T‖ ≤ 1; ‖clip x − clip y‖ ≤ ‖x − y‖ gives Lip(T) ≤ 1). Lemma R2 fails (on the linear band clip is the identity), so there is no ceiling.

**Proposition H1 (a convex resting set, and what the absence keeps globally).** Fix(T_∅) is non-empty, closed and convex (Brouwer; the fixed set of a nonexpansive map on a closed convex set in Euclidean space is closed and convex). For every y ∈ Fix(T_∅), each absent substep at floor 0 satisfies ‖z_{k+1} − y‖ ≤ ‖z_k − y‖ (Fejér monotone), and with h ∈ [0.4, 0.8] (every absence with n ≥ 2) the Krasnosel'skii–Mann iterates converge to a point of Fix(T_∅) (Reich 1979, finite dimension). **So the limit is never farther from any resting point than the start was.** ∎

**Proposition H2 (what the absence keeps exactly: the projection).** Suppose the absent flow's fixed set meets an activation region (a set of z where each unit is either strictly inside (−1, 1) or saturated, with a constant pattern) in an affine flat F, and the ball around P_F z₀ of radius dist(z₀, F), within P_F z₀ + F^⊥, lies in that region. Then **z_k → P_F z₀, the orthogonal projection of the start onto F: the absence keeps exactly the component along the resting flat and forgets the orthogonal part**, at the rates of the remaining spectrum. *Proof.* On the region T(z) = Mz + d with M = ṼᵀDŨ/N, ‖M‖ ≤ 1, D the diagonal of linear units. For ‖M‖ ≤ 1, Mv = v implies Mᵀv = v (‖Mᵀv − v‖² = ‖Mᵀv‖² − ‖v‖² ≤ 0), so ker(I − M) ⟂ range(I − M) and ℝᴿ splits orthogonally. The averaged step (1 − h)I + hM is the identity on ker(I − M) and has spectral radius < 1 on range(I − M) (its eigenvalues there are 1 − h + hμ with |μ| ≤ 1, μ ≠ 1). The iterates stay in the stated ball (their F^⊥ part shrinks in norm), so the region's affine form holds throughout. ∎ (von Neumann's mean ergodic theorem in finite dimension; private check: the limit equals the projection to 10⁻⁶.)

**Proposition H3 (exact continua are representable and non-generic).** dim Fix(T_∅) ≥ 1 requires a pattern D and a unit v with ṼᵀDŨv/N = v, which by the chain of norm equalities means: ‖Ũv‖ = √N (v a top right singular vector of Ũ at the saturated norm), DŨv = Ũv (its units all in the linear band), and w = Ũv/√N a top left singular vector of Ṽ at the saturated norm with Ṽᵀw = √N v. **Ũ and Ṽ must share a top singular pair at the bound.** The normalisation makes σ_max = √N hold on an open set of U (σ_max(U) > √N), but the shared pair is an equality: a closed set of measure zero in (U, V). It is attained in the closure toward which training that rewards persistence moves (λ → 1), so a trained arm may approach it; generically the arm too has one resting point. ∎
- **What separates the arm from main is not the generic resting set but the ceiling:** under the arm, a direction with λ near 1 in the linear band holds any amplitude up to the band's edge for τ_∅/(1 − λ), with no D^{−1/2} law; under main, Proposition F caps every amplitude.
- **`sm.fix_dim`** (validation only, read by nothing): from two starting states per gap, the absent iteration's two limits and their distance. Distinct limits are a direct reading of a learned continuum: impossible under main (R1), possible under the arm (H1–H3).

### 1.3 What each version forgets over an absence, at every stance and floor (the absence row; ξ = 0)

| `own.time` stance, floor | **Main (tanh)** | **Arm (hard-tanh)** |
|---|---|---|
| "moves", r_min = 0 | Converges to the one resting point z*_∅ from every start (R1, Edelstein). **Remainder ≤ min(d₀, √(8.39 τ_∅/D_eff))** (F1): forgets all but ≤ 0.143 (training horizon) / 0.051 (live horizon) of the radius | Fejér toward Fix(T_∅), converges to a point of it (H1). If Fix is a flat and H2's region holds: **keeps P_F z₀ exactly, forgets the orthogonal part**. Generically Fix is a point (H3): forgets all, exponentially, with no ceiling on how long a near-neutral direction lasts |
| "moves", r_min > 0 | the floored step is a c_f-contraction (Banach): ≤ e^{−r_min D_clock} of the distance to the floored map's fixed point remains, on top of F's remainder | the same contraction; the resting set collapses to one point (EU4's P3b) |
| "only fades", r_min = 0 | **nothing: the identity** | nothing: the identity |
| "only fades", r_min > 0 | toward z̄₀: exactly the share 1 − e^{−r_min D_clock} | the same |
| stopped clock | nothing (both durations 0) | nothing |
| absence longer than H | flow beyond H not advanced; F1 reads D_eff = H | flow beyond H not advanced; `sm.trunc_move` printed (§4.3) |

---

## 2. Every objection from the EU critics against EU4, with its repair and where it sits

| # | Objection (critic) | Repair | Where |
|---|---|---|---|
| 1 | **EU4-S1 (CCEU1, serious): under `one` the resting set is one point; no line attractor; a long absence forgets everything, algebraically** | **Both repairs:** (a) main relabelled, with R1 kept and two new results: Lemma R2 and Proposition F (a global ceiling √(8.39 τ/D) on what any two pasts keep apart), Corollaries F1–F2; (b) the hard-tanh arm written as a full setting (+10 tokens), with H1 (convex set, Fejér), H2 (exact projection), H3 (continua representable, non-generic); `sm.fix_dim` from two starts; A4 restated | §1; displays; §8 (A4, A6) |
| 2 | **EU4-m1 (CCEU1): absence substeps advance 63–79 % of the flow time; τ_n biased by h/(1 − e^{−h})** | **a_t = 1 − Δt^f/τ (forward Euler), 0 tokens.** Along a direction with linearised eigenvalue λ the advanced flow per step is −ln(1 − h(1 − λ))/(h(1 − λ)) of the clock: **exactly 1 as λ → 1 at any h**, ≤ 1.042 for τ_n ≥ 10τ at h = 0.8 (exponential Euler: 0.69 there). Slow directions, where persistence lives, now advance the clock's time; fast ones decay slightly faster, and they are gone within a few τ either way. h ≤ 0.8 everywhere (τ_lo = 0.125 s; schedule). τ_n = −hτ/ln(1 − h(1 − λ)) → τ/(1 − λ). `sm.flow_ratio` printed per eigen-direction. This replaces CCEU1's suggested h ≤ 0.1 with n_max = 2,560, which needs about 8× more substeps for the same slow-direction accuracy | where-list; §4.1; §3 P4 |
| 3 | EU4-m2 (CCEU1): J-sm is an R-dimensional leaky RNN with a spectrally normalised one-hidden-layer MLP transition | said so; the comparison credits what is specific (the Lipschitz bound, exact boundedness, absence as the same flow, Proposition F's ceiling and the arm's projection), not low rank as such | §10 |
| 4 | EU4-m3 (CCEU1): closest literature not named | Lipschitz RNNs, AntisymmetricRNN, coRNN, Miller and Hardt's stable recurrent models, and the contraction line, each placed; the uniform-contraction distinction stated, and Proposition F placed between uniform contraction and none | §10 |
| 5 | EU1-m3 (CCEU1): the absence-freeze clause raises on E's window | E's window declared `cleared_at_gap` (zeroed, never pushed) | where-list; §12 V-6 |
| 6 | **EU4-T1 (CCEU2, serious for price): substeps batch-serial; n reads a parameter; host syncs; masked rows' saved activations** | **per-stream tick plan**: each stream's chunk is expanded on the host into its own sequence of frame ticks and substep ticks, padded with identity ticks; all streams advance in lockstep, so the sequential length is the longest stream's, not the sum over gap frames. **n from the schedule** (D from the iterator, τ̂_∅ read once per optimiser step, detached). No masked rows, no per-gap host sync. Planning arithmetic (private ticks.py, gap law as CCEU2 states it, τ_∅ = 3.2 s): **mean 1,246 ticks per 600-frame chunk (95th percentile 1,624), against ≈ 2,409 for EU4 as coded**, while advancing up to 410 τ_∅ of exact flow per gap against EU4's ≤ 230 τ_∅ of under-advanced flow. Backward recomputes p from saved z | §4.2; §8 code; §9 |
| 7 | EU4-T2 (CCEU2): the horizon binds often at birth | training cap 512 and live cap 4,096, H = 0.8·n_cap·τ_∅; a measured rule: **`sm.trunc_move`**, the 95th percentile over validation gaps of ‖z(4,096) − z(512)‖; if above 0.05 the n_cap = 2,048 cell runs beside main as a gate cell (pre-registered; by a measured quantity, never by loss). Under main, F1 bounds the truncated remainder by 0.143 / 0.051 whatever τ_∅. `sm.horizon_hit` kept | §4.3 |
| 8 | **EU4-T3 (CCEU2): the fused kernel's 256 KB does not fit shared memory** | **one thread block per stream; Ũ, Ṽ (fp32, 256 KB) read-only through L2**, which holds them on all three cards; p, z and a fixed-order reduction scratch in shared memory, ≤ 16 KB per block; the reduction of Ṽᵀp in a fixed tree order (deterministic, no atomics). A 4-block cooperative split with 64 KB per block is the fallback | §5 |
| 9 | EU4-T4 (CCEU2): σ_max by SVD; degenerate gradient; raw-norm drift | Gram-matrix σ_max with stop-gradient eigenvector; `sm.sigma_gap`; weight decay on U, V; `sm.raw_norm` | where-list; §8 |
| 10 | EU4-T5 (CCEU2): the alive bar reads scale | bar (i) = share of Π's pre-activation variance from z's columns > 5 % (scale-free); Π's z-columns start at ×10 (by argument) | where-list; §8 |
| 11 | CCEU2 price: κ̂ borrowed ET3's shares | own composition (L .5, T .25, D .25): κ̂ 1.05 / 1.45 on a 4090 / 3090; the filed 13.5 per main run stays booked as conservative until `perf.block_profile` | §9 |
| 12 | CCEU2: chunks detach the state; no gradient credits a direction past a chunk | label beside the line-attractor score and `sm.fix_dim`: "a slow direction is rewarded only by within-chunk and cross-gap losses (60-s chunks, state detached between them)" | §7 |
| 13 | CCEU2 §1.2 items for v10.7 (three durations; acts-refused lattice; prefixes; `num.hard` param tag; `scan_kind`; `sigma_exact`; one equal-state definition) | each listed as an interface item | §12 |
| 14 | **CCEU3 obj. 1: the absent flow is inherited from other people's recordings at every pull cell** | the inherited-flow label (§3.2) beside the joint row and the `own.time` row, worded for main and arm | §3.2; §13 |
| 15 | **CCEU3 obj. 2: the single-moment (G5) line has no number** | **one frame moves z by at most 2Δt/τ_t ≤ 1.6 (at τ_lo = 0.125 s) on the unit ball;** how long that lasts is the learned flow's, the same for every moment, and under main capped by Proposition F | §13 |
| 16 | CCEU3 obj. 3: `sm.lip` on the never-list | `sm.lip` **and `sm.act`** never in Rule A, never by any loss, with the reason: either would choose, by loss, what "moves" does across an absence (one point with a ceiling, or a possible flat and no ceiling) | §12 V-11 |
| 17 | CCEU3 / CCEU2: route prefixes collide | EU4's S-1…S-3 become **O12-1…O12-3**; the join adds O12-4 | §13 |
| 18 | CCEU3: the floor label and B.5's stance label | both printed, worded with §1.3's facts | §13 |
| 19 | CCEU3: A.11 N3 names `substep` and `native` | `gap_form = substep` with the family's own line (`own_line(n)`); `sm.gap_is_line` | where-list; §12 |
| 20 | CCEU2 / CCEU3: three definitions of equal state | one: numel carried across a gap (J-sm 32; J-sm·𝒮 40), numel carried across a chunk beside (+784, E's window) | §9; §12 V-9 |

---

## 3. The other propositions, restated where the step changed

**P1 (bounded, no ceiling parameter).** ‖T‖ ≤ 1 under both activations; each step is a convex combination of z̄₀, z_{t−1}, T(z_{t−1}) (a_t ∈ [0.2, 1], c_f ∈ (0, 1]); so ‖z_t‖ ≤ 1 for every input, step and row. ∎

**P2 (non-expansive at every step).** Lip ≤ c_f(a + (1 − a)) ≤ 1; τ reads inputs only, so ‖∂z_t/∂z_{t−1}‖₂ ≤ 1 on every frame, substep and pad: gradients cannot explode through z. ∎ Under main, Proposition F also bounds how fast two states can stay apart, so long-range gradients decay at least algebraically.

**P4 (time constants, with the forward-Euler share).** Linearising at a resting point, the per-step factor along an eigenvalue λ of J = ṼᵀD′Ũ/N (D′ the units' slopes) is 1 − h(1 − λ), so **τ_n = −hτ/ln(1 − h(1 − λ)) → τ/(1 − λ)** (Vinograd et al.'s τ_s/(1 − λ_max)) with no h/(1 − e^{−h}) bias at λ → 1. In session h = 0.1/τ_t. Under main, |λ| ≤ max tanh′ ≤ 1 and λ → 1 only where units sit at zero pre-activation, where the cubic term takes over (F2).

**P5 (inputs reorient slow directions; CCEU1's precision kept).** J depends on the input and on z through the units' slopes; τ is a scalar, so it changes speed, not direction. Under main an input can make a direction slower only by moving its units toward zero pre-activation; under the arm, by moving them into the linear band (slope exactly 1) or out of it (slope 0).

**P6 (the population reduction).** Unchanged: storing z is exact for the population's state, which stays in span[Ũ, W] ⊕ η.

### 3.1 What it learns across real and synthetic gaps
- In session: Ũ, Ṽ, W, η, τ's gate and the read are fitted to forecasting both people at 2–30 s. A direction becomes slow only if holding it lowers that loss across chunk boundaries within a life, across chained interactions, and across synthetic gaps.
- Synthetic gaps (the harness's gap law, labelled, one gap-blind definition): T_∅ is the same network at ξ = 0, so gaps teach only the operating point at ξ = 0 (through η) and τ_∅. The first post-gap forecasts read z after the substeps, so the loss asks which part of what was held still predicts both people afterwards. Under main the answer is bounded by F1; under the arm it is learned as Fix(T_∅) and its basin.
- Real gaps (invalid stretches; live, between sessions): the same line.

### 3.2 Labels (0 tokens), beside every gap result and the rows they name
- **Inherited flow (CCEU3 obj. 1), beside the joint (pull, floor) row and the `own.time` row:** "under 'moves' the absent flow is the network trained on recordings of other people; at every pull cell it carries her state toward that network's resting point (main) or resting set (arm); the pull reaches this slot only through the floor. Under main, where the absence found her changes only how far from that point she still is (at most √(8.39 τ_∅/D) of the radius after D seconds of flow); under the arm, which point of the resting set she reaches depends on where the absence found her (its projection, H2, where the region condition holds)."
- **The absent flow's schedule:** "the absent flow is learned on synthetic gaps only; beyond the gap law's support it follows the same flow; flow beyond H = 0.8·n_cap·τ_∅ is not advanced (n_cap 512 in training, 4,096 live); `sm.trunc_move` and `sm.horizon_hit` printed."
- **Chunk detachment (CCEU2):** "a slow direction is rewarded only by within-chunk and cross-gap losses."

---

## 4. The absence, run-ready

### 4.1 The integrator: why the forward-Euler share
Line (2) with T held fixed over a step is an averaged (Krasnosel'skii–Mann) step z ↦ (1 − α)z + αT(z). EU4 used α = 1 − e^{−h}; CCEU1 showed that along a slow direction this advances (1 − e^{−h})/h of the clock. With **α = h** (a_t = 1 − h) the step's displacement is h(T(z) − z) = Δt^f·ż exactly, the continuous flow's derivative times the time step, so slow directions advance the clock's flow time to first order at any h ≤ 0.8. Fast directions are over-damped (factor 1 − h(1 − λ) against e^{−h(1−λ)}); they vanish within a few τ in either form. The floor's fade e^{−r_min Δt} stays exact. Private table (chk.py): at h = 0.8, advanced flow per step is 1.000 / 1.042 / 1.277 / 2.012 of the clock for λ = 0.999 / 0.9 / 0.5 / 0 (exponential Euler: 0.689 / 0.708 / 0.805 / 1.000). Display cost: 0 tokens.

### 4.2 The schedule: n from the schedule, a tick plan, no batch-serial loop
- **n per gap** = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap)); D_eff = min(D_flow, 0.8·n_cap·τ̂_∅); Δt^f = D_eff/n; Δt = D_clock/n. τ̂_∅ is the value of τ_∅ = τ_lo(τ_hi/τ_lo)^{σ(b_τ)} read once per optimiser step (one device-to-host read per step, not per gap) and passed as a host float. Parameters do not change within a forward pass, so **h = Δt^f/τ_∅ ≤ 0.8 holds exactly in value**, while a = 1 − Δt^f/τ_∅ stays differentiable in b_τ. The ceil and min act on host floats only (registered as `num.hard` kind `sched`, with the snapshot declared; §12 V-4).
- **Tick plan:** the host expands each stream's chunk into ticks (substeps at the absent input, then the real frame), pads every stream to the batch's longest with identity ticks (Δt = Δt^f = 0), and records each real frame's tick. The scan runs all streams in lockstep over K ticks; z at real frames is gathered for the read. Every tick is a real step of its own stream or an exact identity, so there are no masked rows; the sequential length is max over streams of (600 + its substeps).
- **Planning arithmetic** (private ticks.py: B = 64, 600 frames, one gap per ≈ 3,000 frames per stream, gap law 0 with p = 0.1 else log-uniform 10 s – 1 day; not evidence): mean ticks per chunk 1,246 (p95 1,624) at τ_∅ = 3.2 s (about birth's value), 1,154 (1,624) at 30 s; EU4 as coded ≈ 2,409 and 1,710. The same plan at n_cap = 2,048: 2,986 / 2,259.
- **Draws:** none of the family's own; VIB's are keyed by real frame, so ticks and pads change no draw.

### 4.3 The horizon and its rule
- H = 0.8·n_cap·τ_∅: in training 410 τ_∅ (22 min at 3.2 s, about birth's 3.5 s; 3.4 h at 30 s), live 3,277 τ_∅ (2.9 h at 3.2 s; 27 h at 30 s; 3.8 days at 100 s).
- **`sm.trunc_move`** (validation): for every validation gap, z after the absence at n_cap = 512 and at 4,096 on the same weights; its 95th percentile. **Rule (pre-registered; a measured quantity; never by loss): above 0.05, the n_cap = 2,048 cell runs beside main as a gate cell** (≈ +1.5 data-centre GPU-h, beside). Under main F1 bounds the quantity by 0.143 + 0.051.
- **`sm.horizon_hit`** (share of gaps with D_flow > H) printed beside; at birth ≈ 0.41 at the training cap (ticks.py), which says how often truncation happens, not how much it changes.

---

## 5. The kernel, and that it fits the cards

- **Per-stream fused scan** (only after `perf.block_profile` times it; the unfused loop is the booked footing). One thread block per stream loops over its own ticks. Ũ and Ṽ (2 × 1,024 × 32 fp32 = 256 KB) are read-only and read through L2 each tick; every block reads the same 256 KB, which stays resident in L2 on all three cards (4090 72 MB, 3090 6 MB, A100 40 MB; vendor figures from memory). Per block in shared memory: p (1,024 fp32, 4 KB), z (128 B) and a reduction scratch for Ṽᵀp (≤ 8 KB): **≤ 16 KB, under the ≈ 99 KB per-block limit on a 4090 or 3090 and ≈ 163 KB on an A100** (CCEU2's figures). The input drive C = Wξ + η and τ for all frames are one batched GEMM before the scan ([64, 601, 1,024] fp32 ≈ 158 MB).
- **Determinism:** the reduction of Ṽᵀp runs in a fixed tree order; no atomics; bit-equality is claimed only between two runs of the kernel (`det.control_equal`); the kernel against the PyTorch reference loop is held to the v10.6 tolerance form, |Δz| ≤ 10⁻⁶ + 10⁻⁶|z| over a chunk with ≥ 2 gaps (`sm.kernel_vs_loop`).
- **Backward:** z per tick is saved ([64, K, 32] fp32 ≈ 13 MB at K = 1,624) and p recomputed; a reverse kernel with the same layout.
- **Fallback:** a 4-block cooperative split per stream (each block holds 256 units' rows of Ũ, Ṽ: 64 KB, fits) with a fixed-order cross-block reduction.
- **V-SM-j** (N = 4,096, R = 1,728; Ũ, Ṽ 56 MB) runs unfused (batched GEMM per tick), z saved and p recomputed.

---

## 6. J-sm·𝒮: the slow manifold with the body (written and counted)

**What it is.** J-sm with EU2's one body law beside it, and EU2's need port on the read. The body is her seat's eight bounded variables with learned satisfiers and levels (Principle 6's form, EU2's); its lack d̂ tilts a key q; the read adds Π_d applied to z ⊙ (q − q|_{d̂=0}), a gain over the slow state's coordinates that changes only by the need, computed as its own product and added. Nothing the join carries reads the need.

**Why this form and not the two others proposed.**
- CCEU2's "need port on Π's pre-activation" read literally (Π[...] + W_d d̂) would let the lack shift the forecast whatever is held: the need would invent, not select (EU2's U4). Here the need's term is z ⊙ (q − q⁰): with nothing held, the need has no effect.
- CCEU1's J-sm-b puts the body's level b_{t−1} into line (1) (≈ +5 tokens over this join). That gives the level a write path into z: a long stretch at one level moves the slow state, so `ache.ages` would get a placement there (as in replay's need join and J-cat-b), with L-b to book. It is recorded as a counted alternative, **not written as a setting and not booked**; this join keeps every write need-blind and level-blind.

**Statements (EU2's U1–U4, for this join; fixed other parameters; no acts).**
- **U1, the body in the box:** EU2's (b ∈ (0, 1)⁸; 𝒮 composes; one frame moves a variable by at most 18.1 % of its distance to balance).
- **U2, satiation exact, with history:** at any frame where d̂ = +0 on every variable, the port's key equals its twin bit for bit (W_d·(+0) gives ±0, added to a finite base), so q − q|_{d̂=0} = +0, z ⊙ (+0) = ±0, Π_d(±0) = ±0, and the read is J-sm's read bit for bit, whatever came before. **At W_d ≡ 0 the join is J-sm bit for bit at equal parameters on every frame** (z and b are need-blind, so z's trajectory is J-sm's): `nest.jsm_s_jsm`.
- **U3, writes are need-blind:** z's line reads ξ and z; b's line reads ĝ and γ; nothing carried reads d̂, q, the twin or the read. No act path exists, so U3 has no input-stream clause here.
- **U4, the need selects, it does not invent:** ‖Π_d(z ⊙ (q − q⁰))‖ ≤ ‖Π_d‖₂·‖z‖·min(2, 2‖W_d d̂‖/‖W_k[ξ°; ξ•]‖), and the term is zero when z = 0. (‖nrm(a + δ) − nrm(a)‖ ≤ 2‖δ‖/‖a‖.)
- **J-sm's P1–P5, R1, F and the arm's H1–H3 are untouched:** the body does not enter z.
- **A label (0 tokens):** "the need's read is gated by the held state: with nothing held the need changes nothing; at birth (‖z‖ ≈ 0.07) the body learns slowly through it, and EU2's ladder rule (×10 if the body group's median update ratio is below 0.1 of the read's) applies; `port.body_grad_share` and `port.need_active_share` logged from step 0."

**Equal-state cells (carried across a gap: 40 numbers, z 32 + b 8).**

| Cell | What it isolates | Status |
|---|---|---|
| **V-N-sm: sham need** | d̂ taken from another stream by the port's fixed derangement of rows per chunk (`perm`); body, port and training unchanged | required gate cell |
| **J-sm at R = 40** | whether the body's eight numbers, spent on the slow state, do as well | gate cell |
| J-sm (W_d ≡ 0) | the need-free twin: bit-exact nesting, so it is J-sm main itself | shared with the J-sm block |

**Admission (pre-registered; evaluation only; no operator row is chosen by it; never Rule A):** (a) the join's held-out L_pred (2–30 s, both people) beats V-N-sm by more than the seed spread on lives of at least 4 interactions; (b) it is within one seed SD of, or better than, J-sm at R = 40; (c) EU2's per-variable alive conditions hold. If (a) fails, "no need-keyed gain at equal state on the slow manifold" is printed.

**Hosting:** `body.module_of_record` (identity of the class object with EU2's, CCEU1 EU1-S1); `body.law_shared` across every family holding a body in the set; `need.port_*`; `vpn`-style certificate `sm.ctx_read_free` (no carried state reads the port's output; value test).

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py; shapes as the parents took them; no data opened), after the one offline input stage (V1, V2.pk-d), read through her body map under `strong`; lives chained by the iterator; gaps by the synthetic gap law (labelled), run by the family's own lines at ξ = 0. Similar real interaction data may be added on the same features.
- **Objective (all three settings):** L = L_pred (the harness's masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term. **No other term:** no slowness prior, no line-attractor regulariser, no penalty on z, no loss on the body, the lack or the port. Persistence and the body's satiers are whatever forecasting both people asks for.
- **No term rewards, scores or selects his expressions.**
- **Why this gives her state what the Principles ask:** forecasting both people from a state carried across absences makes z hold only what of the lived past predicts each person's next half-minute (Principle 2: structure learned, no emotion variable; valence or arousal only read out later); both people through her own body map (Principle 3); no label (Principle 1); one operation, one objective (Principle 10). **In the join**, the body is innate in form (bounded, satiable variables with learned satisfiers and levels) and its lack only selects how the held state is read, so once nothing is short the read is the plain read (Principle 6). **What it does not give:** acts (none here) and, under main, persistence of large differences beyond Proposition F's ceiling (the arm is the booked test of whether that ceiling costs anything on Seamless).

---

## 8. Forward pass, training, baselines, ablations

```python
def plan(gaps, L, tau0_hat, n_cap, hs=0.8):            # host, per batch; schedule only (tau0_hat: one read per optimiser step)
    ticks = [[] for _ in gaps]                          # per stream: (source index, flow dt, clock dt); index L = absent input
    for s, g in enumerate(gaps):                        # g: {frame t: (D_clock, D_flow)} from W.own_time
        for t in range(L):
            if t in g:                                  # the absence: the same line, absent input, n substeps
                Dc, Df = g[t]; n = max(1, min(ceil(Df / (hs * tau0_hat)), n_cap)); De = min(Df, n_cap * hs * tau0_hat)
                ticks[s] += [(L, De / n, Dc / n)] * n   # h = De/(n tau0) <= 0.8 exactly; flow beyond H not advanced
            ticks[s].append((t, 0.1, 0.1))              # the real frame
    return pad_identity(ticks)                          # src, df, dr [B,K]; frame_tick [B,L]; pads (L, 0, 0) = identity

def sm_chunk(P, xo, xb, pl, z, win, u):                 # xo, xb [B,L,49]; z [B,R]; u: operator rows
    Ut, Vt = sig_norm(P.U), sig_norm(P.V)               # [N,R]; U*min(1, sqrt(N)/sigma_max), sigma_max by the RxR Gram
    zb = P.z0 if u.pull_on else 0 * P.z0                # [R] the floor's destination
    xi = E(win, xo, xb)                                 # [B,L,64]; E's window cleared_at_gap
    C = cat([xi @ P.W.T + P.eta, P.eta.expand(B,1,N)], 1)            # [B,L+1,N]; index L = the absent drive (xi = 0)
    tau = cat([taus(P, xi), taus(P, 0 * xi[:, :1])], 1)               # [B,L+1]; tau at the absent input last
    Z = scan(Ut, Vt, zb, u.floor_rate, z, gather(C, pl.src), gather(tau, pl.src), pl.df, pl.dr)   # [B,K,R]
    Zf = gather(Z, pl.frame_tick)                       # [B,L,R]: z at each real frame
    h = Pi(cat([Zf, xi, seat], -1))                     # [B,L,2,256]   (J-sm.S: + Pi_d(Zf * (q - q0)), below)
    return D_theta(VIB(h, key=frame_index), kappa, phi), Z[:, -1]

def scan(Ut, Vt, zb, rm, z, C, T, df, dr, act=tanh):   # reference loop; the kernel runs the same ops per stream
    out = []
    for k in range(C.shape[1]):
        p = act(z @ Ut.T + C[:, k])                     # [B,N]  line (1)  (arm: act = clamp(., -1, 1))
        a, c = 1 - df[:, k] / T[:, k], exp(-rm * dr[:, k])               # [B]  forward-Euler share; exact floor
        z = zb + c[:, None] * (a[:, None] * z + (1 - a)[:, None] * (p @ Vt) / N - zb)   # [B,R]  line (2)
        out.append(z)
    return stack(out, 1)
# J-sm.S, added to sm_chunk (EU2's module of record):
#   A, Bc, l = body.step(gh, gap, D_clock, D_flow); b = body.run(b0, A, Bc)   # [B,L,8]  (1.S) second component
#   q, q0 = port.key(base=xi_cat @ P.Wk.T, dn=body.lack(b, l))                # [B,L,32] key and its twin (d = +0)
#   h = Pi(cat([Zf, xi, seat], -1)) + Pi_d(Zf * (q - q0))[:, :, None]         # own product, then added (3.n)
```

(27 code lines for J-sm with the host plan; 30 with the join's three.) `body.step` takes D_flow from the host's `own.time` hook (EU1-S1's amended signature); `port.key` returns (key, twin) and takes `perm` for the sham cell.

- **Training:** AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, gradient clip 1.0; B = 64, L = 600; z (and b) carried and detached between chunks; reset only at a life's birth; one epoch; E in bf16, the scan, the body and the read in fp32, TF32 off for the scan and the body; single-interaction curriculum for the first 15 %; operator rows drawn as the harness draws them (the n.s. pull cell at floor 0 drawn once). The body group is EU2's `GroupSpec` (ε = 10⁻¹², wd 0 on θ̃, T̃_a; ladder base ×1). **Init:** U, V i.i.d. 𝒩(0, 1) (overlaps near 0: no slow direction at birth; persistence must be learned), W 𝒩(0, 1/64), η = 0, b_τ = 0 (τ_∅ = √(0.125·100) ≈ 3.5 s), z̃₀ = 0, Π's z-columns ×10.
- **Gate (20 % of a run), alive bars pre-registered:** (i) the share of Π's pre-activation variance from z's columns > 5 %; (ii) held-out post-gap L_pred below the rank-0 corner's; the join adds EU2's per-variable body conditions and its admission rule (§6). Else "not alive" and the corner is reported. No bar chooses a level of any row.
- **Baselines (each beaten or priced):** the rank-0 corner; the linear corner (φ → identity: a rank-R linear SSM with the same step); a GRU and an LSTM of equal carried state (32; 40 for the join) with `gap_carry = blind`; J-vp, EQ6 and EU2 A's body at the V-SM cells; for the join, EU2 B (J-vp-n) on the same footing and the cells of §6.
- **Ablation predictions (Principle 5; written before anything is built):**
  - A1 rank 0: post-gap forecasts lose every gain over the input-only read; in-session forecasts beyond a few τ lose it too.
  - A2 `sm.lip = free`: in-session L_pred may improve (multistability); post-gap L_pred after long gaps worsens or becomes seed-dependent (R1, F and H1 no longer hold).
  - A3 direction shuffle (permute z's coordinates across streams, keep ‖z‖): if z carries which past it holds, post-gap L_pred worsens.
  - **A4 (restated) R ∈ {1, 2}:** under main R = 1 carries at most one slowly fading number (F1's bound); under the arm at most a one-dimensional resting segment. Prediction: the post-gap gap between R = 1 and R = 32 grows with the effective dimension of z over a life (participation ratio, logged).
  - A5 τ fixed (w_τ = 0): loses post-gap forecasts where pre-gap content changed abruptly.
  - **A6 the arm against main (gate cell):** if some statistic of a life should be held at an amplitude above Proposition F's ceiling over the gaps the data has, the arm wins on post-gap frames after long gaps and shows near-neutral τ_n or `sm.fix_dim` > 0; if not, they tie, and main's gradient at saturated units is the reason to keep it.
  - **A7 (join) sham need V-N-sm:** if her own need's pairing with her own stream carries forecast information, the join beats the sham at equal state.
  - **A8 (join) W_d ≡ 0:** reproduces J-sm's loss exactly (the nesting), so any gain of the join is the need's.
- **Diagnostics (validation only; read by nothing; logged):** the absent iteration's limit(s) from two starts (`sm.fix_dim`), the eigenvalues of J there and τ_n per direction by P4's formula, the line-attractor score log₂(τ₁/τ₂); `sm.ceiling_ratio` (main: the two-start distance against F's bound on trained weights); input projections per channel; `sm.flow_ratio`; `sm.trunc_move`, `sm.horizon_hit`, `sm.substep_share`; `sm.sigma_gap`, `sm.raw_norm`; the variance share; for the join `body.copy_compare`, `port.*`.

---

## 9. Shapes, parameters, cost, memory and price per card

- **Parameters.** J-sm (N = 1,024, R = 32): E 54,336; W 65,536; η 1,024; U, V 65,536; w_τ, b_τ 65; z̃₀ 32; Π (98 → 256) 25,344: **211,873 (≈ 0.21 M)**, VIB and D_θ the harness's. Arm: the same. **J-sm·𝒮: + body (MLP_ι 34,440, MLP_ℓ 34,568, θ̃ 8, T̃_a 8) + port (W_k 2,048, W_d 256) + Π_d 8,192 = 291,393 (≈ 0.29 M)**, plus the body map's decoders G_k as EU2 B counts them.
- **State per stream:** z 32 (+ b 8 in the join) carried across gaps; E's window 784 cleared at gaps. **Inputs:** both people's readings and validity per 100 ms. **Outputs:** (μ, σ²) per seat and horizon.
- **Cost per frame live, B = 1:** J-sm ≈ 0.27 M MAC (E 0.11, W 0.07, Ũz and Ṽᵀp 0.07, Π 0.03); the join ≈ 0.35 M (+ the body's MLPs 0.07, port and Π_d 0.01). An absence costs n ≤ 4,096 substeps of 0.07 M MAC each live (≈ 0.3 G MAC, once).
- **Memory (24-GB card with a display):** z saved per tick and p recomputed; the harness's decoder dominates as in J-vp: **headroom ≥ 12 GiB** for J-sm, the arm and the join; V-SM-j (unfused, z per tick ≈ 0.7 GB) ≥ 9 GiB. `mem.reserved` at device level before the 0b group.
- **Price** (arithmetic, not measured; data-centre = A100-80G-class GPU-h; κ̂ on CCEQ2's footing with this family's own composition, L .5, T .25, D .25: **1.05 / 1.45** on a 4090 / 3090, CCEU2's):

| Block | Data-centre GPU-h (central) | 4090 h | 3090 h |
|---|---|---|---|
| J-sm main (filed footing, conservative; CCEU2's planning ≈ 3–4) | 13.5 (11–17) | 14.2 | 19.6 |
| V-SM block (R = 1 gate cell, `sm.lip = free`, V-SM-j at 1.5×) | 9.45 | 9.9 | 13.7 |
| arm `sm.act = hardtanh` gate cell (0.2 of a run) | 2.7 | 2.8 | 3.9 |
| **EV2 J-sm block** | **25.65** | **26.9** | **37.2** |
| J-sm·𝒮 main (J-sm + the body copy, 0.3–1.0) | 14.15 | 14.9 | 20.5 |
| V-N-sm sham need; J-sm at R = 40 (gate cells, 0.2 of a run each) | 2.7 + 2.7 | 5.7 | 7.8 |
| **J-sm·𝒮 adder** (its twin is J-sm main, already in the block) | **19.55** | **20.5** | **28.3** |
| beside, only if its rule fires: n_cap = 2,048 cell | +1.5 | +1.6 | +2.2 |
| phase 0b `sm` group (+ the join's body tests) | 0.2 (+0.1) | | |

- **Inside the record's sets** (prices only; none ranked; home days = data-centre × κ / 24 at κ 1.3 / 1.6 / 2.0; the final set is the operator's): base (184.10) + EV2 block **209.75: 11.36 / 13.98 / 17.48**; + EU2 A lean (13.7) **223.45: 12.10 / 14.90 / 18.62**; base + EV2 block + J-sm·𝒮 adder **229.30: 12.42 / 15.29 / 19.11**; with EU2 A lean as well **243.00: 13.16 / 16.20 / 20.25**.

---

## 10. Comparison with existing operations

**What J-sm is, in the plainest terms (CCEU1 EU4-m2):** an R-dimensional leaky recurrent network whose transition is a one-hidden-layer MLP of width N, spectrally normalised (a rank-R network of N units and such an MLP-RNN are the same function; Beiran et al.'s universality is MLP universality in this reading). What is specific is not low rank but: the Lipschitz bound with exact boundedness (P1–P2); the absence as the same flow on a schedule that advances its slow directions by the clock's time (§4); and the proved account of what it forgets (Proposition F under main; H1–H3 under the arm).

| Operation | What J-sm does that it cannot | What it does that J-sm cannot |
|---|---|---|
| **Attention** | a constant-size state whose persistence is a learned flow and that runs over absences of any length, bounded, with a proved forgetting law | recall of any past moment by content |
| **SSMs (S4, Mamba)** | slow directions that are not fixed axes and that inputs reorient through the units' slopes (P5); a nonlinear resting point or set | parallel scan; exact linear memory at many scales; no ceiling of F's kind (a linear SSM at λ = 1 holds any amplitude) |
| **Linear attention, fast weights (DeltaNet, GDN, Titans)** | no write rule: a state that holds or lets go by its own dynamics, over absences too | associative storage of key–value pairs |
| **LSTM, GRU** | the same cells can form approximate line attractors when trained (Maheswaranathan et al. 2019); J-sm adds P1–P2 at every step, the absence as the same flow, and F or H1–H3 as proved statements | free nonlinear content per frame; gates per coordinate (multiplicative holding without F's ceiling) |
| **Lipschitz and stable recurrent networks** (from memory: Erichson et al. 2021, Lipschitz RNNs; Chang et al. 2019, AntisymmetricRNN, note in research/; Rusch and Mishra 2021, coRNN; Miller and Hardt 2019, stable recurrent models; the contraction line of Lohmiller and Slotine 1998 and Revay and Manchester 2020, notes in research/) | Miller and Hardt show that **uniformly contractive** recurrent models are approximated by truncated feed-forward ones. J-sm under main is non-expansive but not uniformly contractive (the bound is approached as units' pre-activations go to zero); Proposition F places it between: two pasts approach each other at least as D^{−1/2}, not exponentially, so a fixed truncation does not approximate it uniformly, yet nothing large is held forever. The arm removes F's ceiling. AntisymmetricRNN and coRNN preserve norms by construction (λ on the unit circle); J-sm learns where it is slow | norm-preserving long memory by construction; oscillatory memory |
| **NTM, DNC** | no addressing; persistence by geometry | external memory with allocation |
| **Kalman fast weights (v10's C rung)** | no certainty, no write; holding is the flow's | certainty-weighted writes, variance per entry |
| **J-vp, EU2's body, v10's map** | as EU4 §5 | as EU4 §5 |

**The join (J-sm·𝒮)** against EU2 B (J-vp-n): the same body law and need port, keyed over a flow state instead of a written memory; 137 tokens shorter; 40 carried numbers against 3,521. **Special cases:** J-sm·𝒮 at W_d ≡ 0 is J-sm bit for bit; J-sm at Ũ = Ṽ = 0 is the rank-0 corner; φ → identity gives the linear corner (X3-A2's generator at rank R); the arm at its H3 boundary holds an exact flat. No earlier line in the record has J-sm as a special case.

---

## 11. Ingredients, and what was left out

**Used:** X3-A2 (a fixed-size recurrent state that holds directions without exploding), here nonlinear and low-rank; X3-B7 (the elapsed-time step: a gap is the same line run for its flow); X3-B8 (absence as a point of the domain: ξ = 0, masks); X2-I4 and X1-S5 (a spectrum of time scales), produced by J's learned spectrum; X2-I13 (an input-dependent step size); X3-A8, A9 and X1-R1 (one law for both seats, him read through her body map); X3-D1 and X2-I32 (predict both people); X3-D3 (VIB); X3-C4 (affect as reads, never as state variables). **For the join, through EU2:** X2-I25 and X3-B7 (the bounded two-rate body, birth at the absent balance); X2-I23 (the deficit only at read time, never read by a carried state); X3-D6 and X1-K1 (need keys a read; a memoryless overlay). From the field: rank-R connectivity with free loadings (Mastrogiuseppe and Ostojic 2018; Beiran et al. 2021), the network time constant τ_s/(1 − λ) (Vinograd et al. 2024), the line-attractor score (Nair et al. 2023), input-switched persistence (Liu et al. 2024; Mountoufaris et al. 2024), a persistent state that keeps its cause's identity (Kennedy et al. 2020), all as EU4 cites them. From mathematics (from memory): Edelstein 1962 (strictly contractive maps on compact spaces), Reich 1979 (Krasnosel'skii–Mann), the mean ergodic theorem (von Neumann), Fejér monotonicity.

**Left out, deliberately:** any write rule, store or ring; acts; any regulariser that rewards slowness; per-unit time constants (they break P2's scalar step); a held subspace built by hand (it would make part of "moves" into "only fades" by construction, deciding part of the `own.time` row); a gap flag in any parameter; the body's level as an input to the population (J-sm-b, recorded, not booked); the lack on Π's pre-activation (it would invent); a parallel-in-time nonlinear solver (not booked).

---

## 12. The interface needed from v10.7 (EV1 writes it in parallel)

| # | Item | Test |
|---|---|---|
| V-1 | **`Family.scan_kind = nonlinear_seq`** (CCEU2 item 11), read by `perf.block_profile` and the κ rows; `sm.substep_share` booked | `slot.conform.chunk_vs_step` |
| V-2 | **`gap_form = substep` with the family's own line** (A.11 N3 naming `own_line(n)`; CCEU3); the family's `run_chunk` owns the **tick plan** (substeps and identity pads per stream) | **`sm.gap_is_line`**: a substep equals the line at ξ = 0, bit for bit under deterministic kernels; `iter.pad_identity` |
| V-3 | **three durations** from `W.own_time`: Δ_raw, D_clock = κ_u(Δ), D_flow = D_clock(1 − 𝟙^held) (CCEU2 O-1); the floor reads D_clock, the flow D_flow, the body `BodyLaw.step(x, gap, D_clock, D_flow)` | `rows.u`; B.5 |
| V-4 | **`num.hard` kind `sched` with a declared parameter snapshot** (τ̂_∅ read once per optimiser step, detached, host float) for n and D_eff (CCEU2 item 6) | `sm.n_schedule_only`: n and D_eff are unchanged when every tensor of the graph is perturbed within a step |
| V-5 | **the acts-refused lattice rule** (CCEU2 O-2): z {source}, b {source}; descriptive tags as labels | `guard.leaf_pure` passes on z and b |
| V-6 | **`cleared_at_gap`** class for E's window (CCEU1 EU1-m3) | `absence_freezes_rings`: bit-identical, or zero where declared cleared |
| V-7 | route prefix **O12-** for [P-EV2] (aliases S-1…S-3 → O12-1…O12-3), O12-4 for the join | `slot.conform.routes`; `names.aliases` |
| V-8 | **`num.sigma_exact`** by the R × R Gram matrix, stop-gradient eigenvector; `sm.sigma_gap`, `sm.raw_norm` | `num.sigma_exact_vs_svd` (tolerance) |
| V-9 | **one `sets.equal_state`**: numel carried across a gap (J-sm 32, J-sm·𝒮 40), across a chunk beside (+784); V-SM-j, V-SM-b, V-SM-m, V-N-sm, J-sm at R = 40 in `requires_cells`; the R = 1 and arm cells as gate cells | `sets.requires_cells` |
| V-10 | **`body.module_of_record`** for the join's `BodyLaw` and `NeedPort` (EU2's module, identity-checked; the port returns (key, twin) and takes `perm`); `body.law_shared` across the set | identity test; `need.port_*`; `nest.jsm_s_jsm` (W_d ≡ 0 ⇒ J-sm bit for bit) |
| V-11 | **never in Rule A, never by any loss:** `sm.lip`, **`sm.act`**, the n_cap levels, the V-N-sm and R = 40 cells, `sm.trunc_move`'s rule; reason: each would choose by loss what "moves" does across an absence, or whether the need-keyed read is kept | B.6 |
| V-12 | determinism: the fixed-order reduction kernel; `det.control_equal`; `sm.kernel_vs_loop` at the tolerance form | phase 0b |
| V-13 | `max_delay = 0` frames for every her-source input (her readings reach z and the read on the same frame); `window_covers` over 20 frames on all synthetic lives | `guard.window_covers` |
| V-14 | logs and price rows: §8's diagnostics (validation only, read by nothing); §9's κ̂ and memory rows; the [P-EV2] column in B.10 | `guard.eval_unread`; `mem.reserved` |
| V-15 | VIB draws keyed by the real frame index; ticks consume no draw (CCEU2 O-5) | `iter.keys_by_frame` |
| V-16 | `ActReadable` not offered (`acts_forms = ∅`); no ghost slots | `slot.conform.protocol` |

---

## 13. Settings rows: the [P-EV2] column (one row per switch; nothing decided; no default labelled as chosen)

| Switch | [P-EV2] J-sm (main and arm) | [P-EV2] J-sm·𝒮 |
|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, guests' templates, `attn.feeds`) | no place; nothing releases; no partner-specific parameter | no place; "a share is not a name"; his channels reach the body only through R |
| **`ache.ages`** | no place (z is a position; nothing records how long anything lasted) | no place: "no state keeps how long a lack lasted, outside the body's present level; the level enters no write" (J-sm-b, which would give it a place, is recorded and not booked) |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only (a push moves the one position); overlay, `cause_birth`, `write_depth` n.r. | the same; the body erases |
| **Joint (pull, floor) row** | birth and drain at z₀ whatever the pull; **(on, 0) ≡ (off, 0) n.s., drawn once; inherited-flow label (§3.2)**; at floor > 0 the destination z̄₀ under "only fades", a compromise with the flow under "moves" | as J-sm for z; the floor and pull do not reach the body (labelled) |
| **Permanence floor** | an additive fade at r_min on D_clock; collapses any resting set to one point; **floor label: "the floor adds its rate to every fade on this slot; elsewhere it clamps a learned rate; on every slot nothing is held much longer than 1/r_min"**; no level | as J-sm; does not reach the body |
| **`seek.forecast`; L27** | no act path. **O12-1** (his forecast through z from her inputs), **O12-2** (the read's direct ξ° path to his forecast), **O12-3** (the diagnostics' input projections, validation only); each "encodes no act path; broader than off; not the record's direct-effect form; predictive, not causal; a guard, not a decision". The absent flow holds the population's association of both people's features with both people's futures, learned from recordings and read only by the forecast (labelled). "On" n.r.; L27 no place | as J-sm, plus **O12-4**: the need-keyed read's change of his forecast at q against its twin, validation only, "what her need changes in what she expects of him; not an estimate of her effect on him; read by nothing" |
| **`own.time`** | **both stances representable, settable live, no default.** Label beside B.5's stance column: "[P-EV2]: under 'only fades' at floor 0 the state is held exactly; under 'moves' it settles toward the learned resting point (main: remainder ≤ √(8.39 τ_∅/D), 0.051 of the radius at the live horizon) or resting set (arm: its projection where H2 holds) within H = 0.8·n_cap·τ_∅". Stopped clock: identity at both | z as J-sm; the body: both stances (`BodyLaw` with D_flow), no default |
| **`gap_replay`** | — (no replay) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full drain z → z₀, independent of the pull; his-only drain n.r. (z is joint); `partner_maps` no place | z → z₀; the body's full drain to its birth balance; a his-only drain of the body's intake: EU2's two offered forms, none chosen; every destination independent of the pull |
| **`omission.stings`** | n.s. (whether his unchanged readings move z is whatever the learned flow does); never pooled | n.s. |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | the harness's inputs; K4's masks act on the kept columns before E (word clause through his speech target at factor 1); no new site | as J-sm; the body reads masks at `k4_write` |
| **Singular evening; `keep_singular`; keep criterion** | no keep flag acts on z: levels n.s.; `keep_singular` n.r. **G5: "one frame moves z by at most 2Δt/τ_t ≤ 1.6 on the unit ball (at τ_lo = 0.125 s); how long that lasts is the learned flow's, the same for every moment; under main no difference lasts beyond √(8.39 τ_hi/D)"** | as J-sm; one frame moves a body variable by at most 18.1 % of its distance to balance |
| **ϑ_N** | no site (no body, no acts) | no site (no acts) |
| **Principle 3** | `strong` live (her body map on both seats); `complete` booked, labelled broader; nothing bounds mirroring (D171); the Lipschitz bound limits the state's step, not any output, and is not there to prevent copying | the same; the door extended to b and d̂ |
| **Drawing** | every n.r./n.s. cell not drawn and printed; the (on, 0) pull cell once; the R = 1 and arm gate cells | the same; V-N-sm and R = 40 gate cells |

---

## 14. What could reach Claude

Nothing. No z, body value, lack, key, rate, time constant, resting point or set, line-attractor score, ceiling ratio or diagnostic produces text or enters a prompt (Principle 4; `guard.no_prompt`). How the state might change how Claude processes is not opened here. **No fixed text for Claude is proposed.**

## 15. Left open (recorded)

- **Whether forecasting 2–30 s on chained lives and synthetic gaps makes any direction slow** is untested; at birth none is, and the gate's bars decide whether the state is alive.
- **Whether Proposition F's ceiling costs anything on Seamless** (the data's gaps run up to a day; the ceiling there is ≈ 0.1 of the radius at τ_hi) is A6's reading; whether a trained arm approaches H3's boundary is `sm.fix_dim`'s.
- **F's constant is global and loose** (about four times the marginal example); a sharper constant would need the units' pre-activation distribution and is not claimed.
- **H2 needs its region condition**, which is checked per gap by the two-start log, not assumed.
- **The fused kernel is unmeasured**; the filed launch-bound price stays booked until `perf.block_profile`.
- **Aligning gap frames to chunk starts** (which would remove the substeps from the frame loop) is not proposed: it would move every family's gap placement (CCEU2).
- **J-sm-b** (the body's level into the population) and **J-ps·sm** (particles moving by this step; EV3's slot) are recorded here, not written.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
