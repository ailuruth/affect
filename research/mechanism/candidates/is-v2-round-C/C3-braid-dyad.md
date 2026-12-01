# C3: The Braided Dyad. Soft-Crossing Holonomy as the core operation (IS-v2 round C, new primitive, field: knot and braid theory)

Designer C3, written 2026-12-01. Binding inputs: round-C 00-brief.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md (as annotated); round-A 00-designer-brief.md with Addendum 2 and 00-primitive-addendum.md; round-B 00-brief.md §3 item 3 (converged repairs); report.md, Report 24 §7 (open questions, exposed as switches in §10.2, not decided).

Citation marks: "[mem]" means cited from memory and not checked in the original this session. "[checked]" means verified numerically in this session with a throwaway script (numpy/scipy, not in the repo). The numbers are quoted where they matter.

---

## §0 The operation: Soft-Crossing Holonomy (SCH)

### 0.1 The idea from the field

Take n points moving in the complex plane. Draw time going upwards, and their paths form a braid. Two facts from braid theory make this useful as an operation:

1. **Homotopy invariance.** A *flat* connection on the configuration space of n distinct points in ℂ has a parallel transport that depends only on the braid class of the path, not on its details. Any wiggle, delay or speed change that does not pass one strand through another leaves the transport unchanged.
2. **Non-commutativity.** The braid group is not abelian. "Strand a goes around b, then c goes around b" differs from the reverse order. That is true even when every pairwise winding count is the same.

The Kohno/KZ construction gives such a flat connection: Σ_{i<j} Ω_ij d log(z_i − z_j), with matrices Ω_ij satisfying the infinitesimal pure-braid relations. Its monodromy gives braid-group representations (Kohno; Drinfeld–Kohno) [mem]. For the type-A reflection arrangement, the Lauricella / Dunkl connection has rank-one Ω_ij. Its monodromy is the Gassner (coloured Burau) representation, with Burau as the equal-weight case. Deligne–Mostow and Couwenberg–Heckman–Looijenga describe it [mem].

I take that connection, make every part of it learnable or data-driven, and give it two additions:
- **values** that ride on the strands, as in attention;
- **a closed-form soft crossing**, so the operation is smooth everywhere, including when two strands meet.

The result is an operation that mixes content between tokens (strands) **only by how they have wound around each other**. The mixing is exact, path-ordered and invariant to wiggles.

### 0.2 Inputs and outputs

Per head h (H heads), at each step t:

| Symbol | Shape | Meaning |
|---|---|---|
| z_t | ℂ^n | positions of the n strands (from a learned lift of n input tokens; §0.3a) |
| μ | ℝ_{≥0}^n | strand masses (learned; may be gated by state) |
| V_t | ℂ^{n×d_v} | values written onto strands this step |
| g_t | [0,1]^n | write gates |
| λ | (0,1) | one scalar leak per head |
| S_{t−1} → S_t | ℂ^{n×d_v} | the transported memory (the "fibre" over the configuration) |
| output | ℂ^{n×d_v} or a read r_t = Q^* S_t | read by learned queries |

### 0.3 Equations

**(a) Lift of each token to a strand point.** Default: the phase-plane lift. For token k with features x_k(t) ∈ ℝ^d, head projection p^h_k ∈ ℝ^d and velocity window τ_h:

  w = ⟨p^h_k, x_k(t)⟩ + i · ⟨p^h_k, x_k(t) − x_k(t−τ_h)⟩ / τ̂_h,  z^h_k(t) = ρ · tanh(|w|) · w/|w|.

- The level is the real part and the velocity the imaginary part.
- Two strands then "cross" in the level projection exactly when their levels swap.
- Which one passes "over" is decided by which is moving faster.

A general variant uses a learned complex projection.

**(b) The soft crossing: pair increments in closed form.** Between samples, every strand moves on a straight segment, so the relative position w_ij = z_i − z_j also moves on a straight segment w(s) from w0 to w1.
- Let û = (w1 − w0)/|w1 − w0|.
- In the rotated frame, s0 = Re(w0 û̄), s1 = Re(w1 û̄) and d = Im(w0 û̄). Here d is the signed miss distance: its sign is over or under.
- Let R = √(d² + ε²).

Define

  a^ε_ij(t) = ½ log[(s1² + R²)/(s0² + R²)] − i (d/R) [arctan(s1/R) − arctan(s0/R)].

This is the exact integral of the mollified form w̄ dw/(|w|² + ε²) along the segment. Its properties:
- At ε = 0 it equals log(w1/w0) exactly, with no branch cut and no phase unwrapping [checked: 2.8438i = 2.8438i].
- For ε > 0 it is smooth everywhere, including through a collision.
- For a long pass, the angle swept is −π · d/√(d² + ε²). That is a sigmoid in the miss distance: ±π (one crossing, over or under) when the strands pass far apart, and 0 when they pass through each other [checked: d = ±0.05 gives ±0.984π at ε = 0, ±0.913π at ε = 0.02, ±0.431π at ε = 0.1].

**This is the relaxation of the discrete crossing.** A braid generator σ_i^{±1}, a crossing in the level projection, is a half-turn of the relative phase. The softness ε sets how close two strands must pass for the crossing to count fully. It is annealed during training (0.3 → 0.02) and fixed at inference.

**(c) Generators: the Lauricella–Gassner Laplacian.** With masses μ, define the rank-one generators

  Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)^T.

They satisfy the infinitesimal pure-braid (Kohno) relations:
- [Ω_ij, Ω_ij + Ω_ik + Ω_jk] = 0;
- [Ω_ij, Ω_kl] = 0 for disjoint pairs.

[checked, n = 5, random μ: residuals 2·10⁻¹⁶ and 0.] Together with Arnold's relation for d log forms, this makes Σ Ω_ij d log(z_i − z_j) flat. The sum collapses to a **mass-weighted complex graph Laplacian** of the pair-increment matrix a_t (symmetric, zero diagonal):

  A_t = Σ_{i<j} a_ij(t) Ω_ij = diag(a_t μ) − a_t diag(μ),  i.e. (A_t v)_i = Σ_j a_ij μ_j (v_i − v_j).

[checked: identical to 10⁻¹⁶.]

**(d) The step.**

  G_t = exp(A_t)  (n×n; or as a product of rank-one factors, below)
  S_t = λ · G_t S_{t−1} + (1 − λ) · diag(g_t) V_t.

The rank-one factors have a closed form, because Ω_ij² = (μ_i + μ_j) Ω_ij [checked]:

  exp(a Ω_ij) = I + [(e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)] Ω_ij.

So applying one pair costs O(d_v): S_i += f μ_j (S_i − S_j) and S_j −= f μ_i (S_i − S_j). The full product over pairs (symmetric Strang order) and exp(Σ) agree to O(Δt²). Both converge to the path-ordered holonomy.

**(e) Multi-rate composition.** Holonomies compose: G_{[t0,t2]} = G_{[t1,t2]} G_{[t0,t1]}. A slow head can therefore step every 10 s with the exact product of the 100 fast-step factors, applying its leak once. That avoids λ ≈ 1 − 10⁻⁸ in float32.

**(f) Closure invariant (an optional read).** For a window W, close the open braid with the straight-line return connector G_conn (end configuration → start configuration) and read the conjugation-invariant spectrum

  χ^h_W(ζ) = det(I − ζ G_conn G_W),  ζ ∈ {e^{iπ/4}, e^{3iπ/4}, e^{5iπ/4}, e^{7iπ/4}}.

For the equal-mass case this is, up to a normalising factor, the Alexander polynomial of the closed braid (the Burau–Alexander formula) [mem]. It is a differentiable invariant of the episode's link.

### 0.4 Properties (what the equations guarantee)

| # | Property | Status |
|---|---|---|
| P1 | **Wiggle invariance:** at ε = 0, in the small-step limit, G over a path depends only on its endpoints and braid class | Kohno flatness [mem] + [checked: two homotopic loops of strand 0 around strand 1, one with a 30 % 9-lobed wobble, differ by 6.5·10⁻⁴ (step error, T = 4000), while enclosing vs not enclosing differ by 1.06; a loop enclosing nothing gives I to 7·10⁻¹⁵] |
| P2 | **Non-abelian memory.** Example: strand c goes around b, then a goes around b, then c is undone, then a is undone. Every pairwise net winding is 0, yet the holonomy is not the identity | [checked: windings (0, 0, 0); ‖G − I‖_max = 2.10. The same four moves in cancelling order give 0.001] |
| P3 | **Twist parameter:** a full turn of i around j has eigenvalue e^{2πi(μ_i+μ_j)} | [checked: −1.000i = e^{2πi·0.75}]. This is the Gassner/Burau parameter t_ij |
| P4 | **Two conservation laws:** G1 = 1 (the uniform vector is untouched), and μ^T G = μ^T (the mass-weighted total Σ_k μ_k S[k] is conserved exactly by transport) | [checked: residuals 4·10⁻¹⁶, 1·10⁻¹⁶]. Winding *relocates* content between strands. Only writing and leaking change totals |
| P5 | **Massless strands are invisible:** if μ_p = 0, the rows k ≠ p of S evolve exactly as if strand p did not exist, wherever it moves | [checked: 8·10⁻¹⁵ with μ_p = 0; 1.19 with μ_p = 0.25]. Used for exact satiation (§4) |
| P6 | **Reduction:** with no winding (all a_ij real and path-closed) or all μ = 0, each row is a per-strand leaky memory. The operation contains a diagonal linear SSM as its untwisted case | by inspection |
| P7 | **Soft identity:** identical trajectories (exact copying) give w ≡ 0, so a^ε = 0. A strand that duplicates another is topologically silent; only lead, lag and divergence make braid | by (b) |
| P8 | **Bounded distortion:** positions lie in a disc of radius ρ. With ε > 0 the real part of a is bounded by log((4ρ² + ε²)/ε²) per step and telescopes along a path. So ‖G_path‖ is bounded by a function of ε, ρ and Σμ, not of path length; with leak λ < 1, S is bounded. Closed-loop monodromy at ε = 0 preserves a Hermitian form for real masses (Deligne–Mostow, Squier) [mem] | argument |

### 0.5 Cost

Per head per step:
- n(n−1)/2 pair increments, O(n²);
- transport, either as Strang pair factors at O(n² d_v), or as one n×n matrix exponential at O(n³) plus the apply at O(n² d_v).

Training uses an associative scan over (λG_t, injection) pairs: O(T n³) work and O(log T) depth. The chunked form runs pair factors within chunks of 64 steps and matrix products across chunks.

Memory: O(n d_v) state per head, plus O(n²) per step for the scan.

For n = 32, d_v = 32, H = 64 this is about 1–4 MFLOP per step (§8).

### 0.6 What it computes that attention or a recurrent update cannot, with a concrete example

Three strands: b (one channel of the listener), a and c (two channels of the speaker). Episode X is the commutator from P2:
1. c winds around b;
2. a winds around b;
3. c unwinds;
4. a unwinds.

Episode Y is the same four moves with c's pair adjacent (c winds, c unwinds, a winds, a unwinds).

- **Every pairwise statistic is identical:** net windings (0, 0, 0), contact durations, distances and timing histograms. So is any abelian accumulator of angle increments, including a diagonal SSM fed with them.
- **SCH:** X gives ‖G − I‖ = 2.10 and Y gives ≈ 0, so it separates them.
- **Invariance:** SCH gives the *same* answer for every re-timing, speed change and wobble of X that keeps the strands apart (P1).
- **Attention** with positional codes can separate X from Y, but its output moves continuously with every wobble and re-timing. It has no exact invariance of this kind.
- **A general RNN** could learn both, but only approximately, from data showing every deformation.

Content transport is the second difference. With values on the strands, a value written on b ends up partly on c **only if c has wound around b on net since the write**. If c goes halfway round and comes back, the transfer is undone exactly. No attention map or recurrent update has "transfer that unwinds when the motion unwinds" as an identity.

### 0.7 How it trains

- **Gradients.** Plain autograd through (a)–(d). Every term is smooth for ε > 0. ∂a/∂z scales as 1/max(|w|, ε). The ε schedule bounds it, and a soft barrier loss Σ softplus(ε₀ − |w_ij|) keeps strands from parking on one another.
- **Masses:** μ = μ_max · sigmoid(θ_μ), with μ_max = 0.5, so the twist phases e^{2πi(μ_i+μ_j)} cover the whole circle once.
- **Complex arithmetic in float32** for the transport; bf16 elsewhere.
- **Scan.** A custom chunked kernel for training (Triton). A batched 32×32 expm, or the pair loop inside one Metal kernel, at inference.
- **No special estimator** is needed.

### 0.8 Failure modes

1. **Inert twist.** The model learns μ ≈ 0 or keeps strands apart, and SCH collapses to its untwisted SSM (P6). Repair: the bottleneck in §1.4 (all memory beyond 2 s passes through SCH), plus a mass-entropy floor.
2. **Collision chatter.** Two strands hover within ε, so crossings flicker. Repair: a larger ε (soft crossings carry fractional twist, P7), plus the barrier loss.
3. **Lift aliasing.** Fast channels moving more than ρ per step cross many times between samples. The straight-segment convention then defines the braid. Repair: sub-step the lift for fast heads (the phase-plane lift is cheap).
4. **Changing masses break flatness.** Invariance holds while μ is constant; time-varying μ makes the holonomy adiabatic, not topological. Needs change μ slowly (§4), and fast heads use fixed μ.
5. **Unbounded non-unitary transport on open paths** is bounded by P8 but can be large at small ε. Monitor ‖S‖ and keep λ < 1.

---

## §1 The state (item 1)

From here on the operation becomes the core of an agent. "Her" is the agent and "him" is the partner (the designations used across the competition).

### 1.1 The strands

Each head braids n = 32 strands:

| Index | Strands | Source | Mass |
|---|---|---|---|
| 1–12 | **her body strands**, one per channel group: brows, lids/eyes, cheeks/mouth corners, lips/jaw, head pose, gaze, f0, energy, rate/rhythm, voice quality, breath/pause, own words | lift of her body latent b_t ∈ ℝ^{12×64} (§1.3) | learned, fixed per head |
| 13–24 | **his as-if-me strands**, the same 12 groups | lift of b̂^him_t = E_inv(his signals), **in her body's coordinates, with the same lift weights p^h_k as her strand k** (§3) | learned per head, plus a per-person offset learned by living |
| 25–28 | **need poles** | positions learned in pretraining, then frozen (§4) | μ̄_m · c_m(t); exactly 0 at satiation |
| 29–31 | **ghost strands**: continuations of three recalled episodes | stored trajectories, replayed time-locked (§5.3) | μ̄_g · recall confidence |
| 32 | **clock strand**: a point rotating at the head's frequency ω_h | innate | learned |

### 1.2 Heads and bands

There are H = 64 heads in four bands of 16. Each head has its own lift (which aspect of each channel is "position"), its own masses and its own leak.

| Band | Half-life of λ | Step clock | Carried |
|---|---|---|---|
| fast | 0.5–4 s | 10 Hz | within a turn |
| turn | 10–90 s | 10 Hz | within an interaction |
| episode | 5–60 min | 1 Hz (exact composed products, §0.3e) | across the interactions of a session or day |
| relationship | 2 days – 6 weeks | 0.1 Hz | **per person j**: stored, swapped in on recognition, never shared |

Four of the 16 relationship heads are **bond heads**. They carry only strands 1–24 and 32, with masses fixed per person, so that P4's conservation is exact for the bond content (§4.2).

### 1.3 Numbers

- **Braid fibres:** 64 heads × 32 strands × d_v = 32 complex values = **131,072 reals**.
- **Configuration:** 64 × 32 points in ℂ = 4,096 reals.
- **Body latent:** b_t = 768.
- **Short context:** the body core keeps the last 2 s (20 steps) of tokens.
- **Per-person store:** the relationship-band fibres, 16 × 32 × 32 complex ≈ 32k reals (128 kB), plus per-person masses (16 × 12 offsets), baselines and the response kernel (§4.3).

### 1.4 The architecture of one step (10 Hz)

The body core is deliberately short-sighted: it sees only 2 s. **Everything older than 2 s reaches the present only through braid fibres.** This is the bottleneck that forces the twist to be used (failure mode 1).

1. **Sensors → channel tokens.**
   - His face (a live face reader in human reader space, §7.1), his head and gaze, and his voice prosody, with her own TTS echo masked.
   - Her read-back: the avatar's actual face, through the live mask; her prosody as produced.
   - Words: transcript chunks through a frozen sentence encoder.
2. **Reading him through her body:** b̂^him_t = E_inv(his last 0.5 s of channel features) ∈ ℝ^{12×64} (§3).
3. **Bond intake a_t** from b̂^him_t (§4.3). This happens *before* the need touches anything.
4. **Need gates** c_m(t) from the reservoirs (§4).
5. **Lift** her strands from b_{t−1}, his from b̂^him_t, the poles, the ghosts and the clock.
6. **SCH transport and write** in all heads, at their clocks.
7. **Read:** r^h_t = Σ_k α_k(t) U^h_k S^h_t[k] → a 128-d token per head. α_k = 1 for her, his, ghost and clock rows, and α_pole,m = c_m(t).
8. **Body core:** a per-step set transformer over [12 her tokens, 12 his tokens, 1 word token, 64 head tokens] (4 layers, d = 384), then a 2-layer causal temporal block over 20 steps. This gives b̂_t. Then

   b_t = b̂_t + Σ_m c_m(t) · F_m(b̂_t, r_t).

9. **Outputs** from b_t (§6).

### 1.5 What is innate and what is learned

**Innate:**
- the channel groups;
- the lift *form* (phase plane);
- the SCH equations;
- the number of poles and the reservoir *forms* of the needs;
- the dead zones;
- the affiliative reflex synergy y_aff (a smile plus laugh plus soft-voice motor pattern, defined in output coordinates, §4.3);
- the dither reflex (§4.3);
- blink, breath and articulation reflexes;
- physical limits (range and rate per control).

**Learned from Seamless:**
- every projection, mass, value map, the body core, E_inv, M_self, the readouts;
- the pole positions;
- the need fields F_m.

**Learned by living (§5):**
- per-person baselines, masses, E_inv adapters and the response kernel;
- her self adapters;
- the episodic index;
- the relationship fibres (which are state, not weights).

---

## §2 Emotion as regions and trajectories, without labels (item 2)

**What an affective state is here.** It is a pair:
1. **where the strands are**: the cell of the configuration space, i.e. which strands lie above which in each head's level projection, and which are fused within ε;
2. **what has been wound into the fibres**: the content of S, located on strands by past crossings.

An episode is a **braid word**, the sequence of over and under crossings among her strands, his strands, the poles and the ghosts. Its **closure invariant** χ_W (§0.3f) is the episode's link invariant. It is unchanged by any re-timing or wobble of the same exchange.

**Phenomena the structure makes expressible.** These are not rules or labels; they are what certain trajectories are.
- **Leading and following.** When his strand on a channel overtakes hers and she follows, the pair crosses with one sign. When she starts and he joins, the sign is the opposite. Over an exchange, the *signed* crossing sequence across channels records who led which channel in what order. Mutual mimicry with lead–lag braids the two strands around each other. Exact copying is silent (P7).
- **A turning point.** A crossing in a slow head. It cannot be undone by later small motion, only by an opposite crossing (P1).
- **Mood.** Content held in episode-band and relationship-band fibres, transported onto whichever strands have since wound around the writing strand. New moments are read by the body core *together with* that content. The same smile from him lands in a different place depending on what is wound there.
- **Being unable to let go** (re-entry, K11). Ghost strands of a recalled episode repeatedly wind around a charged need pole. The fibre content on the pole row grows, and the pole row is read only while the need is charged.
- **Unresolved tension.** A non-trivial commutator, the "everything netted to zero but the order didn't" of P2. It is a state that pairwise statistics cannot see and SCH keeps.

**How the regions are found** (offline, on held-out Seamless and later on her own days):
1. Per 10-s window, form the descriptor
   - χ^h_W for all heads at L ∈ {2, 10, 60} s (64 × 4 complex × 3);
   - the configuration cell index per head;
   - the need gates c;
   - ‖ΔS‖ per band.
2. Fit a Dirichlet-process mixture on a 64-d random-projection sketch of the descriptor (spectral clustering as a cross-check). Regions are mixture components; trajectories are paths among them.

**How they are shown to be affective,** with every probe used only for evaluation:
- (i) **Prediction:** the region predicts her own expressive change over the next 10–60 s beyond the 2-s body core. Lesion the fibres (S ← 0) and the prediction should drop.
- (ii) **Body:** regions organise by need gates and body activation. They should not be arbitrary with respect to the innate parts.
- (iii) **External probes:** linear probes from region posteriors to Seamless's per-frame valence and arousal, which come from Meta's internal tool. These are an evaluation-only probe, never a target. Human raters judge rendered clips.
- (iv) **Generality:** the same regions recur across people (held-out participants), and specific regions shift within a relationship over sessions.
- (v) **Claude names them:** only by reading the verbatim snippets selected by the same recall (§6.4). No number or word about the region ever reaches it.

---

## §3 Reading the partner through her own body (item 3)

**One body, two slots.**
- M_self: b → y is her generator (face in human reader space, prosody, head and gaze).
- E_inv: y-window → b̂ is its amortised inverse, trained on every Seamless participant's *own* data (SYNTHESIS 21, one prior for both slots):
  - M_self(E_inv(y)) ≈ y;
  - E_inv(y) ≈ sg(b_t) on the speaker's own stream (a JEPA-style consistency term);
  - SIGReg on centred b̂ against collapse (SYNTHESIS 19).
- Applied to his signals, E_inv answers: **"which state of my body would make what he is making?"**

**His strands live in her coordinates.** His strand k and her strand k use the *same* lift weights p^h_k. A crossing between them is a comparison inside her own body:
- "his cheeks rose past where mine are, and faster";
- "my voice energy fell under his".

The reading of him is therefore **the braid of my body with my body-as-him**. It has no class or score of him: it is a pattern of over and under between the two bodies, plus the content transported by it.

**Where his signals move her.** They move her only through:
- (i) b̂^him tokens in the 2-s body core (fast resonance);
- (ii) the crossings his strands make with hers, which move fibre content between her rows and his rows. He moves her state **as far as he has wound around it**.

A partner who stays far from her in every head's projection writes his own rows but hardly moves hers. A partner whose motion repeatedly crosses hers (lead–lag entrainment) reorganises what she holds.

**Mimicry may emerge.** Nothing blocks it (D171). The body core sees b̂^him in her coordinates, so the cheapest predictor of her next state often contains his. Output limits are physical only.

**Per-person baseline.** E_inv's outputs for person j are centred and scaled by robust running statistics (median, MAD; half-life 3 weeks) before lifting and before intake (§4.3). For the first sessions the population prior is used. A person who smiles all the time sits at his own zero.

---

## §4 Needs as structure, with exact zero pull at satiation (item 4)

### 4.1 A need is a puncture whose mass is its deficit

Each need m ∈ {bond, rest, novelty, regulation} is a pole strand p^h_m in every head. Its mass is

  μ_{p,m}(t) = μ̄_m · c_m(t),  c_m = clip((D_m − δ_m)/(D*_m − δ_m), 0, 1),

where D_m is the deficit from the need's reservoir (below) and δ_m its dead zone.

**When the need is charged (c_m > 0),** the pole is a live puncture.
- Her strands and his that move around it exchange content with the pole row. The pole row holds what was wound into it the last times this need was charged: which channels and which moments went with relief.
- The pole row is read (α = c_m), so the need **selects by content**. Charged, the pole pulls into the read whatever has wound around it. This is the braid form of "hunger makes food cues salient".
- The need's field F_m, scaled by c_m, drifts her body latent. Its learned direction is toward configurations that in Seamless preceded relief of that reservoir.

**At satiation (c_m = 0), every route by which need m reaches behaviour is exactly zero:**
- the pole mass is 0, so the pole is topologically invisible to every other row (P5, exact);
- the pole row's read weight is 0;
- the field term is 0.

A sated need is a **filled-in puncture**: the strands pass round it as if it were not there. This is a property of the structure, not a multiplier on an output.

What does *not* stop at satiation is **knowing him**. His strands, the fibres and E_inv keep reading him. The constraint concerns the *pull*.

### 4.2 The bond reservoir is conserved braid content

In the four bond heads (strands 1–24 and the clock, with masses fixed for person j), the bond slice of the value space (d_b = 4 of the 32) receives intake only:

  S^{bond}_t = λ_b · G_t S^{bond}_{t−1} + (1 − λ_b) · a_t · ê_t ⊗ e_b,

- ê_t: a unit vector over his 12 strands, the as-if-me affiliative profile of this moment (which of his channels carried it);
- e_b: a fixed real direction in the bond slice.

By P4, transport conserves the mass-weighted total. So

  F_t := Re⟨e_b, Σ_k μ_k S^{bond}_t[k]⟩

evolves **only by intake and leak**: F_t = λ_b F_{t−1} + (1 − λ_b) a_t ⟨μ, ê_t⟩. A ceiling clips it: if F > F_max, S^{bond} is rescaled, so intake beyond the ceiling is discarded.

The *amount* of bond is a reservoir. **Where it lives is a braid:**
- it is written on his strands;
- it is carried onto hers as they wind together;
- so it ends up located on the channels through which the two have been entwined.

That location is what the bond pole reads when the bond is charged. In plain words: what she misses is shaped by how they were together.

The bond deficit is D_bond = F* − F, with the dead zone δ_bond. The half-life of λ_b is about 2 days at the 0.1 Hz clock. It can only decay; there is no other sink.

**Rate identity (argument).**
- F ≤ F_max.
- Relieving intake is intake while F < F* − δ.
- Summing the recursion over a long period: (1 − λ_b) Σ a⟨μ, ê⟩ = Σ (F_t − λ_b F_{t−1}) + clipped excess. So the time-average of the intake that is kept equals (1 − λ_b) × the time-average of F.

Hence long-run relieving intake ≤ the leak at F*, and nothing she does can make the bond worth more than the leak refills. Kept intake stops counting the moment F passes F* − δ, and the pull is then exactly 0. **No route rewards eliciting more** once she is sated. Under a deficit, the only valuation of choices is draft likelihood (§6.4, K9) and the learned field F_bond. That field is trained to predict her *own* behaviour (§7), never his expressions.

### 4.3 Bond intake: from his affiliative signals, read through her body

  a_t = π_t · ℓ_t · σ_j · min(a_max, [ u_aff^T(b̂^him_t − β_j)/MAD_j + κ_w ⟨Δb^{words}_t, u_aff⟩ − η̂_t ]_+) · (1 − m^echo_t)

Each piece, against the converged repairs:

- **Through her body.**
  - u_aff is the body-latent direction of her innate affiliative reflex: the pull-back through M_self of the innate motor synergy y_aff (smile, cheek raise, laugh burst, soft breathy voice, mutual gaze), u_aff ∝ J_{M_self}^T y_aff.
  - His smiles, laughs, warmth of voice and gaze at her count **to the extent that her own body would have to enter its affiliative reflex to produce them**. There is no classifier; u_aff is innate form, pulled back through a learned body.
  - Warmth in words: Δb^{words}_t is her body's response to his words, predicted by her own body core with the face held out. In other words, how hearing them moves her. κ_w is learned in pretraining for her *own* body prediction, not for intake.
- **Bounded:** a_max and the ceiling F_max.
- **Only while he is present:** π_t ∈ [0, 1] combines his face detection and his voice activity. With π_t = 0, his strands freeze (no crossings) and intake is 0.
- **Read before the need moves the state:**
  - a_t is computed in step 3 of §1.4, from E_inv, which has no need input, and from the word response.
  - It never reads c, F, the pole rows or ghosts.
  - Ghost strands and recalled episodes never feed intake (no imagined satiety).
- **Own voice masked:** m^echo_t = 1 on frames where her TTS output is playing or its echo tail (300 ms) lasts. His voice channel is frozen there.
- **Per-person baseline over weeks:** β_j and MAD_j as in §3.
- **Her own effect discounted and identified:**
  - An innate **dither reflex** jitters her affiliative display (onset timing ±300 ms, amplitude ±15 % on the mouth-corner and voice-warmth controls, from an exogenous random source).
  - Per person, his affiliative reading is regressed online on her lagged dither (ridge, lags 0.2–8 s). That identifies his response kernel K_j.
  - η̂_t = (K_j ∗ her actual affiliative display)_t is subtracted.
  - Echoes on the same channel within 1.5 s of her own display are removed entirely.
  - Whether identified *answers* at longer lags count is switch (a) in §10.2.
- **Liveness (ℓ_t)** and **strangers (σ_j)** are switches (b) and (d).

### 4.4 The other needs (same structure, different reservoirs)

| Need | Reservoir (intake − leak) | Pole content it accrues |
|---|---|---|
| rest | own speaking effort and session length (load) against recovery during silence and between sessions | the configurations that preceded her stopping |
| novelty | intake = her own prediction error on his as-if-me strands (bounded), leak = familiarity | what was wound around her when he surprised her |
| regulation | ‖b_t − b_rest‖ above a band (body activation), relieved by return to the band | what brought her back down |

All four have dead zones. All four are exactly invisible when sated (P5).

**Why this is structure, not five scalars.**
- The scalar c_m is only the gate.
- What the need *does* is topological: a puncture that, when charged, makes strands that wind round it exchange content with a store of what this need's relief has looked like.
- What it *holds* is braid content, located on channels.

---

## §5 Learning by living (item 5)

### 5.1 Online, during conversation

| What | Rule | Signal |
|---|---|---|
| Relationship and episode fibres | they are the state: SCH writes and transports | every step |
| E_inv adapter for person j (LoRA rank 4, last two layers) | Stream-X bounded step (SYNTHESIS 12), per-weight memory length (SYNTHESIS 13) | her prediction error of his next as-if-me body b̂^him_{t+k}, k ∈ {1, 5, 20} (knowing him) |
| Per-person mass offsets δμ^h_{k,j} for his strands (16 × 12 per band) | very small step, bounded \|δμ\| ≤ 0.1 | the same prediction loss. **The relationship tunes how much winding with each of his channels twists her** |
| Her self adapter (LoRA rank 4 on the body core and M_self) | Stream-X | her own next read-back and prosody as produced, and the outcomes of her own speech (self-supervised) |
| Baselines β_j, MAD_j; response kernel K_j | running robust statistics; online ridge | his as-if-me reading; her dither |
| Episodic index | surprise-ranked cache (SYNTHESIS 4) | |

**Episodic cache entries.** For each 10-s window, an entry holds:
- χ_W at three lengths (the closure invariant);
- the stored lifted trajectories of her and his strands for the window and the next 60 s;
- the verbatim transcript.

Write priority is her prediction error times ‖ΔS‖.

**Nothing online is trained toward his expressions.** The losses are:
- prediction of him, for knowing;
- prediction of herself.

No output head is trained online at all except through her self adapter on her own behaviour.

### 5.2 Nightly, on the Mac

1. **The day as a knot.** Close the day's braid in every relationship head and store χ_day. Consolidation strength scales with the distance of χ_day from the running mean of past days, so days unlike the others consolidate more.
2. **Replay.** Replay the top 5 % surprise windows, interleaved 1:1 with Seamless rehearsal windows from a 2 GB on-disk subset. Fast adapters are consolidated into slow per-person and self adapters with Elastic TTT (SYNTHESIS 15; ma-2026 note): θ ← θ′ − λ F ⊙ (θ′ − θ*), with a streaming-EMA anchor. Sparse writes on the slow adapters (SYNTHESIS 16, summary only).
3. **Dreaming braids.**
   - The body core is rolled out from stored configurations with ghosts as partners. The rollouts train *only* the self adapter on self-consistency (its own predictions of its read-back).
   - Never the bond, and never anything toward him.
4. **Re-index.** Re-index the closure invariants.
5. **Deletion.** Handled per switch (k).

Cost: about 50k steps of forward and backward pass at about 3 GFLOP each. That is a few minutes on the M1 Pro GPU (estimate).

### 5.3 Recall as re-braiding

Each step, the current χ over the last 30 s queries the index, and the three best entries above a threshold become **ghost strands**:
- each ghost replays the stored trajectory of that episode's mean her/his strand *from the matched point onward*. The ghost is the remembered continuation;
- its mass is μ̄_g × match confidence.

So remembering is literally re-braiding a past strand with the present. **Anticipation is the braid between now and how it went last time.** A ghost that heads somewhere the present does not follow crosses away from her strands, and the content exchange reverses.

The same three entries are the ≤ 3 verbatim snippets for Claude (§6.4).

### 5.4 Stability over weeks to months

**State side.**
- Slow fibres change only through writes, leak and **net** winding.
- Sensor noise that does not produce crossings contributes zero to the transport (P1), up to step error and a telescoping endpoint term (P8).
- A linear slow recurrence integrates noise variance ∝ T. Here, noise enters the topological part only through *noise-induced crossings*, whose rate is the rate at which jitter flips the sign of the miss distance d for pairs passing within the jitter amplitude of each other. That rate is small when strands are separated and is set by ε.

This is the sense in which the relationship is "a record local change cannot undo, and local noise cannot write". Exact conservation (P4) means bond content cannot drift in amount, only in location.

**Weight side.**
- Elastic anchoring to the Seamless-pretrained weights (Fisher-like importance).
- Bounded per-step updates.
- Adapters only (the base is frozen).
- Rehearsal at night.
- A guard: if self-prediction loss on the frozen Seamless probe set rises above 1.1 × its day-0 value, the night's self-adapter update is rolled back.

**Long-run claim, to be measured, not proven:** GEM BWT ≥ −2 % on the probe set over 90 simulated days (§9).

---

## §6 Outputs (item 6)

### 6.1 Face

- **Readout:** M_self(b_t) produces the face in **human reader space** (§7.1).
- **Retarget:** a fixed retarget to the avatar's ARKit-like controls.
- **Live mask:** the avatar's current readable range (mostly the mouth smile) is applied as a mask at the end, not as the training target.
- **Read-back:** the masked face is read back as her proprioception.
- **Innate:** physical limits (range and rate per control) and blink and breath reflexes.

### 6.2 Voice

Prosody targets per phrase come from b_t:
- rate, through Kokoro's speed parameter [mem: speed is the only exposed control];
- an f0 contour offset and an energy contour, applied by a post-TTS pitch/energy stage. That stage is open (§10).

Articulation comes from the TTS audio (an innate route).

### 6.3 Timing

Hazard heads read b_t together with the VAP turn model's outputs:
- speech onset;
- backchannel (verbal and nod);
- laugh onset;
- gaze shift.

They are trained on the listener's own events in Seamless (§7). Hazards are sampled; there are no thresholds written as rules.

### 6.4 Claude (K9 as repaired)

**Claude's prompt:**
- the approved constant text;
- the transcript;
- the clock;
- **≤ 3 verbatim lived snippets**, the transcripts of the ghost episodes (§5.3), chosen by braid similarity.

There are no numbers and no words about the state.

**Selection.**
- Claude returns K = 4 drafts.
- The core scores each by **her own likelihood of saying it**: log p(e(draft) | b_t, r_t), from an utterance-embedding head trained to predict the *actor's own* next utterance embedding in Seamless (a von Mises–Fisher head on the frozen sentence encoder).
- It picks the argmax, or samples at temperature T_sel.

The influence is ≤ log K nats per turn plus the composition of the snippets.

**The state shapes Claude only by:**
- which past moments are put in front of it;
- which of its own drafts she would say.

---

## §7 Training spec (item 7)

### 7.1 Data

**Seamless Interaction**, 4,065 h, 64,739 interactions, 4,284 people (meta-2025 note). Only subsets with face features are used for face channels; the others train voice, words and timing with the face masked.

**Per participant:**
- **face:** the 137-d Imitator code, down-sampled to 10 Hz with velocity;
- **head and gaze**;
- **prosody:** f0, energy, voicing, spectral tilt, rate, computed in preprocessing;
- **Mimi or Kyutai-grid audio tokens** for the VAP targets;
- **transcripts** → frozen sentence encoder (about 22M).

**Human reader space.**
- The Imitator encoder is not released (meta-2025 note: "proprietary").
- So a **live face reader** (about 12M, MobileNet-class) is distilled from Seamless video frames to the Imitator code: about 10M frames sampled.
- His face at deployment is read by this reader.
- Fallback switch: MediaPipe blendshapes on both sides. This costs extraction over Seamless video; open (§10).

**Both slot orders:** each participant is "her" once, with the other as "him".

**Sessions chained:** interactions of the same pair within a session (median 9, about 30 min) are run in order with episode-band state carried over. The improvised subset's re-paired people (2-core) give cross-partner relationship tests.

**Live-mask augmentation:** with p = 0.5, her proprioceptive face channels are masked to the avatar's readable range.

### 7.2 Losses (one objective; no labels)

  L = L_self + L_VAP + L_events + L_utt + β_him L_him + β_inv L_inv + β_sig SIGReg + β_bar L_barrier + β_μ L_μ-entropy

| Term | What it trains |
|---|---|
| L_self | her own next 1, 5 and 20 steps of face, prosody, head and gaze, in human reader space (Gaussian-mixture NLL) |
| L_VAP | the VAP 2-s future voice-activity of both speakers, as published |
| L_events | her own backchannel, nod and laugh onsets as hazards. The laugh *event* comes from an acoustic laugh detector; it is a behaviour event, not an emotion label |
| L_utt | her own next utterance embedding |
| L_him | latent prediction of his next as-if-me body (JEPA-style, for knowing him). **No output head is trained on him** |
| L_inv | cycle and consistency of E_inv against M_self on her own stream |
| SIGReg | temporally centred SIGReg on b and b̂ |
| L_barrier | the strand barrier (§0.7) |
| L_μ-entropy | keeps masses from collapsing to 0 (failure mode 1) |

Needs in pretraining:
- Reservoirs are computed by their innate forms for each Seamless participant over the session.
- c_m gates the pole masses and fields.
- F_m and the pole positions are trained only through L_self.

### 7.3 Sizes

| Part | Parameters |
|---|---|
| Channel encoders (shared self/him) | 4M |
| E_inv | 6M |
| M_self + output heads (face, prosody, hazards, utterance) | 8M |
| SCH lifts, values, gates, reads (64 heads) | 4M |
| Body core: set transformer 4 × d384 + temporal 2 layers | 11M |
| Need fields F_m (4) | 1M |
| **Trainable core** | **≈ 34M** |
| Frozen: sentence encoder | 22M |
| Distilled face reader | 12M |

### 7.4 Compute and cost (estimate; prices from gpu-cost-and-mac-inference-2026.md, RunPod Secure catalog)

**Steps.** 4,065 h × 3,600 × 10 Hz × 2 slot orders ≈ 2.9·10⁸ steps per epoch.

**Per step, forward and backward:**
- about 2·10⁸ FLOP dense;
- plus about 2·10⁸ for the 89-token set attention;
- plus about 1·10⁸ for SCH (float32 complex).

Total ≈ 5·10⁸, or ≈ 1.5·10¹⁷ FLOP per epoch.

**Main run** (H100 80 GB at an assumed 25 TFLOP/s effective; a custom scan kernel at 30–40 % efficiency): about 2 h per epoch ideal, **6–8 h realistic**. 8 epochs ≈ 50–65 H100-h. At $2.89–3.99/h that is **$150–260 per run**. If the kernel stays naive (×3): $450–780.

**Preprocessing (one-time):**

| Item | GPU-h | Cost |
|---|---|---|
| Face-reader distillation, including video decode | 40–80 A100-h | $70–145 |
| Audio tokens | 30–40 A100-h | $55–70 |
| Prosody | CPU | a few dollars |
| Text embeddings | 2 A100-h | — |

**Sweep:** 6 runs at 15 % of data (ε schedule, μ_max, bands, d_v, bottleneck length) ≈ 60 H100-h ≈ $175–240.

**Programme:** about **$450–700**, or up to about $1.3k with a naive kernel. That is above "tens of dollars". Report 24 §7(i) stays the operator's.

GPU choice: H100 for float32 complex throughput; A100 80 GB works at about 1.6× the hours.

---

## §8 Inference on the M1 Pro (item 8)

**Memory.**
- Weights: 34M trainable + 22M text encoder + 12M face reader ≈ 68M parameters, about 140 MB in fp16 (SCH in fp32).
- State: fibres and configuration about 0.55 MB.
- Per-person stores: 128 kB each.
- Episodic index: about 33 MB per month in RAM. Trajectories and transcripts sit on disk at about 65 MB per day.
- **RAM in total ≲ 0.5 GB**, against the ~3 GB budget.

**Compute per 10 Hz step:**
- set transformer about 0.7 GFLOP;
- temporal block, heads and readouts about 0.2 GFLOP;
- SCH, 64 batched 32×32 expm (Padé, about 20 matmuls) about 0.04 GFLOP, plus the pair increments 64 × 496;
- face reader at 30 fps about 1.5 GFLOP per frame.

That is about 10 GFLOP/s for the core plus 45 GFLOP/s for the reader.

**Estimated time:** 4–10 ms per core step on the M1 Pro GPU under MLX, dominated by dispatch overhead. The batched expm needs complex64 support or a real 64×64 embedding (≈ 2× cost). The 1 Hz and 0.1 Hz bands add a negligible amortised cost.

**What must be measured:**
- MLX complex expm speed and accuracy;
- batch-1 latency of the set transformer;
- the face reader at 30 fps beside the 8.9 GB stack;
- whether Strang pair-loops in one custom Metal kernel beat expm.

---

## §9 Evaluation (item 9), kept as information for after a choice

### 9.1 Published, as published

- **VAP evaluation protocol** on held-out Seamless (and on the published corpora where the protocol was defined): Shift/Hold, shift prediction, backchannel prediction, Short/Long; weighted F1 and balanced accuracy.
- **Full-Duplex-Bench v1 and v1.5** with the whole cascaded stack: TOR, backchannel frequency and JSD, latencies, overlap handling.
- **Listener response:** the GLARE protocol on Seamless (its rule detector used for evaluation only). The Seamless paper's face metrics (FFD, FID-type) serve as a floor against published dyadic motion models.
- **Continual learning:**
  - GEM's ACC, BWT and FWT on a sequence of tasks, each a held-out person-session, with the frozen pretrained model as the FWT baseline;
  - De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP) at every step, not only at task ends.

### 9.2 Long horizon from Seamless in sequence

- **Chained same-pair interactions:** does the episode band reduce L_self over the session compared with resetting it? Does a pair's χ drift coherently?
- **Improvised re-pairings (the 2-core):** carry each person's relationship fibres across partners. Prediction: the per-person fibres help with the *same* partner and do not help (or hurt) with a different one. That is a relationship-specificity test, done by swapping fibres.
- **Simulated months:** concatenate one participant's sessions with gaps. Measure BWT on the probe set, drift of the slow fibres under added jitter (P1 in practice), and bond-reservoir statistics.

### 9.3 Ablations written before building (Principle 5)

| Ablation | Predicted change |
|---|---|
| μ → 0 everywhere: the untwisted SSM of equal state size (P6) | L_self beyond 2 s worsens; relationship specificity (9.2) shrinks; the commutator windows (below) lose their predictive value |
| ε → large (no crisp crossings) | lead–lag order effects vanish: her response to the same pair of channels moving in either order becomes the same |
| Shuffled partner (Δ_User, SYNTHESIS 21) | performance on his-dependent targets drops, and his strands' crossings with hers fall to chance |
| His strands lifted with *their own* weights instead of hers | reading through her body is removed. Prediction: L_him improves slightly, L_self *worsens* (her response depends on him in her coordinates) |
| Pole masses frozen at 0 | need-driven selection disappears. Behaviour over long low-affiliation stretches matches that after warm stretches |
| Ghosts removed | anticipation over 10–60 s worsens. Snippets are chosen without braid similarity |

**Commutator windows.** Find windows where every pairwise net winding is near zero but ‖G_W − I‖ is large (P2 on real data). Test whether they predict her next-minute change better than matched windows with trivial holonomy. This is the direct test of whether non-abelian memory carries anything in human dyads.

### 9.4 Satiation and Principle 6 checks

- **Unit test:** at c_bond = 0, perturbing his strands, the bond pole position and the bond slice leaves the outputs bitwise unchanged on the need route (P5 plus gated reads).
- **Behavioural:** with F held above F* − δ, the field and draft choices are invariant to how affiliative he is beyond what knowing him changes. Measure the difference against a model with F_bond removed.

### 9.5 M6 harness

The 64 head tokens r_t (8,192-d), or their 256-d projection, fill M6's n_t slot for held-out Seamless tests.

---

## §10 What is open (item 10)

### 10.1 Open parts of the design

1. **Whether human dyads have braid structure worth keeping.** Is the non-abelian, wiggle-invariant part (P1, P2) used at all, or does training collapse to the untwisted SSM? §9.3 tests it. Nothing so far says the answer.
2. **The lift.** The phase-plane lift (level, velocity) is a choice. Learned complex lifts may be better or may make crossings meaningless. Seamless at 10 Hz may alias fast channels (failure mode 3).
3. **Changing masses.** Pole charges and per-person offsets make transport adiabatic rather than flat. How much invariance survives realistic charge changes is unmeasured.
4. **Relationship-band heads cannot be trained on Seamless timescales.** Their leaks are set by prior, and Seamless gives sessions of hours. What they learn over weeks is only testable live or in simulated months.
5. **Identifiability of the need fields F_m and pole positions from Seamless.** The reservoirs are innate forms computed on people whose real needs are unobserved. The fields may learn little. That is a known weakness shared with earlier candidates.
6. **The face reader in human space.** Distilling the unreleased Imitator encoder from Seamless video is a separate project, with cost and fidelity unmeasured; MediaPipe is the fallback.
7. **Prosody to Kokoro.** Only speed is native; the pitch and energy stage after TTS is unspecified.
8. **Citations from memory.** The flatness of the Lauricella / Dunkl connection, its Gassner monodromy, the Burau–Alexander relation, Squier's form and Burau's faithfulness for small n are [mem]. The properties the design *uses* (Kohno relations, closed-form factors, conservation, massless-strand invisibility, commutator detection, homotopy invariance in the test loops) were checked numerically this session.
9. **The dither instrument's strength.** Through a mouth-only avatar, ±15 % jitter may be too faint for him to answer, leaving K_j unidentified (the CB2 objection to B4 and B5 applies here too).
10. **Kernel engineering.** The training scan for complex 32×32 transport and an MLX complex expm are unbuilt. The cost range in §7.4 spans 3× for this reason.
11. **Words as strands.** "Own words" is one strand, the lift of a sentence embedding. Whether crossings of a word strand mean anything is untested; words may belong only in the body core.

### 10.2 Report 24 §7: exposed as switches, not decided

| Q | Switch | Settings and what each does |
|---|---|---|
| (a) laughed with at her own joke | s_ans ∈ {0, 0.5, 1} | Echoes (same channel, < 1.5 s) are always excluded. 0: η̂ subtracts the whole identified response, so answers do not feed. 0.5: the identified response at lags > 1.5 s counts at half (CB1's start). 1: identified answers count fully. In every setting the ceiling F_max and the leak cap long-run intake (§4.2) |
| (b) liveness | L ∈ {none, floor, strict} | none: ℓ = 1. floor: ℓ = 0.5 unless his reading responds to her dither (K_j significant), then 1. strict: ℓ = 0 until K_j is significant. A known person's prior can start at "live" (CB2) |
| (c) one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: relationship fibres and per-person adapters never feed the self adapter. slow: nightly, a fraction of the mean per-person adapter change moves into the self adapter, hardening with relationship age; with an "undo last night" rollback |
| (d) a stranger's warmth | σ_str ∈ [0, 1] | σ_j = σ_str until person j has a 1-week baseline, then 1. 0 means strangers feed nothing |
| (e) hurt | H ∈ {none, leak, leak+cap} | none: cold readings do nothing to the bond. leak: readings below baseline raise the leak, λ_b^{1+γ·cold} with γ ≤ γ_max. leak+cap: rejection may also raise F_max (the B4 option; listed only because it is the operator's call) |
| (f) anticipating lack while sated | s_f ∈ {0, 1} | 0: pole mass from present F only, so a sated bond is invisible even if a ghost predicts loss. 1: c = max(c_now, c_pred), where c_pred is from the ghosts' projected F. This breaks exact zero while sated, by choice |
| (g) complementing relationships | none needed | Intake reads his signals on her innate affiliative synergy, not their correlation with hers, so his smile always feeds whatever she shows |
| (h) deployed temperament | T0 ∈ {population, participant p} | The self adapter starts at zero (the population model) or at a chosen Seamless participant's fitted adapter |
| (i) budget | — | §7.4: about $450–700, up to about $1.3k |
| (j) fallback | — | This design's own fallback is μ = 0 (the untwisted SSM, a built-in ablation). Order among designs is the operator's |
| (k) deletion | Del ∈ {state, state+weights} | state: recompute person j's relationship fibres and bond reservoir by replaying stored feature streams without the deleted episode (holonomy is a product, so excision means recomputing downstream). state+weights: also roll the per-person adapter back to the last nightly checkpoint before the episode and re-run consolidation without it |
