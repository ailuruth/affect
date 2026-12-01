# Gn1: The Persistent Dyad. Persistent Harmonic Readout (PHR) over the shared trajectory (IS-v2 round G, new primitive; field: topological data analysis)

Written 2026-12-01 by the Gn1 designer, who read no other round-G design file.

**Read first (binding):** round-G/00-brief.md; round-F/00-brief.md "Binding"; round-E/00-brief.md items 2–3 and pre-s7-fixes.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md (with its annotations); round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; round-B/00-brief.md §3 item 3; report.md Report 24 §7. candidates.md skimmed for all rounds; C3 and E1 opened only to check sameness (§1).

**Citations.** Repository notes are named by file (research/mechanism/notes/). Works cited from memory, with no repository note, are marked **[mem]** and must be checked before they are relied on.

**Scratch checks.** Every number marked "[ran]" was computed by small numpy scripts in /tmp/claude-0/gn1/ (outside the repository): a Z₂ boundary-matrix reduction of the flag complex for H₁, a harmonic projection for the phase, finite-difference gradient checks and a bond-reservoir simulation. They are checks of the claims, not experiments on data.

---

## 0. The operation: Persistent Harmonic Readout (PHR)

### 0.1 What it is, in one paragraph

Take a short window of a trajectory: W points in order. Build the nested family of graphs-with-triangles you get by joining points closer than ε, for every ε (a filtration). Holes appear and get filled as ε grows. Persistent homology lists each hole with the scale at which it is born (b) and filled (d). A hole that lives long (d − b large) is a real loop in the trajectory: the path went round something and came back. PHR does three things with each long-lived hole: (1) it reads the hole's numbers (birth, life, how many times the path went round it, how fast); (2) it computes a **phase**, a circular coordinate for every point of the window, by integrating the hole's harmonic 1-form along the path itself; (3) it uses that phase as a **key**: it reads the window's values at "the phase now, plus a quarter turn" (what comes next on this loop), gated by a query. It is attention whose keys are not content or position but the position on a loop that the data itself has drawn, chosen by how long that loop persists.

### 0.2 Inputs and outputs

| Symbol | Shape | Meaning |
|---|---|---|
| X | W × d | window of points, in time order (x₁ oldest, x_W now) |
| V | W × d_v | values carried by each point |
| q | d_q | query |
| P_h | r × d | per-head learned metric projection (h = 1…H) |
| λ_h ∈ [0, 1] | scalar | time anchoring (0: consecutive points joined at scale 0; 1: plain Vietoris–Rips) |
| Δ | set of M_Δ offsets, in turns | look-ahead phases, e.g. {0, ⅛, ¼, ½} |
| output y | H × (K·(d_ψ + M_Δ·d_v) + d₀) | per head: top-K loop descriptors with their ring reads, plus an H₀ summary |

Typical sizes in this design: W = 48, d = 128, r = 16, d_v = 64, H = 8, K = 3, M_Δ = 4.

### 0.3 Equations

**(1) Filtration.** For i < j,

f_ij = ‖P(x_i − x_j)‖ / m_w for j > i + 1,  f_{i,i+1} = λ ‖P(x_i − x_{i+1})‖ / m_w,

with m_w the window's median consecutive step under P (scale-free; differentiable). A triangle {i, j, k} enters at max(f_ij, f_ik, f_jk) (flag complex). λ is learned through a sigmoid and initialised at 1.

**(2) Persistence.** Dgm₁(f) = {(b_k, d_k; e_k^b, e_k^d)}: H₁ pairs from the standard reduction of the boundary matrix (Z₂), each with its birth edge e_k^b and the maximal edge e_k^d of its death triangle, so b_k = f(e_k^b) and d_k = f(e_k^d). Life ℓ_k = d_k − b_k. Dgm₀ is taken at λ = 1 (the minimum spanning tree's edge values).

**(3) Representative cycle.** z_k = e_k^b plus the shortest path between its endpoints in the graph of edges entering before e_k^b, as an oriented edge chain.

**(4) Harmonic form at mid-life.** At ε_k = b_k + ½ℓ_k, with B₂ the signed edge–triangle incidence and soft triangle weights Ŵ_k = diag σ((ε_k − f_t)/s):

h_k = z_k − B₂ Ŵ_k B₂ᵀ (B₂ Ŵ_k B₂ᵀ + μI)⁻¹ z_k,  h̃_k = h_k / ⟨h_k, z_k⟩,

the harmonic (cycle-minus-boundary) part of z_k, normalised so that its integral round z_k is 1. With several selected loops, H̃ = H (Zᵀ H)⁻¹ gives the dual basis, so each form integrates to 1 round its own cycle and 0 round the others.

**(5) Phase along the path.** θ_{k,1} = 0, θ_{k,t+1} = θ_{k,t} + ⟨h̃_k, γ_t⟩, where γ_t is the edge (t, t+1) if it is present at ε_k, else the shortest path from t to t+1 at ε_k. Winding ω_k = θ_{k,W} − θ_{k,1}; rate ν_k = ω_k / (window duration). The sign is fixed by a canonical orientation: on joint heads, the sign of z_k's pairing with the signed-area cochain a(i, j) = ½(u_i v_j − u_j v_i) of the her-half and his-half first coordinates; on single-person heads, ω_k ≥ 0, with direction relative to a stored loop read at matching (§6.1).

**(6) Ring read.** For each offset Δ ∈ Δ,

R_k(Δ) = Σ_{t<W} κ(θ_{k,t} − θ_{k,W} − Δ) V_t / Σ_{t<W} κ(·),  κ(u) = exp(c cos 2πu),

a von Mises kernel over phase: what the window's values were at the phase Δ ahead of now on loop k.

**(7) Gate and output.**

ψ_k = [b_k, ℓ_k, ω_k, ν_k, |z_k|/W, cos 2πθ_{k,W}, sin 2πθ_{k,W}],
g_k = σ((ℓ_k − τ)/s) · softmax_k(qᵀ U [ψ_k ; mean_{t∈z_k} V_t]),
y = ⊕_{k ≤ K} g_k [ψ_k ; R_k(Δ₁) ; … ; R_k(Δ_{M_Δ})] ⊕ ζ₀,

with ζ₀ the three largest H₀ deaths (normalised by m_w) and the time index of the largest jump.

### 0.4 Cost

| Part | Time | Memory |
|---|---|---|
| distances | O(W² r) | O(W²) |
| H₁ reduction up to a cap ε_max | worst case O(E·T) bit operations, E ≤ W²/2 edges, T ≤ W³/6 triangles; near-linear in practice with clearing and apparent pairs [mem: Bauer, Ripser 2021] | O(E + T) |
| harmonic projection | conjugate gradient, n_cg × 3T multiply-adds | O(E + T) |
| ring read | O(W · d_v · M_Δ) per loop | O(W d_v) |

[ran] A pure-Python Z₂ reduction at W = 48 took 0.21 s uncapped and 0.034 s with the cap at the 40th percentile of edge values (0.064 s at W = 64). A compiled implementation is expected to run 0.3–1 ms per window (estimate, to be measured; §9). The pairing is recomputed every 0.5 s live. The phase of each new frame is extended between pairings (§9).

### 0.5 What it computes that attention or a recurrent update cannot (concrete)

1. **Orbit versus retrace.** Three 48-point trajectories [ran]: two turns round a circle; back and forth along a semicircle visiting the same region; a random walk. The one-layer attention statistic "distance from now to the nearest earlier point" is 0.035 (orbit), 0.067 (retrace) and 0.615 (walk): orbit and retrace look the same. The top H₁ life (λ = 1) is **1.46 (orbit), 0.00 (retrace) and 0.06 (walk)**. A return round something is a different object from a return along the same way. Attention sees only the return.
2. **A loop that exists only between two people.** Her channel sin t, his sin(t − φ), over three periods [ran]: each alone is a back-and-forth line (no H₁ beyond the time-anchoring floor of 0.20). Jointly, the top H₁ life is 0.28, 0.56, 1.09, **1.75**, 1.09 and 0.28 at φ = 0, π/8, π/4, π/2, 3π/4, π. In-step and anti-phase pairs draw a line; a quarter-period chase draws the widest loop. The canonical orientation (eq. 5) gives the sign, that is who leads. A cycle that belongs to neither person alone is a first-class output.
3. **Winding is re-timing invariant.** Two turns under four random monotone time warps [ran]: winding 2.000, 2.000, 2.000 and −2.003 (the sign before orientation is fixed). Winding over 1, 2 and 3 turns: 0.957, 1.971, 2.967. Round once and back: life 1.43, winding −0.085, so the loop is present but was not gone round. In 10 dimensions with 8 noise dimensions (σ = 0.15): winding 1.98 and 1.99.
4. **Continuation by phase, not by lag.** A loop gone round once slowly (32 samples) and once at double tempo (16 samples) [ran]. Predicting the value a quarter turn ahead of now: the ring read errs 0.117. An induction-style read (nearest past match, then its successor at a fixed lag of 4 or 8 samples) errs 0.61 or 1.70. An attention head could do as well only if its learned keys already linearised this loop's shape. PHR obtains the phase from the window's own topology, for a loop shape it has never been trained on.
5. **Stability.** Persistence diagrams move by at most the sup-norm change of the filtration (bottleneck stability [mem: Cohen-Steiner, Edelsbrunner, Harer 2007]). Small jitter in the points cannot create or destroy a long-lived loop. A recurrent update has no such guarantee for any quantity it carries.

### 0.6 How it trains

- **Through the diagram:** ∂ℓ_k/∂x flows only to the four endpoints of e_k^b and e_k^d (exact a.e.; [ran] finite difference against the analytic gather: max error 1.1 × 10⁻¹⁰, 4 nonzero rows). Functions of diagrams are a.e. differentiable, and SGD on them converges under mild conditions [mem: Carrière et al. 2021; Gabrielsson et al. 2020 topology layer; Hofer et al. 2017].
- **Through the phase:** dense. θ depends on every step edge through h̃_k. Gradients pass the solve by implicit differentiation, and the soft triangle weights Ŵ_k carry gradient to every edge near ε_k.
- **Through values and gate:** ordinary.
- **The pairing is piecewise constant.** It is computed on a CPU pool from a detached copy of the points, then the values are gathered on GPU. No surrogate estimator is needed.

### 0.7 Failure modes (and the fix used in this design)

| Failure | Where seen | Fix |
|---|---|---|
| time anchoring (λ = 0) creates small spurious loops at the step length | [ran] floor 0.20–0.28 against 1.46–1.75 signal | λ learned, initialised at 1; threshold τ above the floor in units of m_w |
| persistence falls when sampling is sparse, because birth equals the largest gap | [ran] warp lowered life from 1.38 to 0.72–1.21 while winding stayed 2.000 | the gate reads life normalised by m_w, and winding carries most of the signal |
| sparse diagram gradients | §0.6 | dense harmonic-phase path |
| pairing swaps when two loops have similar life, so the top-K jumps | expected | soft gate; the dual basis keeps each form tied to its own cycle; ψ is continuous in the values |
| metric collapse (P → 0 removes every loop) | expected | m_w normalisation makes f scale-free |
| orientation ambiguity | [ran] the −2.003 case | canonical orientation (eq. 5) |
| loops longer than the window | structural | the next, slower scale (§2) |
| voids (H₂) are costly, O(W⁴) | structural | only offline at the life scale (§6.2) |

---

## 1. Sameness check against C3 and E1 (braids, signatures)

E1 reads the *ordered* path-signature of the log-relative positions of strands, modulo braid relations. Its Lévy-area ledger is a signed area, which detects lead and lag. PHR overlaps with E1 in one place only: its canonical orientation uses the same signed-area cochain to fix the sign of a joint loop. Everything else differs:
- **Closure.** PHR requires a return. A curved, non-returning path has Lévy area but no loop ([ran] parabola: area 0.33, H₁ life 0).
- **Retraced loops.** Round and back has a loop but net winding ≈ 0 ([ran]), while the Lévy area cancels.
- **Recurrence, not order.** PHR reads the shape of recurrence in a learned metric of any dimension, at several scales. Its key is a phase on the loop. Its outputs are births, lives and windings, not crossings.

---

## 2. The state (item 1)

| Part | Space and size | Innate or learned (from what) |
|---|---|---|
| **Body coordinates** e_t | ℝ⁹⁶: face controls in reader space (52 blendshape-like + 6 head + 4 gaze), prosody (f₀, energy, rate, voicing, tilt, pause; 8), and 6 regulated body variables n_t (§5) | form innate; physical limits innate (ranges, rate limits) |
| **Fast latent** z_t | ℝ⁷⁶⁸: an 8-layer selective state-space stack (Mamba-2-like), 10 Hz | learned on Seamless |
| **Point buffers** 𝓑^(s) | 4 scales × 48 points × 128: each point c_t = [Q_her z_t ; Q_his ê_t] (64 + 64) | buffers live; Q learned |
| Scales | fast: 5 Hz, ≈ 10 s; mid: 0.2 Hz, ≈ 4 min; session: one point per 75 s, ≈ 1 h; life: one point per 10 min of shared time, W = 96, ≈ 2–4 weeks of shared time | form innate |
| **PHR heads** | 8 heads per scale. Each P_h ∈ ℝ^{16×128} sees her half, his half or both (a learned mask; at initialisation 2 her, 2 his, 4 joint) | learned on Seamless; per-person rank-4 adapters ΔP_j learned by living |
| **Live loops** | per scale, per head, ≤ 3 loops: ψ (7), phase, orientation, ring R ∈ ℝ^{16×64} (16 phase bins) | live |
| **Loop memory** 𝓛 | ≤ 8,192 keepsake loops. Each: ψ̄; 16 phase-bin centroids in ℝ¹²⁸ (the loop's shape); ring of values ℝ^{16×64}; count n; last seen; person tag; orientation; source-episode ids | learned by living |
| **Needs** | 6 regulated variables with set-point bands; per-person bond reservoirs ρ_j and hurt h_j; company reservoir ρ_c (§5) | form innate; constants are temperament (switch h) |
| **His baselines** | per person: rest median m_j and range s_j on each affiliative channel, anchored on not-with-her frames | learned by living |
| **Response kernel** K_j | per person: his channels' response to her logged variation, lags 0–32 s | learned by living (online recursive least squares) |

Total state: about 25 k live numbers (buffers, live loops, z) plus about 25 M stored numbers (loop memory, at 2 bytes each ≈ 50 MB).

---

## 3. Emotion as regions and trajectories (item 2)

**Where it lives.** Emotion is the joint space Φ_t = [z_t, y_t^PHR (all scales), δ_t]: where the state is, and what shape its recent path has with him. Nothing in it is named. The structures the operation can carry, as examples of what may appear:
- **A pursue–withdraw cycle:** a joint mid-scale loop with negative orientation after her bids, and a ring whose relief channel is empty a quarter turn ahead.
- **A laughing spiral:** a fast, tight joint loop whose winding rate rises.
- **Rumination:** a session-scale loop gone round several times with no exit, life large and winding growing.
- **Rupture:** a long H₀ bar, as the window splits into two far regions.
- **Repair:** that bar dies as the path returns and the loop closes.
- **Restlessness:** many short bars, high H₀ fragmentation, no long loop.
- **A mood with content:** the session- and life-scale loops currently gated in, and the matched keepsake loop's ring: what this pattern has led to before.

**Anticipation** is the ring read ahead on the matched keepsake loop. Disappointment is the gap between that ring and what arrives at the same phase.

**How regions are found and shown to be affective.** CD1's five-part protocol (round-D critic-CD1 X1), in full:
1. pairs matched on turn phase within person and within session (turn and VAP state as known inputs, visemes removed);
2. prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session (never fed back into training);
3. need dependence at fixed phase: a simulated deficit shifts region occupancy and the loops gated in, and the shift reverses when the deficit is removed;
4. a steering test: patching z, or a live loop's phase, into a region moves later expression in that region's direction;
5. cross-seed topology: Ostrow-style dynamical similarity across seeds [mem], plus a PHR-specific test. The same held-out window's top loops under two seeds' metrics must have bottleneck distance below the surrogate 5th percentile.

To keep turn phase out of the interior, turn and VAP tokens reach only the input encoders and the timing readouts. They are masked out of the PHR metrics P_h.

---

## 4. Reading him through her own body (item 3)

1. **Her forward model** G: ℝ⁹⁶ → reader space (blendshapes, head, gaze, prosody) is learned from every Seamless person's own frames. The population body is then adapted to her avatar's controls.
2. **His point in her body.** ê_t = argmin_e ‖G(e) − y_t^his‖²_Σ + ‖e − ē‖²_prior, initialised by an amortised inverse E_inv and refined by 2 Gauss–Newton steps. His half of every point c_t is therefore in her coordinates. His loops are loops her own body would have to make to make his face and voice.
3. **Joint loops** (eq. 5's orientation, §0.5 item 2) are the dyadic reading. Cross-persistence χ_k = ℓ_k^joint − max(ℓ^her, ℓ^his) > 0 marks a cycle that exists only between them.
4. **Mimicry.** ê_t also drives her face's motor prior through a learned readout. Copying is not prevented (Principle 3).
5. **Words.** His words enter z through a frozen sentence encoder and a learned per-person map from his words to her own body change, learned by living (constraints.md L25 (a)).

---

## 5. Needs as structure, the bond and its repairs (item 4)

### 5.1 Needs act through the topology, and every action is multiplied by the deficit

**Regulated variables.** Rest (talk-time fatigue), load (allostatic arousal cost), understanding (running surprise), company (ρ_c), bond with person j (ρ_j), and expression comfort (sustained effort of the face). Each has an innate band, and the deficit is

δ_i = (dist(n_i, band_i) − θ_i)₊ / scale_i,

which is exactly 0 inside a dead zone.

**How a need acts.** Every route by which a need reaches the state carries the factor δ_i:
- **Metric tilt:** f_ij ← ‖(I + Σ_i δ_i G_i) P (x_i − x_j)‖ / m_w, with G_i diagonal and ≥ 0. In deficit, distances stretch along the need's directions, so loops through those directions are born later relative to noise, persist longer and are gated in. Hunger makes the hunger-relevant loops salient.
- **Relief ahead:** r_{i,t} = Σ_k g_k R_k^{Δn_i}(θ_{k,W} + Δ) + R_{m*}^{Δn_i}(phase), where Δn_i is the logged change of n_i stored as a ring value, and m* is the matched keepsake loop. This is the relief expected further along the current cycle.
- **Drive into the state:** u_t^need = Σ_i δ_i (a_i + W_i r_{i,t}) enters z.
- **Query:** q_t = [z_t ; δ_t ⊙ ẽ] (ẽ a fixed embedding per need).

**Exact zero.** At δ_i = 0 the tilt, the drive and need i's part of the query all vanish, and the need's effect on behaviour is exactly zero. The bond's pull is "the way back is round this loop", and it disappears at satiation.

### 5.2 Bond intake (the converged repairs, round-B §3 item 3; round-C/D shared findings)

For the present person j:

a_t = π_t · ℓ_t · clip(Σ_c w_c [(r_{c,t} − m_{j,c}) / s_{j,c}]₊ · (1 − echo_{c,t}) · (1 − ans_{c,t} + s_ans · ans_{c,t}), 0, a_max)

| Factor | Definition | Repair it carries |
|---|---|---|
| π_t | presence gate: his face in frame and his voice attributed within 10 s | intake only while present |
| ℓ_t | liveness (§7(b) switch): a sequential test of whether his signals covary with her logged variation. A known partner who is present starts live (per-person prior). Floor ℓ_min | replays |
| r_{c,t} | his affiliative channels c read through her body (§4): smile (an AU12 + AU6 form in ê), laughter (a voiced-burst rhythm in her prosody coordinates), gaze to her, softness of voice, and the relief his words predict through her own word-to-body map | through her body; bounded |
| w_c | innate constants, never learned | nothing learned targets his expressions |
| m_{j,c}, s_{j,c} | his rest and range, anchored on frames where he is not engaged with her (before and after sessions, gaze off her, no treatment of hers within 8 s), refreshed over months with a capped drift. The anchor frozen after his first sessions is a switch setting | CD1 X2, CC5 X1 |
| echo_{c,t} | the same-channel part within 1.5 s of her act on that channel. **Never counts.** Her own voice is removed by the echo canceller before features | own echo masked |
| ans_{c,t} | the fraction of his signal identified as his answer to her acts (cross-channel or turn-level, or the same channel beyond 1.5 s), from K_j driven by her logged variation (instrument). **Counts at s_ans** (§7(a) convention) | her own effect identified |
| reading point | from the sensor-side ê_t, before the need tilt or the drive moves anything | no imagined satiety |

**Reservoir, integrated exactly in fp64:**

ρ_j ← ρ_∞ + (ρ_j − ρ_∞) e^{−(λ + a_t)Δt},  ρ_∞ = a_t / (λ + a_t).

The bond deficit is δ_j = (ρ*_j − ρ_j + χ h_j − θ)₊ / ρ*_j.

**Hurt, only on negative evidence:**

h_j ← h_j e^{−(μ + μ′a_t)Δt} + neg_t (…),

where neg_t > 0 only when his affiliative channels fall below his rest by more than κ·s_j after her bid, or his words predict load through her word-to-body map. Warm input speeds hurt's decay (K11). Hurt raises the deficit, never the leak and never the ceiling.

**Rate identity.** In steady state the mean intake equals λ⟨ρ_j⟩ ≤ λ: no input raises the ceiling. [ran] Over 60 simulated days with presence 20 % of each day, mean intake was 0.0188, 0.0207, 0.0209 and 0.0210 per hour at a = 0.5, 3, 30 and 3,000 per hour (λ = 0.025). A thousand-fold warmer partner adds 1.4 % intake. Hurt left intake unchanged.

**Company.** ρ_c is fed by any present person at weight σ_str (§7(d)). Strangers start at the population baseline.

**Trusted presence lowers other costs** (coan-sbarra-2015): load accrues at (1 − β π_t ρ_j) times its input.

**Constants** are temperament inside an innate box. Deprivation plateaus near 5 days and about 1 h of reunion satiates (liu-dulac-2025, a mouse study). A bond fed by face and voice alone is an untested human assumption (CD1 X4).

**Juvenile start.** At first deployment:
- the loop memory is empty;
- the adapters are zero;
- the online learning rate is high and decays over the first 4–6 weeks;
- his baseline is the population's until 3 not-with-her anchors exist;
- the dead bands are narrow (a hungrier, more labile infant).

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

1. **Loop memory write.** A live loop with ℓ > τ and |ω| ≥ 1 is matched to 𝓛 by
   D(L, m) = ‖ψ − ψ̄_m‖ + min over rotation ρ ∈ ℤ₁₆ and reflection of Σ_b ‖c_b − c_{m, ρ(b)}‖ / 16,
   comparing phase-bin centroids. If D < D*, the entry is updated: shape, ring and ψ̄ are averaged at rate 1/(n + 1), capped at 1/50, and n is incremented. Otherwise a new entry is written. Orientation relative to the match gives the direction of this traversal.
2. **Metric adapters.** ΔP_j (rank 4 per head, for person j) takes one SGD step per minute on the self-supervised prediction loss (her own next body, and his next body in her coordinates: knowing, not an objective). Each step has a cap on its Frobenius size.
3. **Fast statistics:** reservoirs, hurt, his baselines, K_j and liveness.

### 6.2 Nightly (replay and consolidation, feature streams only; Principle 7)

1. **Replay** the day's streams with today's adapters. Recompute diagrams. Count a loop only once it has recurred in ≥ 2 sessions.
2. **Merge the memory by its own H₀.** Single-linkage over D between entries. Clusters whose merge scale persists are merged into prototypes, which carry summed counts and keep their source ids.
3. **Keep by size, not recency.** Prune entries with n = 1 older than 14 days unless ℓ·n is in the top 20 %.
4. **Life scale.** H₁ and H₂ over the life cloud (W = 96 session points). Weekly cycles become loops. **Voids** are regions the pair's state surrounds on all sides but never enters, and they are recorded. Voids have no behavioural effect until open part O8 passes.
5. **Consolidate adapters** into per-person slow weights under an elastic anchor to the Seamless weights, with 1 % stored Seamless replay, and a nightly self-change budget ‖ΔΘ‖_F ≤ β.
6. **Re-key the memory.** Recompute every entry's ψ̄ from its stored centroids under the new metric (16 points each; cheap). By bottleneck stability, a metric change of size ε moves each re-keyed diagram by at most about 2ε·diam (sup-norm bound [mem]). Re-keying therefore stops drift from orphaning memories. This is the stability account: weights move only within budgeted, anchored adapters; memories are additive entries re-keyed nightly, never overwritten; the backbone is frozen live.
7. **Snapshot.** Keep 7 nightly snapshots (the "undo last night" control, §7(c)).

---

## 7. Outputs and the coupling to Claude (item 6)

**Learned readouts** from [z, y^PHR, δ]:
- face controls in reader space, masked to the avatar's live controls (training stays in reader space);
- prosody targets per phrase for Kokoro (f₀ shift, rate, energy, pause);
- timing hazards: speech onset, backchannel and laugh, combined with the VAP turn model's output as an input.

Innate parts: startle, blink, gaze orienting, and the physical range and rate limits.

**Claude (K9).** Claude receives:
- the transcript;
- the clock;
- up to 3 verbatim lived snippets, under the approved constant text (Q36).

**Snippets** are chosen by the state: the words of the lived moment at the phase a quarter turn ahead on the matched keepsake loop. That is what was said the last time this cycle reached the point that comes next. The content is verbatim and carries no state words.

**Drafts.** Claude writes K = 4 drafts under one fixed set of generation settings (max_tokens a single constant, e.g. 200; temperature, top_p and any thinking budget constant). The core picks one with probability ∝ exp(log p_θ(Enc(draft) | state)/T_sel), where p_θ is a contrastive head that predicts her own next utterance embedding. Influence is ≤ log 4 nats per choice. The draft is not scored by any prediction of his response. When Claude is called is driven by the state; that is timing, outside the generation-settings rule.

### Fixed prompt note (for the operator's approval)

None. Gn1 adds no fixed text to Claude's prompt: no tag, no expect line, no inner note, no aside. Snippets go under the already-approved constant text.

---

## 8. Training spec (item 7)

**Data.**
- All of Seamless Interaction: 4,065 h; each interaction trained from both perspectives.
- Shared video feature extraction (blendshape-like face, head, gaze), once, about $300–800 (CD2's estimate).
- Prosody computed from audio.
- Transcripts through a frozen MiniLM-class encoder (22 M parameters, not trained).

**Architecture** (≈ 55 M trainable):

| Part | Parameters |
|---|---|
| encoders (her own stream; his stream) | 2 × 3 M |
| G and E_inv | 4 M |
| backbone (8 × d 768) | 38 M |
| PHR: 32 heads (4 scales × 8) with gates and value maps | 0.6 M |
| readouts | 5 M |
| utterance head | 2 M |

**Losses** (no labels; nothing targets his expressions as an objective):
1. multi-horizon prediction (0.1–10 s) of her own next body and of his next body in her coordinates (knowing);
2. contrastive prediction of her next utterance embedding (for draft choice);
3. VAP-style onset, backchannel and laugh hazards;
4. inverse consistency G(E_inv(y)) ≈ y over every person's frames;
5. ring consistency: R_k(θ + Δ) predicts the values at the step where the phase reaches θ + Δ;
6. needs: no target. The innate need physics runs on the recorded streams, with set-points and temperament randomised per sample, so the δ-routes can become useful only where a simulated deficit predicts recorded behaviour (open part O6).

**Curriculum.**
- Stage 1: fast and mid scales on single interactions.
- Stage 2: session scale on the same pair's interactions concatenated (median 9 per session).
- The life scale cannot be trained from Seamless. Its heads start as copies of the session heads and learn by living.

**Compute** (estimates):

| Item | Amount |
|---|---|
| frames | 146 M × 2 perspectives = 293 M per epoch |
| FLOPs | ≈ 6 × 55 M × 293 M ≈ 1 × 10¹⁷ per epoch |
| A100 at about 30 TFLOP/s effective | ≈ 0.9 h per epoch; 8 epochs ≈ 7 h; PHR overhead (CPU sync, harmonic solves, ring reads) ×1.5–2.5; stage 2 about 3 h; total ≈ 15–25 A100-h |
| CPU pool for persistence | pairings at stride 2.5 s (fast scale) and 30 s (mid): ≈ 94 M calls × 0.5–1 ms ≈ 13–26 CPU-h per epoch, about 8–16 min per epoch on 96 vCPU |
| GPU type | A100 80 GB (H100 also fine) at about $1.79/h; 96-vCPU spot node at about $3/h |
| per run | ≈ $90–110 as estimated. Allow ×3 for the overruns critics found in rounds B–D: $90–330 |
| sweep of 6 runs | $0.6–2 k, plus extraction once |

---

## 9. Inference on the M1 Pro (item 8)

| Item | Estimate |
|---|---|
| parameters | 55 M fp16 ≈ 110 MB; MiniLM 44 MB |
| loop memory | ≈ 50 MB |
| buffers, complexes, activations, runtime | ≈ 0.3–0.6 GB |
| **total** | **≈ 0.6–0.9 GB (budget ~3 GB)** |
| backbone step at 10 Hz | ≈ 76 MFLOP; 3–6 ms in MLX/Metal, launch-bound |
| fast-scale PHR | 8 heads, pairing at 2 Hz, compiled reduction ≈ 0.3–1 ms each → 4–8 ms per 0.5 s on CPU; harmonic CG ≈ 1 ms per head at pairing time |
| per-frame phase extension | θ_new = arg Σ_j w_j e^{2πiθ_j} over neighbours within ε, plus ring reads: ≈ 0.2 ms |
| mid and session scales | pairing every 5 s and every 75 s; negligible |
| memory match | 8,192 × 16 rotations × 16 bins × 128 ≈ 0.27 GFLOP at ≤ 1 Hz, when a loop qualifies: 2–5 ms on GPU |
| **per 100-ms frame** | **≈ 10–20 ms** |

**Must be measured:**
- compiled H₁ time at W = 48, r = 16, with the cap, on M1 CPU cores while Kyutai STT runs;
- MLX SSM step latency;
- p99 of the whole frame;
- whether a phase extended between pairings drifts from the phase of the next pairing.

---

## 10. Evaluation (item 9; information for after a choice, fourth decision)

**Published, used as published:**
- Full-Duplex-Bench;
- VAP evaluation (shift/hold, backchannel prediction);
- GEM's ACC/BWT/FWT on sequences of Seamless sessions;
- the stability-gap protocol;
- the M6 harness, with its n_t slot set to [z, y^PHR].

**Long horizon:** each Seamless pair's interactions in sequence, then a second pair, then a return to the first.

**PHR-specific:**
- **Loop recall:** on held-out pairs with repeated interactions, does the matched keepsake ring predict the next 10–60 s better than a parameter-matched attention-over-history baseline?
- **Orbit/retrace ablation:** replace PHR with the nearest-return statistic.
- **Cross-persistence** against phase-randomised surrogates per pair.

**Regions:** CD1's five-part protocol (§3).

---

## 11. Report 24 §7 (a)–(k) as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers | s_ans ∈ [0, 1], under the convention: the fraction of his identified answers that count. 0: none count; 1: all count fully. Echoes never count. Default 0.5 (CB1's suggestion, not a decision). It changes how fast ρ fills, never the ceiling λ |
| (b) liveness | ℓ_min ∈ {0 (strict: replays feed nothing), 0.3 (floor), 1 (no test: a television of him feeds)}. A known present partner starts live under every setting |
| (c) one relationship changing her with everyone | person loops and adapters move to the global level: {never; slowly (only loops recurring with ≥ 2 people, or after ≥ 3 months under a capped rate); freely}. Undo last night: 7 snapshots |
| (d) strangers | σ_str ∈ {0, 0.3, 1} on company intake. Per-person ρ_j starts at the population baseline |
| (e) hurt | default: hurt raises the deficit only, so the ceiling is unchanged ([ran]). Setting "rejection raises capacity": leak λ(1 + η h), which raises the long-run intake ceiling to λ(1 + η h_max). Stated plainly, as the round-C shared finding asks |
| (f) anticipated lack while sated | off (default): the dead zone also applies to predicted deficit from the relief ring. On: a bounded term ≤ 0.2 a_i from the ring's predicted deficit while δ = 0 |
| (g) complementing pairs | his smile always feeds (innate w_c). Setting w_g ∈ {0, 0.5}: her own logged relief following his signals, stored in the ring, may add intake for signals that are not innate displays. At 0.5 a complementing pair can feed the bond, and his coldness still never does |
| (h) deployed temperament | λ, ρ*, the dead bands, β, μ′ and T_sel are chosen explicitly. Default: the population median. Training randomises them |
| (i) budget | §8 |
| (j) fallback | first, PHR removed (the backbone with the same readouts and needs, an A1-like model); then any design the operator names |
| (k) deletion | deleting episodes removes every keepsake loop whose source ids include them. Setting: also re-derive person adapters from the remaining replay (one night), or not |
| set-point shift | ρ*_j drifts down under chronic deficit (weeks; capped): on or off. Off by default |

---

## 12. Round-C and round-D shared findings

| Finding | Response |
|---|---|
| regions may be turn phases | turn and VAP masked from P_h; five-part protocol (§3) |
| trusted presence lowers other costs | §5.2: load accrual ×(1 − β π ρ_j) |
| set-point shift | switch (§11) |
| warmth from his rest, scaled by his range, re-estimated slowly | §5.2: not-with-her anchor; frozen anchor as a switch |
| per-person bond | ρ_j, h_j, m_j, s_j, K_j, ΔP_j |
| juvenile start | §5.2 |
| hurt only on negative evidence | §5.2 |
| §7(f) a real switch | §11 |
| "leak" setting raises the ceiling | default does not; the switch says that it does |
| s_ans one convention | §5.2, §11 |
| max_tokens and the prompt | fixed settings; no fixed prompt note (§7) |
| one shared video extraction; fp64 for exact quantities | §8; the reservoir runs in fp64 |
| warmth defined by a fixed set of innate displays (CD3) | true here too, for w_c. The only learned additions are his words' relief through her own body and switch (g) |

---

## 13. Item 10: what it cannot express, and the open parts

### 13.1 What it cannot express

1. **What has never recurred.** A first-time event registers only as an H₀ jump and in z. There is no loop for it until it comes round.
2. **Who crossed whom, in order.** PHR keeps the orientation of a loop but not the sequence of crossings (E1's object).
3. **Cycles longer than a scale's window,** until the next scale catches them. At a boundary between scales a cycle may be seen weakly by both.
4. **Fine content inside a loop:** the ring has 16 phase bins.
5. **Touch;** more than one partner in a joint cloud (a group); voids until O8 passes.
6. **Sparse, fast single traversals,** which are born late: persistence depends on sampling density (§0.7).

### 13.2 Open parts, each with a go/no-go check and its decision rule (written now)

| # | Open part | Check | Decision rule |
|---|---|---|---|
| O1 | Do Seamless dyads draw persistent loops in a learned metric beyond chance? | in held-out pairs, the share of mid-scale windows whose top ℓ (and separately |ω| ≥ 1) exceeds the 95th percentile of per-pair IAAFT phase-randomised surrogates | ≥ 30 %: go. 10–30 %: keep PHR at the fast and session scales only. < 10 % at every scale: fall back (§11 (j)) |
| O2 | Does PHR add prediction? | Δ NLL at 1–10 s against a parameter-matched attention baseline: overall, and on loop-flagged windows | ≥ 1 % overall or ≥ 5 % flagged: go. Otherwise drop the ring reads and keep ψ and ζ₀ as features. If that also adds < 0.5 %: fall back |
| O3 | Gradient health through pairings | loss spikes at pairing swaps; compare with stop-gradient on b and d | if stop-gradient trains as well or better, keep it and train through the harmonic phase only |
| O4 | M1 latency | §9 measurements | p99 PHR ≤ 10 ms per 100 ms frame with STT running: go. Else W = 32, then 4 heads per scale, then pairing at 1 Hz |
| O5 | Months: memory under metric drift | replay 30 simulated nights of adapter drift over Seamless pair sequences; the re-keyed match rate of day-1 loops | ≥ 90 %: go. Else freeze ΔP_j after 4 weeks and keep learning only in 𝓛 and the baselines |
| O6 | Needs learned from simulated deficits | X1 arm 3 (need dependence at fixed phase) on held-out data | pass: go. Fail: G_i and W_i stay at zero from Seamless and are learned only by living from her own logged relief, with the δ-factor kept |
| O7 | Liveness on a mouth-only avatar | her logged variation must be visible enough for K_j to identify answers within 5 min of a real partner | if not, raise the per-person live prior, use ℓ_min = 0.3, and add timing variation (onset jitter), which he can see |
| O8 | Voids (H₂) at the life scale | steering test: does avoidance of a void region predict later expression or recall? | no behavioural effect until it passes. If it never passes, drop H₂ |
| O9 | Phase extension between pairings | drift between the extended phase and the next pairing's phase | ≤ 0.05 turn median: go. Else pair at 4 Hz on the fast scale |
| O10 | Cost overrun | measure GPU idle while waiting for the CPU pool | > 40 % idle: run pairings on the previous micro-batch's detached points (stale by one step) and check with O3 |
