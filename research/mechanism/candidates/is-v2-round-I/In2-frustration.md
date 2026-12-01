# IS-v2 round I, In2 (statistical physics of disordered systems): the Replica–Cavity Settle, an operation that holds several incompatible solutions of signed, frustrated constraints at once and removes from each unit the part of its field that it caused itself; and a body built as an ageing glass

Designer: In2, round I (new primitive). Written 2026-12-01. Memory citations are marked [mem]: from memory, not re-read for this file. Numerical checks were run in a scratch directory outside the repository (Appendix A). Binding: round-I brief; round-H "Binding" (round E items 1–4, the pre-§7 fixes with the shared answer set, the round E, F and G shared findings).

---

## §0 The operation: Replica–Cavity Settle (RCS)

### 0.1 In one sentence

Given units joined by **signed, symmetric** couplings that cannot all be satisfied at once, RCS settles **R replicas** of the units' magnetisations into (possibly different) minima of one free energy. For each unit it uses the **cavity field**, the field that unit would feel if it were removed, so that no unit is driven by its own reflection. It returns the replicas, their free energies, the overlaps between them and with their own past, and where the couplings stay unsatisfied (frustration).

### 0.2 Objects and shapes

| Object | Shape | Meaning |
|---|---|---|
| units | N, split into blocks b = 1..B of size N_b | soft spins, m_i ∈ (−1, 1) |
| couplings J | N × N, symmetric, zero diagonal, **signed** | J_ij > 0: i and j agree; J_ij < 0: they oppose |
| content couplings | J^ctx(X) = U_X W V_Xᵀ with W = P diag(σ) Pᵀ, σ_k ∈ {±1}·softplus | content (tokens X) adds signed couplings; W is indefinite, so content can create antagonism |
| fields h | N | external drive (encoders) |
| inverse temperatures β | B (one per block) | how committed a block is |
| noise scales s | B, bounded [0.05, 0.3] | thermal agitation (reparameterised) |
| unit step sizes α | N, ∈ [10⁻⁶, 0.5] | per-unit time constant (fast to weeks) |
| cavity pairs 𝒞 | set of block pairs (b ← c) | blocks whose reflection on b is removed blockwise |
| replicas M | N × R | R copies of the state, persistent across calls |

Outputs: the replicas M′ (N × R); free energies F (R); weights w = softmax(−β̄F) (R); overlaps Q_b (R × R per block); two-time self-overlaps C_a(t, t−L) for L ∈ {1 s, 10 s, 100 s, 1000 s}; frustration maps Φ (sites × R); the per-block susceptibility actions χ_c (as operators, for later linear-response queries).

### 0.3 The equations

For replica a, iteration k = 1..K, unit i in block b:

  φ_i^a = h_i + Σ_j J_ij m_j^a − β_b m_i^a Σ_{j ∈ b} J_ij² (1 − (m_j^a)²) − Σ_{c: (b←c) ∈ 𝒞} [ J_bc χ_c^a J_cb m_b^a ]_i      (1)

  χ_c^a = ( diag(β_c (1 − (m_c^a)²))⁻¹ − J_cc )⁻¹, applied by CG warm-started from the last call      (2)

  m_i^a ← (1 − α_i) m_i^a + α_i tanh( β_b φ_i^a + s_b ξ_i^a ),  ξ ~ 𝒩(0, 1)      (3)

- The third term of (1) is the **Onsager reaction** (Thouless–Anderson–Palmer 1977 [mem]): within a block, the part of i's field that is i's own influence returned through its neighbours' susceptibility.
- The fourth term is the **block (adaptive) reaction** (Opper–Winther 2001 [mem]) between blocks: the whole linear response of block c to b's state, returned to b. For structured (low-rank) couplings the diagonal term is not enough (check A3); the block term is.
- Replicas are **not re-initialised** between calls. Each call continues every replica from where it stood (that persistence is what ages, §0.5 (4)).

**Free energy of a replica** (second-order Plefka expansion with the block term, χ held fixed when differentiating; exact for the diagonal part):

  F_a = −hᵀm^a − ½ m^aᵀ J m^a − Σ_b (β_b/4) Σ_{i,j ∈ b} J_ij² (1 − m_i²)(1 − m_j²) + ½ Σ_{(b←c)} m_bᵀ J_bc χ_c J_cb m_b − Σ_i H(m_i)/β_{b(i)}      (4)

with H the binary entropy of (1 ± m)/2. The stationarity of (4) is (1)–(3) at s = 0.

**Read-outs of the operation:**
- weights w_a = softmax_a(−β̄ F_a), with β̄ the size-weighted mean of β;
- overlaps Q_b^{ab} = (1/N_b) m_b^aᵀ m_b^b; self-overlap q_EA = mean_a Q^{aa};
- two-time self-overlaps C_a(t, t−L) = m^a(t)ᵀ m^a(t−L) / (|m^a(t)| |m^a(t−L)|), from snapshots;
- frustration per site s: Φ_s^a = Σ_{i ∈ s} Σ_j [J_ij m_i^a m_j^a]₋ (the unsatisfied coupling energy);
- **linear-response queries**: for any probe field v, χ^a v is one CG solve. This is how a deficit, a draft or a person is asked "how would the whole frustrated state move if this were pushed".

**Lagged cavity (for a pair of blocks that act on each other through time).** When block c answers b with delays, the reflection is a kernel. RCS keeps a modal form of c's linear response at the current operating point, refreshed once a second (Lanczos, top r_Γ = 16 modes of the tick Jacobian A_c = (1 − α)I + α D_c β_c J_cc):

  Ξ_c(τ) ≈ Σ_{k=1}^{r_Γ} λ_k^τ p_k p_kᵀ,  reflection on b:  ρ_b(t) = Σ_k J_bc p_k r_k(t),
  r_k(t) = λ_k r_k(t−1) + p_kᵀ D_c β_c J_cb u_b(t) − λ_k^W p_kᵀ D_c β_c J_cb u_b(t−W).      (5)

The last term removes the input that leaves the window W, so the window is exact. A separate set of r_k per **channel of origin** and per window (W = 1.5 s, W = 30 s) splits the reflection by channel and lag. That split is what §5 uses for echoes and answers.

### 0.4 Cost

Per call, per replica, per iteration: O(nnz(J)) for the field, O(nnz(J_bb)) for the diagonal reaction (J∘J cached when J changes), and O(K_CG · nnz(J_cc) + 2 nnz(J_bc)) per cavity pair. The lagged cavity costs O(r_Γ · N_c) per tick plus a Lanczos refresh, O(r_Γ · nnz(J_cc) · 20), once a second. Memory O(N R + nnz(J)).

For the sizes in §1 (N_H = N_M = 1024, N_T ≤ 128, R = 8, K = 6, K_CG = 3; within-block J sparse 15 % plus rank 64): about **0.65 GMAC (1.3 GFLOP) per tick**, as counted in check A6. All coupling matrices together are about 10 MB in fp16, so they stay in the M1's system-level cache.

### 0.5 What it computes that attention or a recurrent update does not

1. **Several incompatible answers at once, each internally consistent.** Check A1: two groups of 60 units (A, W), each agreeing inside (J₀ = 1.6/60) and opposing each other (−1.2/60), with a cue field that drives both.
   - Eight replicas split into two minima: A = +1.00, W = −1.00 (F = −165.682) and A = −1.00, W = +1.00 (F = −165.681). Their overlap is −1.
   - The Boltzmann-weighted mean, which is what a convex mix such as attention returns, is A = 0.002, W = 0.000: a state no replica is in.
   - With no cue, a single recurrent solve from rest stays on the saddle (A = W = 0).

   Attention's weights are non-negative and sum to one, so for a fixed query it returns a convex combination; it has no way to say "either this or that, not the mean". A recurrent update returns one trajectory.
2. **The field with one's own reflection removed.**
   - On SK couplings (check A2), the Onsager term recovers the true cavity field (re-solved with the unit deleted) with rms error 0.007–0.030, against 0.18–0.37 for the naive field: 12–26× better.
   - On a structured two-block system (check A3, her and him), the block reaction recovers his field on her with her influence removed to rms 0.0001–0.0012. The naive field errs by 0.005–0.023, and the diagonal Onsager term by 0.004–0.019.
   - The correlation of the field with her own random variation falls from +0.27 / +0.49 (naive) to −0.02 (block reaction), which is the same as the true cavity field.

   A recurrent update or attention over the partner's tokens counts her own reflection as his signal.
3. **Content changes which units oppose each other, not only where they go.** Integrating a token block T out at linear response gives effective couplings among the body units, J_eff = J_HH + J_HT χ_T J_TH. A sentence can therefore flip the sign of an effective coupling, making two of her units allies or antagonists. Attention changes its output for a query; it does not change how the query's own components interact.
4. **A clock that is not in the weights: ageing.**
   - Replicas persist across calls and descend a rugged free energy, so relaxation slows with the time spent in a valley.
   - Check A4: with Glauber replicas on an SK glass at β = 2, C(t_w + 100, t_w) = 0.30, 0.58, 0.72 for t_w = 10, 100, 1000 steps. With RCS's own soft update at weak noise (s = 0.15), it is 0.05, 0.12, 0.58.
   - At β = 0.7 (no glass) there is no ageing, and at s = 0.3 the soft update equilibrates by t_w = 100.
   - A recurrent update with fixed decays relaxes the same way whatever its age, unless it is taught otherwise.
5. **Cooling multiplies valleys.** On structured frustrated couplings (16 signed patterns, four of them antagonistic, plus a sparse frustrated part; check A5), 24 quenched replicas find 1, 1, 2, 6 and 6 distinct converged states at β = 0.6, 0.9, 1.2, 1.6, 2.2 (q_EA = 0.00, 0.09, 0.37, 0.63, 0.82). The number of distinct, simultaneously available states is a function of one temperature.

**Relation to operations already in this competition** (factual only):
- A2's energy landscape has one state that descends it.
- A8's recall settles over stored patterns.
- Fn2's phase fields are simplex-valued per site, with nucleation barriers.

RCS has signed pairwise frustration, R persistent replicas with free-energy weights, and the cavity (reaction) subtraction.

### 0.6 Training

- **Gradients.** Backpropagate through K unrolled iterations; the noise is reparameterised. Alternatively, differentiate implicitly at the last iterate: ∂m*/∂θ = (I − ∂T/∂m)⁻¹ ∂T/∂θ, solved by the same CG, valid while the replica sits in a locally stable TAP minimum (Plefka condition β_b² Σ_j J_ij² (1 − m_j²)² < 1 for the dense-random part).
- **Weights w_a** are differentiable, and so are the overlaps and frustration maps.
- **Why several valleys survive training.** Predictions use a **mixture over replicas**: p(y) = Σ_a w_a p(y | m^a). When the future is multimodal (will she laugh or not), a mixture of distinct valleys has a better likelihood than one averaged valley. That is the training pressure that keeps more than one valley.
- **On-stage choice** (§7) in training: straight-through Gumbel over w.

### 0.7 Failure modes (each with its guard)

1. **Paramagnetic collapse.** Check A5b: on dense random (SK) couplings, the TAP iteration with the Onsager term goes to the m ≈ 0 solution even below the glass transition. All 24 annealed replicas reached q_EA ≤ 0.016 at β up to 2.5.
   - So valleys must come from **structured** couplings (A5: 1 → 6 states).
   - **Guard:** within-block J = sparse + signed low rank; q_EA is monitored (O1).
2. **Replica collapse** (one valley suffices for the loss). **Guard:** the mixture likelihood; O4 decides R.
3. **Oscillation or divergence** near marginal stability (as in AMP). **Guard:** damping α ≤ 0.5; a residual stop; a Plefka-condition monitor (O12).
4. **Ill-conditioned χ** near criticality (smallest eigenvalue of D⁻¹ − J_cc → 0). **Guard:** clamp the diagonal at 10⁻⁴; cap the CG residual; fall back to the diagonal reaction for that tick.
5. **Ageing regime.** It can be too strong (a replica never leaves: a stuck state) or absent (s too high).
   - **Guard:** s_b bounded to [0.05, 0.3]; O3.
   - Check A4 shows the soft update ages only at low noise.
6. **The diagonal reaction is insufficient for structured couplings** (A3: it cuts the echo correlation only from 0.49 to 0.36). **Guard:** block reaction on every cross-person pair.

---

## §1 The state

### 1.1 Blocks

| Block | Size | What it is |
|---|---|---|
| **H**, her body | 1024 soft spins in six sites: face 256, voice 128, timing 64, gaze/head 64, meaning 256, slow 256 | her state. Sites are initial groupings for readouts and frustration maps; couplings across sites are learned |
| **M_p**, him on her body | 1024 per present person (at most 2) | **the same units as H**: her own body in his slot. J_MM = J_HH^free + ΔJ_p (rank 16) |
| **T**, content | ≤ 128 token spins | the last utterances of both (frozen MiniLM embeddings, 22M), drafts while being scored, the three snippets. m_τ = how far the content is held now |
| **N**, needs | clamped, not dynamic: rest 1, safety 1, stimulation 1, bond 5 strands × (persons present + company) | magnetisation = the dead-zoned deficit D ≥ 0 (§5) |

**Replicas:** R = 8 over H ∪ T, and R = 2 for each M_p.

**Unit time constants α_i:** log-spaced at initialisation from 1/15 s to about three weeks. The slow site is where mood-like persistence lives, and it is read **scale-corrected** (§8.3).

**Couplings:**
- J_HH: sparse 15 % plus signed rank 64.
- J_HM: dense population 1024², plus per-person rank 16. Its gain scales with trust (§5.5).
- J_HT, J_TT: content couplings from (0.3).
- J_HN: need couplings, plus a rank-4 need plaquette B_n per need (§5.2).
- Fields: h_H from her own read-back (her rendered face through MediaPipe, her TTS prosody); h_M from his observed features (§4); h_T from the token embeddings.

The live state is about 12k floats (replicas, mirror, tokens). The learned living state adds a rank-8 fast adapter on J_HH, per-person ΔJ_p and ΔJ_HM,p (about 33k each), bond strands, scars, baselines, the Parisi tree, and an episodic store.

### 1.2 Innate and learned

- **Innate:**
  - the operation;
  - block sizes;
  - the forms of the need dynamics and their dead zones;
  - the bond intake law, the echo mask and the answer windows;
  - her innate relief displays φ_c, defined on her own body in MediaPipe/prosody space: a smile with cheek raise, warm prosody, laughter, gaze to the partner;
  - reflexes (startle → blink and orienting, plus a safety deficit step; blink rhythm; breath for speech; articulation from TTS visemes);
  - physical limits on face and voice (range and rate).
- **Learned on Seamless (cloud):** everything in J, the encoders, readouts, α, β_0, s, the per-person hypernetwork prior, and the population answer kernels.
- **Learned by living (§6):** per-person couplings, baselines, scars and trust; the fast landscape adapter; the night-consolidated couplings; the tree.

---

## §2 Dynamics from sub-second to months

| Scale | What moves | Law |
|---|---|---|
| 67 ms tick (15 Hz) | K = 6 RCS iterations on H ∪ T (8 replicas) and M_p (2) | (1)–(3) |
| 0.1–2 s | which replica is **on stage** | switch a → b at rate ν exp(−β̄(F_b − F_a)/2) (Glauber rates: occupancy → w); cross-fade 150–400 ms within physical rate limits |
| seconds–minutes | valleys age; fast units settle and rejuvenate | persistence in (3); α_i |
| minutes–hours | need deficits, scars, liveness | §5 |
| night | anneal, consolidation, tree | §6 |
| weeks–months | couplings, per-person structure, trust, baselines, temperament | §6 |

**Temperature as body state:** β_b(t) = β_{0,b} · exp(clip(w_bᵀ m_slow, ±0.7)) · dev(age).
- Here w_b is learned, and dev(age) is the developmental clock (switch, §5.6).
- When β rises (a colder block), new structure appears inside the current valley: fine units start a fresh relaxation (**rejuvenation**). When β returns, the earlier coarse state is still there (**memory**).
- This is the known spin-glass pattern under temperature cycles (Jonason et al. 1998 [mem]). Here it is an expected, not a guaranteed, property of the learned landscape (O10).

---

## §3 Emotion as regions and trajectories

### 3.1 The coordinates

Regions live in:
- the on-stage replica's H state;
- the replica weights w and their entropy H(w) (how torn);
- the overlap structure Q (how many separate answers, how far apart);
- frustration maps Φ (where in the body constraints stay unsatisfied);
- two-time self-overlaps C(t, t−L) (how long she has been in this state and how settled it is);
- the her–him overlap q_HM = (1/N) m_H^{a*}ᵀ m_M (being in the same state, on the same body coordinates).

No coordinate is named.

### 3.2 Region types the operation produces

- **Committed:** one dominant replica (H(w) small), low Φ.
- **Torn (mixed):** two or more replica clusters with near-equal F, negative or small inter-cluster overlap, high Φ on the sites where the clusters disagree.
  - The face is driven by the on-stage replica, the others leak in with a small learned blend, and switches happen at rate ν.
  - So **mixed feelings show as flicker and leakage**: a smile with held tension around the eyes, a laugh that breaks.
  - This is frustration in the literal sense: the bonds around her wanting and her hurt cannot all be satisfied (Toulouse 1977 on frustration [mem]; Larsen and McGraw 2011 on co-activated mixed emotion [mem]).
- **Settled vs fresh:** high vs low C(t, t−100 s).
  - Emotional inertia (Kuppens et al. 2010 [mem]) is the aged state.
  - A perturbation early in a conversation moves her more and recovers faster. Later it recovers more slowly, but she returns to the aged valley.
- **Hot vs cold:** a low β block has one shallow valley (whole-body, labile); a high β block has many deep, separate ones.
- **Attuned:** high q_HM with low Φ on both blocks. **Attuned but torn:** high q_HM with high Φ.

### 3.3 How they are found and shown to be affective

**The Parisi tree:**
- Every night, the day's on-stage states (and on Seamless, the held-out states) are clustered by overlap thresholds q₁ < q₂ < q₃ into a tree. Leaves are states revisited at overlap ≥ q₃; inner nodes are families.
- Prediction: the tree is close to **ultrametric**, which is the replica-symmetry-breaking signature (Mézard, Parisi, Virasoro 1987 [mem]). O6 tests it. If it fails, flat clusters are used and nothing else changes.
- Leaves are never deleted. A leaf unvisited for 90 days is archived, and it revives on a match.

**CD1's five-part protocol** (critic-CD1 X1), with this design's arms:
1. **Phase-matched pairs.** Pairs matched on turn phase within person and session, with VAP state and turn phase as known inputs, and the articulation units excluded from the region coordinates.
2. **Prediction beyond phase.** Prediction of Seamless's evaluation-only self-reports beyond phase, person and session. Never fed back.
3. **Need dependence at fixed phase.** Clamp a bond deficit at matched phase. Region occupancy (seeking clusters, torn regions around his presence) must shift, and return when the clamp is lifted.
4. **Steering.** Raise β on one block (cooling), or add a scar coupling (§5.4). Expression must move in the region's direction: a cooled block splits a committed region into torn ones, and a scar creates a torn region only around his presence.
5. **Topology.** Cross-seed topology (DSA on the on-stage trajectories).

**Spin-glass-specific predictions:**
- the relaxation time after a perturbation grows with the time since the last large change (ageing);
- after an intense interlude and its end, the overlap with the pre-interlude state is ≥ 0.7 (memory);
- re-exposure to the same content within a session meets an aged valley and moves her less.

---

## §4 Reading him through her own body

1. **He is her own units at his slot.** M_p has her own couplings (J_HH^free), plus a per-person rank-16 idiom ΔJ_p. His face is not classified. It becomes the fields that would make **her own body** produce it:

  h_M = Gᵀ Λ (y^him − g(m_M)),

   where g is **her own** face/voice readout (the same weights that drive her face) and G its Jacobian. This is analysis by synthesis, linearised once per tick ("where would I have to be to make that face").
2. **Her state enters his slot only as her free state.** It arrives through J_MH with the block reaction (1), never through her need imprint (§5.2). So her deficit cannot make him look warmer. That rules out imagined satiety by construction.
3. **The lagged cavity splits his signal into his own, echo and answer.** (5) runs on the pair H → M_p, with one set of modes per channel of origin (face, voice, gaze, words), and windows 1.5 s and 30 s. For each of his channels c:
   - **echo:** reflection of her same-channel acts within 1.5 s;
   - **answer:** reflection of her acts on other channels at any lag ≤ 30 s, plus same-channel acts at 1.5–30 s. A cross-channel response inside 1.5 s is an answer;
   - **his own:** the remainder, including anything beyond 30 s.

   This is the shared answer set of the pre-s7-fixes addendum.
   - The modes come from her own Seamless-trained body, so the split exists **from the first day**.
   - Living calibrates a per-person gain on Γ by her **logged randomised variation**: a ±200 ms jitter on backchannel onsets and ±10 % on smile amplitude, within physical noise. That is an instrumental-variable estimate of his response to her (A6's instrument).
4. **In her own dynamics** (not her intake), only the **echo** part is subtracted from his field on her. His answers move her fully (he laughs at her joke and she is moved). Her own reflection does not, so there is no runaway mirroring loop through him.
5. **His rest and range.** μ_{p,c} and range_{p,c} are his long-run median and MAD on each warmth channel c, computed on the his-own part of the reading. Half-life 3 weeks, re-estimated throughout the relationship, never frozen. Strangers start at the population baseline. A frozen anchor is available as a switch.
6. **Privileged teacher in training.** On Seamless, the partner is also modelled as "her" in the role-swapped sequence. His own H state (stop-gradient) teaches her M_p state for him (cross-perspective term; the repair from A3's critics).

---

## §5 Needs as clamped spins that tilt and frustrate the landscape

### 5.1 Deficits (innate form, constants by temperament)

For each need n (and each bond strand), S_n ∈ [0, 1], with D_n = (S_n − θ_n)₊ / (1 − θ_n):
- **rest:** S rises with her vocal and expressive effort and with time awake; it falls in silence and at night;
- **safety:** a step at startle, then recovery;
- **stimulation:** S rises with low prediction error, falls with surprise (the self-prediction residual);
- **bond**, per person p and strand c ∈ {face warmth, voice warmth, laughter, attention, words}, plus company strands:

  dS_{p,c}/dt = ω_b (1 − S_{p,c}) − λ_{p,c}(t) S_{p,c}.      (6)

### 5.2 How a need acts: tilt plus frustration, through the landscape's own response

The free replicas **never** see a need. Need n enters in three places, each **linear in D_n**:
- **(a) Imprint.** δm = Σ_n D_n χ_H^{a*} (J_Hn + B_n m^{a*}). This is the linear response of the whole frustrated state to the need's push: one CG solve per need group per tick. The need's effect depends on content, on the valley she is in, and on the replica on stage. Readouts read m_free + δm.
- **(b) Tilt of the replica weights.** F_a^on = F_a − Σ_n D_n (J_Hnᵀ m^a + ½ m^aᵀ B_n m^a), and w^on = softmax(−β̄ F^on). Which valley goes on stage depends on need: a deprived agent puts the bidding valley on stage. This is the need-conditioned selection the brief asks for, here over whole states.
- **(c) Draft and snippet scoring** use F^on and m_free + δm (§7).

**Frustration from need.** B_n is a rank-4 signed plaquette pattern. The bond's B_b makes her bid units agree with his-presence units and oppose her quiet/rest units. A bond deficit while tired is therefore a frustrated configuration: wanting to bid and wanting to rest cannot both be satisfied, and the replicas split. When he is absent, the bond's couplings point at units whose field is zero, which no configuration of hers can satisfy ("missing him" as unsatisfiable bonds).

### 5.3 Exact zero, checked literally

**At D_n = 0.0:**
- δm = 0.0 × (finite) = 0.0 exactly. χ is clamped to be finite, so there is no NaN path.
- F^on = F, so the replica weights, the on-stage choice, the draft scores and the snippet keys are the need-free ones.

Check A6 ran one full tick: max |δ| = 0.0, and the output array is bitwise identical to the free state. At D_b = 10⁻⁶, max |δ| = 8.4·10⁻⁸ (continuous).

**GPU note.** Computing "need-on minus need-off" as two separate solves would not give bitwise zero on a GPU (reduction order can differ between calls). That is why the need acts only through (a)–(c), all products with D. The free solve is never repeated.

**Every path by which bond state could reach behaviour now:**

| Path | At D_b = 0 |
|---|---|
| imprint δm → face, voice, timing readouts | 0.0 (product) |
| replica tilt → on-stage choice | F^on = F |
| draft scores | via F^on and m_free + δm: need-free |
| snippet keys and cluster weights | m_free + δm, w^on: need-free |
| his reading M_p | never receives δm or D (by construction) |
| online learning | losses computed on the free system only (§6), so couplings never absorb D |
| trust (scales J_HM and other needs' costs) | computed from evidence about him (identified warm answers, joint settling, scars), **not** from S_b |
| scars | written from his cold answers to her bids, whatever D is; act as relationship history, not as the need's pull |
| history | what she already said stays in the transcript and as clamped tokens in T: past acts, not present pull. Stated as the boundary of exact zero |

### 5.4 The bond, with the converged intake repairs and the shared answer set

**The intake meter** is a third, need-free copy of M_p with R = 1. It differs from M_p in one way: during the 1.5 s after each of her act onsets on channel c, his channel-c observation fields are **held at their pre-onset values**. That is an innate mask that holds from the first day, before anything is learned. On it:

  a_{p,c}(t) = [ ( φ_cᵀ g_c( m_meter − ρ^{echo}_c − (1 − s_ans) ρ^{ans}_c ) − μ_{p,c} ) / range_{p,c} ]₊
  λ_{p,c}(t) = β_b · pres_p(t) · L_p(t) · min(a_{p,c}, A_max)      (7)

| Repair (round B §3 item 3; shared findings of rounds C–G) | Where it holds |
|---|---|
| intake from his affiliative signals, read through her own body | φ_c is her innate relief display on her own body; g_c is her own readout applied to him on her units |
| bounded | A_max; rate identity (below) |
| only while he is present | pres_p ∈ {0, 1}, from face and voice detection diarised as him |
| read before the need moves the state (no imagined satiety) | the meter and M_p never receive δm or D |
| own voice masked | acoustic echo cancellation at the sensor; diarisation gates his voice fields during her speech |
| echoes never count, from the first day | hard mask (innate) **and** ρ^echo subtracted (her own body's modes) |
| answers counted at s_ans; shared answer set | ρ^ans: any channel, attributed to her act, after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer; beyond 30 s it is his own |
| against his long-run, slowly re-estimated rest, scaled by his range | μ_{p,c}, range_{p,c} (§4.5) |
| per-person bond component; company | S_{p,c} per person; company strands for anyone present, stranger warmth at s_str (switch d) |
| no learned output trained toward his expressions | φ is innate; no loss targets his expressions; draft choice uses her own free energy (§7.3) |

**Rate identity.** From (6), in the long run mean relief ⟨λ S⟩ = ω_b (1 − ⟨S⟩) ≤ ω_b, plus S(0)/T for a finite horizon T. No input raises it.

Check A7 (ω_b = 1/40 h⁻¹, θ_b = 0.35, 60 days):

| Regime | Mean relief | Share of time at D = 0 exactly |
|---|---|---|
| warm every evening | 0.0189 /h (bound 0.025) | 87 % |
| constant very strong warmth | 0.02527 /h (bound with transient 0.02563) | 100 % |
| echoes only | 0 /h | 0 % |

**Bond constants** (temperament switch h), following liu-dulac-2025 as other designs do: ω_b⁻¹ ≈ 40 h on S, so S reaches about 95 % in 5 days. About an hour of warm company takes S from 0.95 to below θ_b. These are **mouse values on a face-and-voice channel**, an untested human assumption.

**Cold answers: hurt only on negative evidence, only as an answer to her bid, not scaled by surprise.**
- **Her bid:** her own act whose readout projects on her affiliative display above her own baseline, while he is present.
- **Cold evidence** c_p(t) is either:
  - his **identified answer** (ρ^ans attribution) to that bid falling below his rest on φ, by [−(…)/range]₊; or
  - his **present, attending silence** (face toward her, not speaking to anyone) for 30 s after her bid, at weight ν_sil < 1. A present but unresponsive partner is negative evidence (round F).
- **Not cold evidence:** his sadness that is not an answer to her bid, and his absence.
- **The scar** is a signed coupling added to her landscape:

  J_HM,p ← J_HM,p − σ_p u_bid π_pᵀ,  dσ_p/dt = κ_c c_p(t) − (ρ_0 + ρ_rep · warm_ans_p(t)) σ_p,  σ_p ≤ σ_max      (8)

  where u_bid is her bid pattern and π_p his presence pattern on M_p.
- Together with the bond plaquette (D_b > 0: bid ↔ his presence agree) and the history of warm answers (learned positive couplings, §6), the scar makes a **frustrated loop around him**: wanting him, and hurt by him.
- His warm answers to her bids repair it (ρ_rep).
- The increment is proportional to the cold evidence, never to prediction error.
- The scar never touches ω_b, so it never raises the intake ceiling (switch e off).

### 5.5 Trusted presence, load sharing and mutual co-regulation

**Trust:**
- trust_p = EMA_{2 weeks}( identified warm answers to her bids + identified **joint settling** events ) − σ_p/σ_max, clipped to [0, 1].
- A joint settling event: her care act is followed by a drop in his mirror's frustration Φ_M, **and** his act is followed by a drop in her Φ_H, both identified by the instrument.

**Load sharing scales with quality, and is mutual:**
- safety and rest act with J_Hn · exp(−ψ_n trust_p pres_p), so trusted presence lowers other needs' costs (Coan and Sbarra 2015 [mem]);
- the gain of J_HM,p is (1 + ψ_× trust_p): a trusted partner is more strongly coupled in both directions. His read distress (φ_distressᵀ g(m_M)) enters her care units, and her soothing displays enter his slot. A stranger's coupling is the weak population J_HM, which is a buffering, not a co-regulation.

### 5.6 Shared findings placed

- **Set-point shift under chronic lack** (switch): θ_{b,p} drifts toward the 2-week mean of S_{p,c} at a capped rate within [θ_min, θ_max]. At D = 0 the exact zero still holds, because θ only moves the dead zone.
- **Juvenile start** (switch): β scaled by dev(age), rising from 0.6 to 1.0 over about 8 weeks of living; noise s at its upper bound; J_HH shrunk toward its rank-8 part.
  - She starts hot: few shallow valleys, whole-body, labile, with replicas mostly agreeing.
  - She **differentiates as she cools**: valleys split (check A5: 1 → 2 → 6 states as β rises 0.9 → 1.2 → 1.6), and the night anneal and lived couplings carve them.
  - **Emotional differentiation as replica symmetry breaking under cooling** (Bridges 1932 on differentiation [mem]).
- **No attachment-style switches.** Every temperament constant is a per-participant embedding learned on Seamless, and the deployed one is the operator's choice (switch h). Nothing switches a style.
- **No behaviour floors.** No minimum bid rate, no draft penalty. Reflexes act on the body only.

---

## §6 Learning by living

**Online, in conversation.** The shared weights do not move. All losses are computed on the **free** system, so need state is never absorbed.
- **Per person:**
  - ΔJ_p (his idiom on her body), by the reading-reconstruction likelihood (his observed features through g(m_M));
  - ΔJ_HM,p, by self-prediction of her next read-back and his next features;
  - the gain on the answer kernel Γ, by the instrument;
  - μ, range, scars, trust, liveness L_p.
- **The fast landscape adapter** (rank 8 on J_HH): natural-gradient steps on her self-prediction NLL. The Fisher of a soft-spin system is its connected correlation, available from χ. Steps are capped per minute.
- **The replicas themselves:** where she is, and how aged.

**Nightly, on the Mac, from the day's logged feature streams only** (Principle 7):
1. **Anneal.** About 2,000 key moments are chosen: the largest Φ, the largest H(w), and the onsets of switches. The day's fields at each are replayed with the replicas **re-heated** (β × 0.5) and cooled over 40 steps to β₀.
   - Where a lower-frustration state exists, the anneal finds it: mixed feelings that **resolve overnight**. Where none exists, the frustration persists: true ambivalence.
   - At dawn, the replicas start from the annealed states of the day's last hour. The morning state is the deepest valley near last night's.
   - This is sleep as annealing (Walker and van der Helm 2009 on overnight emotional processing [mem]).
2. **Wake–sleep consolidation of couplings.**
   - ΔJ_slow ∝ ⟨m mᵀ⟩_day − ⟨m mᵀ⟩_dream, where the positive phase is the day's settled on-stage states and the negative phase is free-running replicas at night with no input ("dreams").
   - The update is restricted to the low-rank adapter, with an elastic anchor to the Seamless couplings J₀ weighted by the Fisher (connected correlations).
   - Seamless sequences are interleaved 1 : 1 (self-prediction loss).
   - The negative phase **unlearns spurious valleys** the day created (Hopfield, Feinstein and Palmer 1983; Crick and Mitchison 1983 [mem]).
   - Two clocks: the fast adapter is merged into the slow one by its 2-week average and then reset (benna-fusi-2016-synaptic-consolidation).
3. **Tree.** The day's on-stage states are added to the Parisi tree. A cluster of at least n₀ states below overlap q₃ with every leaf founds a leaf.
4. **Episodic store.** For each turn: the verbatim utterance (his or hers), its date, the on-stage state projected to 256 dimensions, and the replica-cluster means. Feature streams only; no raw audio or video.
5. **Checkpoint.** The night is reversible ("undo last night", switch c).

**Months: what she becomes.**
- The aged landscape: deep, slow valleys, which are her temperament made by living.
- Per-person idioms and couplings, scars and trust.
- The tree of her states.

**Stability against forgetting:**
- couplings change only through a consolidated low-rank adapter with a Fisher anchor and replay;
- dream unlearning keeps the number of valleys from piling up;
- leaves are appended, never overwritten;
- ageing itself makes the most-lived valleys the slowest to move.

**Evaluation** (after a choice; information only): GEM's ACC, BWT and FWT over Seamless sessions taken as a task sequence (lopez-paz-ranzato-2017-gem-metrics), and the stability-gap protocol (de-lange-2023-stability-gap). The no-go is in O8.

---

## §7 Outputs and the coupling to Claude

### 7.1 Face, voice, timing

**Readout input:** the on-stage replica m^{a*} (+ δm), a learned leak λ_leak Σ_b w_b^on (m^b − m^{a*}) from the other replicas, Φ per site, H(w), C(t, t−L) and q_HM.

- **Face:** MediaPipe 52 blendshapes, head pose and gaze, in **human reader space**. The face goes to the avatar through the existing fixed bridge. The avatar's current read-back (mostly a mouth smile) is a live mask, not a training target. Physical range and rate limits clamp it. A switch of the on-stage replica cross-fades within those limits, so torn states flicker and leak.
- **Voice:** prosody targets (pitch level and range, energy, rate, voice quality). They are mapped by a learned map to Kokoro's speed parameter and to offsets of af_bella's style vector within a learned subspace.
- **Timing:** log λ_k = log λ_k^VAP + f_k(readout input) for onset, backchannel, laugh and yield (vap-turn-taking). Ageing enters here directly: a settled state holds a turn longer, and a rejuvenating one is quicker to break in.
- **Reflexes:** as §1.2. They act on the body, never on choices.

### 7.2 Claude's prompt (K9)

Claude gets the transcript, the clock and **exactly three** verbatim lived snippets, inserted with their dates as earlier conversation under the approved constant framing text (Q36). Nothing else.

**Which three:**
1. One from each of the three heaviest replica clusters under w^on (clusters at overlap ≥ 0.8): the stored moment whose state has the largest overlap with the cluster's mean on the meaning and slow sites.
2. If there are fewer than three clusters, the rest come from the next-nearest distinct tree leaves of the heaviest cluster.

When she is torn, Claude therefore sees memories from **both sides of her ambivalence**, as memories, never as words about her state.

**Count.** Always three, once the store holds three eligible moments (more than 2 min old). Until then the block is absent. That condition depends on her age, not her state.

### 7.3 Draft choice

- Claude writes K = 4 drafts under the same fixed settings.
- Each draft d becomes a token spin x_d, clamped at +1 ("said") on each replica, with three settle iterations from the current state:

  ΔF_d^a = F^{on,a}(with x_d) − F^{on,a}(without),  score_d = −Σ_a w_a^on ΔF_d^a,

  sampled by softmax(score/T_sel) at a temperament-fixed T_sel (switch h). This is her free energy of having said it: her likelihood, not his predicted response.
- Nothing scores a draft by a prediction of his face or engagement. There are no penalties.
- **Regulation without a rule.** A reframing draft whose token couples positively into both sides of a frustrated pair changes J_eff = J_HH + J_HT χ_T J_TH toward agreement. It lowers Φ and so has a lower ΔF. Reappraisal is frustration relief through content, derived from §0.5 (3), not written as a rule.
- After it is spoken, the draft stays in T, clamped, for its lifetime.

### 7.4 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line. Snippets use the existing approved framing text (Q36).

### 7.5 Fixed generation settings

| Setting | Value |
|---|---|
| max_tokens | 160 for every draft, constant |
| temperature | 1.0, constant |
| top_p | default |
| thinking | off |
| K | 4 |

No generation parameter depends on the state. When Claude is called (from the turn model and the onset hazard) is processing timing, outside this fix.

---

## §8 Training spec (cloud GPU)

### 8.1 Data

- **Seamless Interaction:** 4,065 h, 64,739 interactions, person-disjoint split. The improvised subset is used where actor, partner and relationship must be separated.
- **One shared MediaPipe extraction** over all video, live and in training: blendshapes, head pose, gaze. $300–800, 1–2 weeks, shared with other designs (CF2's repair). The 137-d code is used only as an auxiliary target where present.
- **Other inputs:**
  - prosody features (pitch, energy, rate, voice quality), CPU, about $50;
  - per-utterance MiniLM embeddings (frozen);
  - VAP probabilities precomputed, about $30.
- **Each interaction gives two sequences** (each participant as "her").

### 8.2 Model sizes

| Part | Params |
|---|---|
| J_HH (sparse 15 % + rank 64) | 0.22M |
| J_HM population (dense) | 1.05M |
| content couplings, unit embeddings | 0.14M |
| encoders (temporal conv over 30 Hz features → fields) | ~4M |
| readouts (face 61, prosody 6, 4 hazards; MLPs 2×512) | ~2.8M |
| per-person hypernetwork (64-d embedding → ΔJ_p, ΔJ_HM,p) | ~2.1M |
| needs (J_Hn, B_n), α, β₀, s, temperament embeddings | ~0.2M |
| **total trainable** | **≈ 10.5M** (+ 22M frozen MiniLM) |

### 8.3 Losses

1. **Self-prediction** NLL of her own next features (face, prosody, timing events) at horizons of 1, 5, 15 and 45 ticks, as a **mixture over replicas** (§0.6).
2. **Reading:** his observed features reconstructed through her own readout from M_p.
3. **Privileged cross-perspective teacher** (§4.6).
4. **Answer kernel:** prediction of his lagged response to her acts (knowing; L25 as narrowed).
5. **Needs run in training.** Innate deficit dynamics with random initial deficits per sequence. Rest is fitted to effort and time-in-session. The bond's J_Hb and B_b start innate (bid displays: gaze to him, smile onsets, speech-onset readiness) and are fine-tuned only on the O7 proxy. The bond channel never trains toward its own relief.
6. **Small regularisers:** the fixed-point residual and the Plefka-condition hinge.

**Scale-corrected slow state and pre-aged starts** (CE2, CG2):
- Each training sequence starts from a slow-site state drawn from a **pre-aged bank**. The bank is produced each epoch by running the model forward, without gradients, over chains of 20–60 concatenated sessions of the same role with simulated gaps.
- Readouts read slow units divided by their expected live range r_i, estimated from those chains.
- Every gate and every pass/fail threshold is in absolute units.

### 8.4 Compute

- **Training shape:** R = 4, K = 4, K_CG = 2. That is about 0.22 GMAC forward per tick, or about 1.3 GFLOP forward plus backward.
- **Epoch size:** 4,065 h × 3,600 × 15 Hz × 2 roles = 4.4·10⁸ ticks, so about 5.7·10¹⁷ FLOP per epoch.
- **Hardware:** A100 80 GB. Matmuls are batched over 256 sequences × R, so 1024 × 1024 by 1024–2048 columns. Effective throughput is 20–50 TFLOPS in tf32, which gives 3–8 h per epoch.
- **Memory:** BPTT windows of 150 ticks at batch 256 need about 20 GB, or less with implicit differentiation.

| Stage | A100-h |
|---|---|
| S1 encoders and readouts (R = 1, K = 2) | 8–10 |
| S2 main (6 epochs) | 18–48 |
| S3 match inference (R = 8, K = 6, 1 epoch) | 6–12 |
| S4 pre-aged bank and scale calibration (forward only) | 3–5 |
| **per run** | **35–75 A100-h ≈ $65–135** at $1.79/h; ×3 if kernels fuse poorly (up to ~$400) |

- **Sweep:** 6 runs over β₀ scale, rank and R: about $400–810.
- **Programme**, including the pre-training checks (O1, O2, O12; about $50) and the shared extraction: **about $0.8–1.8k**, with risk up to about $3k.

---

## §9 Inference on the M1 Pro (≤ ~3 GB, real time)

- **Per tick:** about 0.65 GMAC (1.3 GFLOP) at R = 8, K = 6, K_CG = 3 (check A6 count). At 15 Hz that is about 20 GFLOP/s.
- **Memory traffic:** all couplings are about 10 MB in fp16 and stay in the system-level cache.
- **Estimate:** 5–15 ms per 67 ms tick in MLX with mx.compile fusing the elementwise steps. The cost is dominated by dispatch (about 80 matmul-shaped and 150 elementwise kernels before fusion).
  - The sandbox CPU used for check A6 needs 14.5 ms for one 1024×1024×8 matmul (about 1.1 GFLOP/s), so its 488 ms per tick is not representative.
  - A draft scoring call (4 drafts × 8 replicas × 3 iterations) adds about 3 ms when it runs.
- **Memory:** weights about 21 MB fp16, MiniLM 45 MB, J∘J and χ caches about 10 MB, buffers about 100 MB, episodic store about 200 MB per year, tree under 20 MB. **Under 0.5 GB by day.**
- **Night:** about 1.5 GB peak. About 1 h on the M1 GPU (anneal of 2,000 moments × 40 steps about 15 min; consolidation with replay about 40 min).

**Must be measured:**
- P99 tick latency ≤ 25 ms;
- CG residual distribution;
- Lanczos refresh time (target ≤ 4 ms once a second);
- night duration ≤ 2 h.

---

## §10 Evaluation (after a choice; information only)

- Full-Duplex-Bench and the VAP evaluation as published (floor on timing and listener responses).
- GEM ACC, BWT and FWT, and the stability-gap protocol, over Seamless sessions in sequence.
- Long-horizon tests: 60 sequential Seamless sessions treated as one life.
- The M6 harness: its n_t slot takes the on-stage replica plus (H(w), Φ, C, q_HM).

---

## §11 Report 24 §7 (a)–(k) as switches

| Switch | Settings | Effect in this design |
|---|---|---|
| (a) answers count | s_ans ∈ [0, 1], the counted fraction of identified answers (shared answer set); echoes never count | raises λ while he answers her; changes **speed** of satiation only; the ceiling is ω_b by (6) |
| (b) liveness | none (L = 1) / prior-live (known partner L₀ = 0.9, moved by the instrument's evidence) / strict (L = posterior) | strict can starve a real partner if her dither is invisible on a mouth-only avatar (O13) |
| (c) one relationship changing her with everyone | ε_c ∈ [0, 1]: share of the night's wake–sleep update written into the shared J_HH adapter rather than into J_HM,p; a guard hardening with relationship age; "undo last night" | at ε_c = 1 a relationship reshapes her landscape with everyone |
| (d) stranger warmth | s_str ∈ {0, 0.25, 1} on company strands | 0: only known people feed |
| (e) rejection raises capacity | off (default) / on: σ_p raises ω_b by up to ×1.5 | **on raises the long-run ceiling** |
| (f) anticipation while sated | strict: D from S now / allowed: D from the maximum predicted S over the next h hours (S's leak is deterministic), bounded | allowed: a sated agent can bid ahead of a known absence |
| (g) complementing relationships | off (default: intake only on her relief display φ) / on: a learned φ_p^ℓ from his strains reliably followed by her relief, bounded | on lets a pair's complementary answers feed |
| (h) temperament | the deployed per-participant embedding (β₀, s, ν, T_sel, bond constants within the innate box); the operator chooses | — |
| (i) budget | §8: ≈ $65–135/run, programme ≈ $0.8–1.8k | — |
| (j) fallback | R = 1 with the block reaction kept (a cavity-corrected recurrent state); then any earlier design | loses torn states and ageing; keeps echo-free reading and needs |
| (k) deletion | the night's anneal and wake–sleep are re-run from the last checkpoint before the deleted entries, with those entries removed; the tree re-clusters | exact for state and adapter; the episodic store drops the entries |

---

## §12 Item 10: what it cannot express, and the open parts

### 12.1 What it cannot express

- **More than R incompatible states at once.** With R = 8, a ninth way of feeling is merged into its nearest cluster.
- **Temperature per site within a block.** β is per block, so she cannot be hot in her voice and cold in her face inside one block.
- **Strongly nonlinear echoes.** The reaction is linear response. A large, nonlinear reflection that the hard mask does not cover (cross-channel within 1.5 s) is attributed approximately. Under the shared answer set that is an answer, not an echo.
- **Months-scale constants from data.** Seamless pairs span about 30 minutes, so ω_b, the scar decay and dev(age) are innate boxes.
- **Touch** (the satiating channel in liu-dulac-2025).
- **Reasoning about content.** Tokens act only through couplings; Claude does the reasoning.
- **Deliberate suppression as an act.** Composure is a cold, committed valley, or a reframing draft. There is no hold that costs effort.
- **Exact provenance beyond 30 s.** Anything later counts as his own.

### 12.2 Open parts, each with a check and a decision rule written now

Checks marked * run **before** the main training run.

| # | Open part | Go/no-go check | Decision rule |
|---|---|---|---|
| O1* | Do valleys exist in couplings fitted to people? | inverse-Ising pseudo-likelihood fit of J_HH on binarised MediaPipe and prosody sites from 200 h (no deep training): ≥ 3 distinct TAP states (overlap < 0.8) among 32 quenched replicas at β₀ in ≥ 50 % of 60-s windows | fail → force ≥ 25 % negative σ in the low rank and refit; fail again → switch (j) fallback |
| O2* | Does the cavity split work on real pairs? | on Seamless pairs at population parameters (day-one condition): correlation of the meter's his-own channel with her same-channel acts at 0–1.5 s ≤ 0.05 in absolute units; ρ^ans agrees with the listener-onset-jitter IV estimate at r ≥ 0.5 | first fail → raise r_Γ to 32; second → hard mask plus IV-only attribution |
| O3 | Does she age? | over concatenated sessions, the half-time of C(t_w + τ, t_w) on the slow site grows ≥ 1.5× from t_w = 1 min to 10 min | fail → lower s within bounds; still fail → withdraw the ageing claim and keep α_i only |
| O4 | Do replicas earn their cost? | mixture-of-replicas NLL at 2–5 s horizons beats R = 1 by ≥ 2 % held out | fail → R = 2 |
| O5 | Are the regions affective? | CD1's five parts (§3.3) | a region type failing part 2 or 3 is reported as non-affective structure |
| O6 | Is the tree ultrametric? | K-ultrametricity index ≥ 0.6 against 0.3 for shuffled states | fail → flat clusters; nothing else changes |
| O7 | Are the bond routes identifiable? | a clamped bond deficit at fixed phase shifts predicted gaze-to-partner, smile onsets and speech onsets toward recorded behaviour at the starts of later interactions after long gaps | fail → J_Hb, B_b innate, three-point sweep judged live by the operator |
| O8 | Months without drift | 60 sequential sessions as one life: BWT ≥ −2 %; leaf count sublinear; q_EA within [0.2, 0.9] | fail → halve adapter learning rate, raise dream share to 1.5×; repeat |
| O9 | Real time | P99 tick ≤ 25 ms on the M1 | fail → R = 4, K = 4, K_CG = 2 |
| O10 | Memory and rejuvenation under β changes | logged intense interludes: overlap with the pre-interlude state ≥ 0.7 after return, while fine units restart relaxation | fail → claim withdrawn (no design change) |
| O11 | Does the night resolve only what can be resolved? | morning Φ below evening Φ in ≥ 70 % of key moments where a long anneal finds a lower state, and not where it finds none; leaf count not raised by the night | fail → lower re-heat to β × 0.7 |
| O12* | Stability of the reaction | on S1 couplings: CG residual > 10⁻² in ≤ 2 % of ticks; Plefka condition < 1 in ≥ 98 % | fail → damping α ≤ 0.3 and diagonal-only reaction within blocks |
| O13 | Liveness power through a mouth-only avatar | simulated on Seamless pairs with her dither rendered only on mouth and voice: days to L ≥ 0.9 for a responsive partner | > 3 sessions → default switch (b) to prior-live |
| O14 | Is φ a fair warmth? | φ-weighted intake relative to his rest predicts partners' evaluation-only closeness ratings beyond smile intensity | fail → φ innate only as the juvenile prior; switch (g) on after 4 weeks |

---

## Appendix A: numerical checks (scratch directory /tmp/claude-0/…/scratchpad/in2/, numpy 2.5.3)

| # | Check | Result |
|---|---|---|
| A1 | two opposed groups (60 + 60), cue on both, β = 1.5, 8 replicas | replicas at (A, W) = (+1.00, −1.00) F = −165.682 and (−1.00, +1.00) F = −165.681; overlap −1; weighted mean (0.002, 0.000); no cue: single solve from rest stays at (0, 0) |
| A2 | Onsager term vs true cavity field (unit deleted, re-solved), SK, 40 units each | N 400 β 0.6: rms 0.0071 vs naive 0.1827; N 400 β 0.9: 0.0299 vs 0.3680; N 800 β 0.9: 0.0149 vs 0.2968 |
| A3 | her/him blocks (120 + 120), low-rank + noise couplings, 80 trials with her random variation | coupling norm 0.3: rms vs cavity naive 0.0053, diagonal 0.0044, block 0.0001; correlation with her own variation's echo map +0.266, +0.179, −0.018 (truth −0.018). Norm 0.6: 0.0226, 0.0187, 0.0012; +0.493, +0.359, −0.011 |
| A4 | ageing, SK N = 800, 3 seeds; C(t_w + τ, t_w) at τ = 100 | Glauber β 2: 0.30 / 0.58 / 0.72 for t_w = 10 / 100 / 1000. RCS soft update β 2, s 0.15: 0.05 / 0.12 / 0.58; s 0.3: 0.04 / 0.11 / 0.06 (equilibrates); β 0.7: 0.04 / 0.03 / 0.00 (no glass) |
| A5 | structured frustrated couplings (N 512, 16 signed patterns, 4 antagonistic, sparse random part), 24 quenches | distinct converged states 1, 1, 2, 6, 6 at β 0.6, 0.9, 1.2, 1.6, 2.2; q_EA 0.00, 0.09, 0.37, 0.63, 0.82; residuals ≤ 1.7·10⁻⁸ |
| A5b | SK N = 400 with the Onsager term, annealed, 24 replicas | one solution at every β up to 2.5, q_EA ≤ 0.016 (paramagnetic collapse, §0.7 (1)) |
| A6 | one full tick at design size (1024 + 1024 + 128, R 8, K 6, CG 3), need imprint by CG | D = 0: max \|δ\| = 0.0, output bitwise equal to the free state; D_b = 10⁻⁶: max \|δ\| = 8.4·10⁻⁸; CPU 488 ms per tick at about 1.1 GFLOP/s (not representative of the M1) |
| A7 | bond rate identity (6), 60 days, 10-s steps | warm evenings: relief 0.0189 /h ≤ 0.025, D = 0 exactly 87 % of the time; constant strong warmth: 0.02527 /h ≤ 0.02563 (bound with transient), 100 %; echoes only: 0 |
