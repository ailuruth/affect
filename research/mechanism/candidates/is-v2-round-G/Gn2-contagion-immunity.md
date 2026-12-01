# IS-v2 round G, Gn2 (epidemiology): OUTBREAK, an operation that forecasts how far a spark will spread through a population that becomes immune to it, and a body built as a metapopulation that catches, spreads, burns out and becomes immune

Designer Gn2, new-primitive group, round G. Field: **epidemiology** (compartment dynamics, contact graphs, the next-generation operator, final size, branching-process escape, waning and cross immunity). Written 2026-12-01 under round G's 00-brief.md and the binding it points to:
- round F's "Binding";
- round E's items 2–3 and pre-s7-fixes.md (the §7(a) convention, the fixed-prompt-note section, fixed generation settings, the round-C and round-D shared findings);
- problem-internal-state-v2.md (all decisions) and problem-internal-state.md;
- brief.md Principles; constraints.md with its annotations;
- round-A designer brief (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first, before any mention of emotion);
- round-B brief §3 item 3 (converged repairs);
- report 24 §7 (a)–(k) as switches.

Not opened: any other round-G design file. Opened only to check sameness: candidates.md (all rounds), the opening of P4 (clonal selection), and critic-CD1's X1–X5.

**Citations.** Repository notes are named by file (research/mechanism/notes/). The repository has no note on epidemiology. Every epidemiological result used here is textbook material cited from memory and marked **[mem]**. Each one the design leans on was re-derived or checked numerically (Appendix A), with scripts in a scratch directory outside the repository.

---

## §0 The operation: OUTBREAK

### 0.1 In one sentence

> **Given a population of hosts linked by a contact graph, each host holding a depletable susceptibility to each strain, and given sparks introduced at some hosts: build the next-generation operator, find the probability that each spark escapes extinction, solve the final-size fixed point on the graph, and mix the hosts' values by the expected attack. Then write the attack back as specific immunity that wanes.**

Attention scores each key against a query and mixes values by the normalised scores. OUTBREAK weights each host by **how much of the spark's spread will reach it**, and that weight depends on three things:
- the host's own remaining susceptibility;
- the susceptibility of every host on the chains that lead to it;
- whether the whole weighted graph is above or below its spreading threshold.

The output is near zero below the threshold, macroscopic above it, and saturates at each host's susceptibility. Reading consumes the reader's susceptibility, not the input.

### 0.2 Objects and shapes

| Symbol | Shape | Meaning | Kind |
|---|---|---|---|
| N | — | hosts (sub-populations) | size |
| M | — | strains processed in this call (active strains) | size |
| w | N, > 0 | host mass (how many units a host has; sets how all-or-none it is) | parameter |
| S | N × M, [0, 1] | susceptible fraction per host and strain | state |
| σ | N × M, (0, σ_max] | relative susceptibility from cross-immunity (below 1 protects, above 1 enhances) | computed from state |
| c | N × M, ≥ 0 | current burden: exposed + infectious fraction (E + I) | state |
| b | N × M, ≥ 0 | introductions (sparks), in expected units | input |
| G(x) | N × N, ≥ 0 | contact graph given context x (sparse + low rank) | computed |
| τ^in, τ^out | M × N, ≥ 0 | strain tropism: how readily strain m enters and leaves host i | parameter |
| γ | M × N, > 0 | recovery rate (1 / infectious period) | parameter |
| ε | via A_i ∈ R^{d_o×d_e}, e_m ∈ R^{d_e} | effect of strain m at host i: ε_im = A_i e_m | parameter |
| outputs | R_t: M; π: N × M; P: M; z̄: N × M; y: d_o | reproduction numbers; escape probabilities; probability of a major outbreak; expected attack; mixed output | output |

### 0.3 The equations

**(1) Next-generation kernel.** For strain m:

  K^m_ij = τ^in_mi · G_ij(x) · τ^out_mj / γ_mj   (expected infections caused in host i, per unit fraction of host j ever infectious).

K^m = D^in_m G D^out_m, so a product with K^m costs one product with G.

**(2) Effective reproduction number** (the Perron root of the next-generation matrix [mem: Diekmann, Heesterbeek and Metz 1990; van den Driessche and Watmough 2002]):

  R_t^m = ρ( diag(σ_m ⊙ S_m) K^m ),

computed by warm-started power iteration (the matrix is non-negative, so the Perron root is real and its eigenvector is non-negative).

**(3) Escape probability** (multi-type branching with exponential infectious periods, the Markov case [mem: Harris 1963]). Offspring means in units:

  M^m_ji = σ_im S_im K^m_ij w_i / w_j.

π_j is the probability that one infected unit of host j starts a major outbreak. It solves

  π_j = (M^m π)_j / (1 + (M^m π)_j),

iterated from π = 1, which decreases monotonically to the largest fixed point. π = 0 exactly when R_t^m ≤ 1. Each spark escapes independently and the sparks are Poisson in number, so

  P^m = 1 − exp( −Σ_j b_jm π_jm ).

**(4) Final size** (the multi-group Kermack–McKendrick relation [mem: Kermack and McKendrick 1927; Ma and Earn 2006]). The fraction z_im of host i that will still be infected by strain m solves

  z_im = S_im ( 1 − exp( −σ_im Σ_j K^m_ij ( z_jm + c_jm + b_jm / w_j ) ) ).   (FS)

The right side is monotone in z and concave in each coordinate:
- iterated from z = 0 it rises monotonically to the smallest fixed point Φ_0;
- iterated from z = S it falls to the largest fixed point Φ_top.

With any c + b > 0 the two coincide (one positive solution). With c = b = 0 and R_t > 1, Φ_0 = 0 and Φ_top is the major-outbreak size. (FS) is exactly the time integral of the SEIR equations on the graph with constant contacts (checked against an ODE solve to 1e-13, Appendix A1). So it is a closed-form **forecast** of where the present course will end, not an extra model.

**(5) Expected attack.** A major branch weighted by P^m, and a minor branch whose expected size comes from the branching process conditioned on extinction. The dual offspring means are M̂_ji = M_ji q_i q_j with q = 1 − π:

  z̄_m = P^m · Φ_top(c + b/w) + (1 − P^m) · [ Φ_0(c) + diag(w)^{−1} (I − M̂_mᵀ)^{−1} M̂_mᵀ b_m ].

It is continuous in b. At b = 0 and c = 0 it is exactly 0. As b → 0⁺ in a supercritical population it grows linearly, at rate π, rather than jumping to the full epidemic, which the deterministic (FS) alone would do.

**(6) Mix.** y = Σ_m Σ_i z̄_im A_i e_m. The output is "score by contagion, mix by attack".

**(7) The time-step law of the same model, and the write.** Between forecasts the compartments move by a Reed–Frost-form step [mem: Abbey 1952], exact on the simplex for any Δ. Per host i and strain m:

  λ_im = σ_im τ^in_mi Σ_j G_ij τ^out_mj I_jm + ι_im   (ι: imported force),
  new_E = S(1 − e^{−Δλ}),  new_I = E(1 − e^{−Δκ_m}),  new_R = I(1 − e^{−Δγ}),
  wane_s = R^s(1 − e^{−Δω^s}),  wane_ℓ = R^ℓ(1 − e^{−Δω^ℓ}),

  S ← S − new_E + wane_s + wane_ℓ;  E ← E + new_E − new_I;  I ← I + new_I − new_R;
  R^s ← R^s + (1 − χ) new_R − wane_s;  R^ℓ ← R^ℓ + χ new_R − wane_ℓ.

- χ_im = sigmoid(a (Z_im − z_0)), where Z is the cumulative attack of the current episode at that host. **The share that becomes long-lived immunity grows with the size of the outbreak.**
- Cross-immunity is "status-based" [mem: Gog and Grenfell 2002], with a signed kernel:

  σ_im = clip( exp( −Σ_{m'≠m} C⁺_mm' (R^s+R^ℓ)_im' + Σ_{m'≠m} C⁻_mm' (R^s+R^ℓ)_im' − Σ_{m'≠m} C^int_mm' I_im' ), 0, σ_max ).

  - C± come from a learned signed radial function of antigenic distance ‖v_m − v_m'‖, kept to the k nearest strains.
  - C⁻ is enhancement: a related past infection makes the host *more* susceptible [mem: Halstead on antibody-dependent enhancement].
  - C^int is short-lived interference from an ongoing infection [mem: viral interference].

### 0.4 Cost

Let G be sparse with s non-zeros per row plus rank r, and let T_f be the fixed-point iterations (with Anderson acceleration [mem: Walker and Ni 2011], T_f ≈ 10–30) and T_p the power iterations (≈ 3–6 when warm-started).

| Part | Time | Memory |
|---|---|---|
| step law (7), per tick | O(M N (s + r)) + cross-immunity O(M k N) | O(M N) |
| forecast (2)–(5) | O((T_p + 2 T_f) M N (s + r)) + one N × N solve per strain for the minor branch (or T_f Neumann terms) | O(M N) |
| backward | implicit, one adjoint fixed point per solve (T_f iterations) | O(M N); no unrolled tape |

At N = 192, M = 64, s + r = 24, T_f = 20: about 24 MFLOP per forecast. Dense numpy on one CPU core takes 25 ms for the dense N² version (Appendix A6). Batched on a GPU it is small.

### 0.5 What it computes that attention or a recurrent update does not

Four properties come out of the one equation (FS) and the write (7). Numbers are from Appendix A.

1. **A response that depends on the reachable neighbourhood's susceptibility, not on the host's own score.**
   - Example (A3): two clusters of three hosts, joined by one weak edge. A spark lands equally on host 0 (cluster A, susceptibility 0.2) and host 3 (cluster B, naive). Attention with a query equally similar to both keys gives them equal weight. OUTBREAK gives host 0 an attack of 0.007 and host 3 an attack of 0.845.
   - **Herd protection:** if host 0 is fully susceptible but its two neighbours are 90 % immune, its attack is 0.018, against 0.845 in the naive cluster. No pairwise score sees this, because it is a property of chains.
2. **A threshold set by a spectral quantity of the whole weighted graph.**
   - As the context gain k on the contacts goes 0.40 → 0.45 → 0.50 → 0.55 → 0.60 → 0.80, cluster B's R_t goes 0.8 → 0.9 → 1.0 → 1.1 → 1.2 → 1.6 and its attack goes 0.013 → 0.027 → 0.080 → 0.204 → 0.329 → 0.647.
   - That is a sharp bend at ρ = 1, an all-or-none response whose switch point is a global graph property computed in one call. A recurrent update can only approach it by unrolling to convergence, and it has no reason to learn that structure from short windows.
3. **Specific, depleting, waning memory written by the act of responding** (A4). Three hosts, a spark of strain 0:
   - first exposure: attack 0.852;
   - same strain again at once: 0.002 (its own response has made it immune);
   - a strain at cross-immunity 0.6: 0.284 (partial cross-protection);
   - an unrelated strain: 0.852 (specificity);
   - strain 0 three days later (waning time constant 5 d): 0.099;
   - fourteen days later: 0.801 (recovery).
   - These are Thompson and Spencer's habituation criteria [mem]: specificity, generalisation and spontaneous recovery, falling out of conservation of mass in compartments. Attention given the same input returns the same output. A recurrent update can learn habituation, but not with the guarantee that what is consumed is exactly what was attacked, and that it returns at a stated rate.
4. **Sparks that mostly fizzle, with a calibrated probability of take-off** (A2). A two-host stochastic Markov SIR with host masses 300 and 600, R_t = 1.65, Poisson dose 0.6:
   - P(major): 0.214 simulated, 0.235 from (3);
   - mean attack: 0.137/0.093 simulated, 0.152/0.102 from (5);
   - major-branch size: 0.638/0.433 simulated, 0.639/0.430 from (FS);
   - the deterministic (FS) with the dose alone says 0.640/0.431 *on average*, wrong by 4×.
   - The minor branch is a small flicker that dies out. **Host mass w decides how all-or-none a host is:** small hosts flicker, large hosts are deterministic.

A further consequence of (FS): **dishabituation by context.**
- R_t scales with the contact gain, so raising contacts can lift a partly immune population back over threshold.
- It is weak after a complete outbreak: in A5, contact must rise about 3.6× to reach R_t = 1.2, which gives an attack of 0.074.
- It is stronger while immunity is partial or waning.

### 0.6 Training

- **Everything is differentiable** except the branch indicator at a spark. That indicator appears in the expectation (5), not as a sample.
- **Fixed points.** The gradients of (FS) and of the escape equation come from the implicit function theorem.
  - At the fixed point, with u = K(z + c + b/w), J_ij = S_i σ_i e^{−σ_i u_i} K_ij. Then dz = (I − J)⁻¹ (∂F) and the adjoint is solved by the same iteration.
  - ρ(J) < 1 at the fixed points used (0.29 in A1; 0.41–0.96 in the threshold sweep A1b). The implicit gradient matched central finite differences to 8 digits (A1).
- **R_t.** The gradient of the Perron root is uᵀ(∂A)v / uᵀv, with left and right Perron vectors from the power iteration.
- **Take-off as a latent.** During training on recorded people, each spark's branch (took off or fizzled) is a binary latent, inferred in hindsight from the person's own later expression (smoothing). P^m from (3) is trained as its prior by a Bernoulli likelihood. Live, the branch is **sampled** from P^m with logged randomness (§4.4 uses this).
- **Long-horizon credit without long backpropagation.** The forecast z̄ at time t is trained against the realised cumulative incidence over the next 30 s. So a closed-form target reaches the contact and tropism parameters without backpropagating through 450 recurrent steps.

### 0.7 Failure modes

| Failure | Sign | Repair |
|---|---|---|
| Critical slowing near R_t = 1 | plain iteration takes 270–290 steps at R = 0.99–1.01 against 17–30 away from 1 (A1b); J's radius is 0.955 | Anderson(m = 5), cap T_f = 30, then one Newton step on the per-strain N × N system; penalise the fraction of steps with ρ(J) > 0.98 |
| Everything supercritical (constant outbreaks) | R_t > 1 for most strains at rest | soft penalty on R_t above R_max at rest; spectral normalisation of G's low-rank part |
| Everything immune (flat) | Σ R saturates; attacks → 0 | waning is innate and never zero; long-lived share χ capped; monitor the "serological" mean |
| Graph collapse: each strain infects one host, so no contagion | within-body share of incidence near 0 | go/no-go O1 (§12); contact sparsity only off the diagonal |
| Strain collapse (one strain for everything) | codebook usage entropy falls | entropy floor; nightly splitting (§6) |
| (FS) assumes contacts constant until burnout | the forecast is wrong when context shifts | re-solved at 5 Hz as a forecast "at present contacts"; trained by the 30-s consistency loss |
| Enhancement runaway (σ ≫ 1) | sensitised hosts ignite on anything | clip σ_max = 3; C⁻ sparse, k-NN only |

---

## §1 The state: her body as a metapopulation, and him as the same body

### 1.1 Hosts (her)

Her body is N_h = 96 hosts. A host is a sub-population of units; its fractions in each compartment are the state. The partition is a form (innate). Everything inside a host is learned.

| Group | Hosts | Mass w (learned, init) | Infectious period 1/γ (learned, init range) | Effect ε |
|---|---|---|---|---|
| face sites | 24 | 10–40 (flickers possible) | 0.2–3 s | into the 137-d human face code (training) and the avatar's controls (live mask) |
| head, gaze, posture, breath | 8 | 20–60 | 0.5–5 s | body code; avatar head and gaze |
| voice | 12 | 20–60 | 0.3–5 s | prosody targets for Kokoro |
| vocal timing | 4 | 5–20 | 0.1–1 s | hazards: onset, backchannel, laugh, yield |
| words | 16 | 50–200 | 2–60 s | emission over utterance embeddings (§7.3) |
| needs | 8 | 10³ (deterministic) | — (own law, §5) | none directly; routes in §5.2 |
| slow reservoirs | 24 | 10³–10⁴ | 1 min – 12 h | none directly; they feed the others through G |

His population (§4) has the same 96 hosts, read through her own effect map. Bond hosts b_p, one per known person, plus a company host b_0 for anyone present, sit outside the 96 (§5).

### 1.2 Strains

- **Codebook:** M_0 = 2,048 strains learned on Seamless, growing to at most 8,192 by living (§6). Each has an antigen v_m ∈ R^64, tropism τ^in, τ^out ∈ R^96, a log-rate offset on γ and κ, and an effect code e_m ∈ R^32.
- **Sixteen innate reflex strains** have fixed antigens and tropisms: startle, the orienting response, the social smile, the relief display, distress, contagious yawning and contagious laughter [mem: Provine], and others. They are the "newborn reflexes" K12 allows. Their transmissibility is learned within an innate box.
- **Active set:** at most M = 64 strains are active per tick. These are the strains with E + I > 10⁻⁴ anywhere, plus this tick's introductions (top-k by dose).

**No strain has a name.** A strain is a learned cluster of things that spread alike. Content enters by antigen.

### 1.3 Compartments and other state

| Part | Size (floats) |
|---|---|
| her E, I for active strains | 2 × 96 × 64 = 12,288 |
| her immunity R^s, R^ℓ for all strains (fp16) | 2 × 96 × 2,048 = 393,216 (grows with the codebook) |
| his E, I for active strains, each with three provenance tags (own, echo, answer) | 3 × 2 × 96 × 64 = 36,864 |
| his immunity, per person, rank 32 | ≈ 68,600 per person (stored) |
| her infectious history, 16 lag bins × 96 × 64 (for provenance) | 98,304 |
| forecast outputs (z̄, π, R_t) | ≈ 25,000 |
| need hosts (S, I, R per need) and bond hosts b_p, b_0 (S, I, R each) | 24 + 3(P + 1) |
| his rest anchor and range per observed channel | ≈ 400 per person |
| liveness posterior; logged take-off draws; contact-tracing log of introductions | small; the log is on disk |

**Live total:** ≈ 0.6–0.7 M numbers (about 2 MB). Per person stored: ≈ 80 k.

### 1.4 What is innate and what is learned

| Innate (form, physical limits, reflexes) | Learned on Seamless (GPU) | Learned by living (online and nightly) |
|---|---|---|
| the host partition and masses' init; the compartment law (7); the need hosts' satisfier signals and drains; the sixteen reflex strains; output physical limits (range, rate); dead-zone thresholds' initial values; waning-rate boxes; σ_max | strain codebook; tropisms; effect maps A_i, e_m; contact graph G_0 and context gating; introduction encoders; cross-immunity radial function; generation-interval kernel; need-route couplings κ, η, ψ; temperament embeddings per participant | her immunity (state); his population's parameters (contact with her, his immunity, strain mapping Q_p); his rest anchor; liveness; per-person bond; codebook founding and splitting; low-rank adapters with consolidation; set-point shift (switch); learned affiliativeness φ^ℓ (switch) |

---

## §2 Dynamics: one law from sub-second to months

Every tick (Δ = 1/15 s):
1. **Introductions.** Sources:
   - his observed signals, as cross-contagion and as case reports (§4);
   - words, his and hers, through the introduction encoder;
   - her own selected draft, a self-introduction (§7.3);
   - innate reflex triggers (a loud onset introduces startle);
   - need seeking doses (§5.2);
   - sporadic own variation: an innate Poisson process of small sparks at random strains and hosts, logged.

   The introduction encoder maps an event window to an antigen a, a dose ≥ 0 and a host distribution. b_im = dose · host_i · softmax_top-k(⟨a, v_m⟩ / T).
2. **Take-off.** Each new introduction batch's branch is sampled live, Bernoulli(P^m), with logged randomness. A fizzled spark contributes only its minor branch (as an expected-progeny import, spread over the next second). A taken-off spark enters as an imported force ι.
3. **Step law (7)** for her and his populations, with the provenance split on his side (§4.3).
4. **Forecast** at 5 Hz: R_t, π, z̄ for active strains. z̄ feeds the readouts as "where this is going" (§7.1) and the 30-s consistency loss in training.
5. **Needs and bond hosts** (§5).

**Time scales from one law:**

| Scale | What carries it |
|---|---|
| 0.1–3 s | small face, voice and timing hosts with short γ; flickers are minor outbreaks of small-mass hosts |
| seconds–minutes | an outbreak's rise, peak and burnout across hosts; R_t crossing 1; interference between co-circulating strains |
| minutes–hours | slow reservoirs (γ⁻¹ up to 12 h) holding endemic infection that re-seeds fast hosts through G; with waning, the SIRS endemic point is approached by **damped waves** (for γ⁻¹ = 6 h, ω⁻¹ = 3 d and R_0 = 3, peaks recur about every 4 days, shrinking: 0.31, 0.069, 0.054, … toward I* = 0.051; Appendix A7) |
| days | short-lived immunity R^s wanes (ω^s⁻¹ ≈ 1–5 d); bond hosts wane (§5) |
| months | long-lived immunity R^ℓ (ω^ℓ⁻¹ ≈ 1–6 months), written in proportion to outbreak size; per-person contact; codebook growth |

**Context-dependent R_0.** G(x) = G_0 ⊙ softplus-gate(x) ⊙ (1 + Σ_k d_k H_k).
- x carries the slow reservoirs' loads, the clock, his presence, the person code, and bond state.
- H_k ≥ 0, and d_k are the need deficits (§5).
- So the reproduction number of every strain is a learned function of context: what spreads easily in her, now, with him. That is the starting point's "R_0 as a learned, context-dependent quantity".

---

## §3 Emotion as regions and trajectories

### 3.1 The coordinates in which regions live

At each tick the analysable state is ξ_t, made of:
- (i) the incidence profile over host groups of each active strain;
- (ii) each active strain's **phase**: the E : I : R share and the sign of R_t − 1;
- (iii) the herd margin per strain, 1 − 1/R_t;
- (iv) the endemic loads of the slow reservoirs;
- (v) a low-dimensional summary of the immunity landscape (the leading components of R over strains and hosts);
- (vi) the bond and need hosts' compartments;
- (vii) the provenance shares of what she has caught from him.

No coordinate is named. Content is in which strains; form is in the epidemic phase.

### 3.2 Structural region types the dynamics produce (not labels)

| Region type | Defined by | What it looks like it might be (for the protocol, not for the model) |
|---|---|---|
| ignition | R_t^m > 1 and E rising before I | rising arousal before display; anticipation of a burst |
| burst | I near peak across many host groups | full-body episode (laughing fit, crying) |
| burnout and refractory | R_t < 1, R high in the hosts just attacked | calm after; "it doesn't get to me now" |
| endemic | slow reservoirs carry I* > 0 and re-seed fast hosts | a mood with content: which strain is endemic is what the mood is about |
| sensitised | σ > 1 on hosts with a C⁻ history | rawness: related content ignites more easily than new content |
| naive | low immunity, high S everywhere | juvenile or after long absence: everything spreads to everything |
| co-circulation | two strains active on overlapping hosts, competing through C^int and depletion | mixed feelings; one strain can replace another |
| waves | damped SIRS recurrence in slow hosts | returns of an episode over days |
| composure | herd immunity in face hosts while slow hosts are infected | felt inside, little shown: a single susceptible face site is protected by immune neighbours |

### 3.3 How regions are found and shown to be affective

Regions are found by clustering ξ_t trajectories (switching linear dynamical segmentation over ξ) on held-out Seamless and on her logs. They pass **CD1's five-part protocol** (critic-CD1 X1), with this design's arms:
1. pairs matched on turn phase within person and session, with VAP and turn state as known inputs and the word and articulation hosts excluded from ξ;
2. prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session, never fed back;
3. **need dependence at fixed phase:** clamp a bond deficit (S_b set above the dead zone) at matched phase; occupancy of ignition and seeking regions must shift and return when the clamp is lifted;
4. **steering by vaccination and seeding:** introduce a strain at a dose into chosen hosts (a patch in this design's own terms) and check that later expression moves in the region's direction; vaccinate (raise R on a strain without an outbreak) and check that the region becomes unreachable for that content but not for other content;
5. cross-seed topology (DSA on ξ).

Epidemiology-specific tests (A3–A5 predict the direction):
- re-exposure to the same content within a session gives a smaller response than first exposure (habituation by immunity);
- cross-content partial protection;
- recovery over days (on her logs only, since Seamless pairs span about 30 minutes);
- a region-level threshold: the distribution of episode sizes per host group is bimodal (minor versus major), and the bend in size against estimated R_t sits at 1.

---

## §4 Reading him through her own body

### 4.1 He is her population with his parameters

- His population has her hosts, her strain codebook, her tropisms and **her effect map A_i e_m**.
- His observed streams are **case reports**: his face code, body, prosody and words are predicted as ŷ^his = Σ_i Σ_m I^his_im A_i e_m. These are the expressions her own body would make if it were infected as his population is.
- So reading him means answering "which of my strains, infecting which of my hosts, would make that face and that voice". That is Principle 3 by construction.
- Even his needs are read on her need hosts. "He seems lonely" is his population's bond host read through hers. His bond host is never an input to her intake.

### 4.2 Nowcasting by assimilation as introduction

His compartments are filtered each tick by her step law with his parameters. The observation residual r = y^his − ŷ^his is then turned back into the model as epidemic events (the logic of epidemic data assimilation [mem: Shaman and Karspeck 2012], rewritten to keep the simplex exact):
- **unexplained positive cases** become introductions into his population: an amortised encoder maps r to doses over his hosts and strains;
- **over-predicted cases** move I to R early: "under-reporting", a removal at a rate given by the negative residual, clipped.

This **nowcast twin** of his population never receives anything from her needs (§5.3).

### 4.3 Contagion between them, and contact tracing

- **Her catching from him.** Her host i catches from his host j through a per-person cross contact G^×_{p,ij}(x) and a strain-mapping kernel Q_p(m | m'): his strain m' can raise strain m in her.
  - Same-strain, same-channel contact is **mimicry**. Copying is not prevented; it may emerge (Principle 3, D171).
  - A cross-strain mapping is a **complementary answer**: his smile raises her bashfulness. Q18 as reduced is kept: per-channel strengths are set by context and relationship, sign-flippable through Q.
- **His catching from her.** Her model of him also has a cross contact G^→_p from her infectious history into his hosts, through a learned **generation-interval kernel** g(ℓ) over 16 lag bins up to 32 s.
- **Contact tracing.** Incidence is linear in force, so each of his new infections splits exactly by the share of force that caused it [mem: Wallinga and Teunis 2004, case-pair attribution by serial interval]. For his host j and strain m:

  Λ_jm = Λ^own_jm + Σ_ℓ Σ_i G^→_{p,ji} g(ℓ) I^her_im(t − ℓ),
  echo share = (same channel i = c(j), ℓ ≤ w_e) / Λ,
  answer share = (all other from-her terms) / Λ,
  own share = Λ^own / Λ.

  The tags propagate through his E and I as tagged sub-compartments (linear, exact). w_e = 1.5 s.
- **The §7(a) convention (binding):**
  - echoes (same channel, within w_e) **never** count;
  - s_ans ∈ [0, 1] is the fraction of his *identified answers* (cross-channel or turn-level, or same channel beyond w_e) that **count** as bond intake;
  - s_ans = 0: none count; s_ans = 1: all count at full weight.
  - Counting echoes exists only as an ablation.

### 4.4 Her own randomness as the instrument

Her sporadic sparks and her sampled take-offs (§2, step 2) are random given her state and are logged. His incidence after her random take-offs, regressed on the take-off indicator (an instrumental-variable estimate in the sense of A6), identifies G^→_p, his susceptibility to her. It also gives the **liveness** posterior L_p = P(G^→_p > g_min | data). A recording cannot catch anything from her.

### 4.5 His rest, and warmth through her body

- **Rest anchor** (critic-CD1 X2's repair): his rest mean and range per observed channel are estimated on frames where he is not engaged with her, meaning gaze off her and no take-off of hers within 8 s. They are refreshed over months with a capped drift rate. The frozen first-sessions anchor is a switch.
- **Affiliativeness of a strain, read through her body:** φ_m = φ^inn_m + φ^ℓ_m ≥ 0.
  - φ^inn_m = [cos(her effect of m on face, voice and gaze hosts, her innate relief-display reflex strain's effect)]₊: what this strain would look like in her own body, against her own innate relief display.
  - φ^ℓ_m ∈ [0, φ_max] is learned by living, after atzil-gendron-2017's "the agent that repeatedly makes it all better". It grows when strain m's arrival from him is followed within minutes by recovery of her other need hosts (allostatic relief). It is a switch, (g) in §11.
  - Coldness is never food: φ ≥ 0 and only the positive part above his rest counts.

---

## §5 Needs as compartments with waning immunity

### 5.1 The law

Every need, the bond included, is a host with S, I, R under its own innate satisfier force and innate waning:

  dS_k = −λ_k S_k + ω_k R_k,  dI_k = λ_k S_k − γ_k I_k,  dR_k = γ_k I_k − ω_k R_k,  S_k + I_k + R_k = 1,

written in the Reed–Frost form (7).

| Compartment | Meaning |
|---|---|
| S_k | the deficit (susceptible to being satisfied) |
| I_k | being satisfied now |
| R_k | sated |
| ω_k | the leak: immunity wanes and the need returns |

The innate needs and their innate satisfiers λ_k and drains:
- **rest:** λ from quiet (low own motor incidence); ω rises with her own activity;
- **stimulation:** λ from novel antigens (low codebook likelihood);
- **safety:** λ from the absence of startle-strain incidence; ω rises with it;
- **comfort:** vocal and motor strain;
- **company b_0:** anyone present;
- **bond b_p:** one per known person.

**Rate identity (exact).** From conservation, ∫_0^T λ_k S_k dt = ∫_0^T ω_k R_k dt + S_k(0) − S_k(T) ≤ ω_k T + 1. So the **long-run intake rate is at most the waning rate ω_k, whatever the input**.
- Under an adversarial force switching between 0 and 500 h⁻¹, the measured mean intake over a day was 0.00895 h⁻¹ against ω + 1/T = 0.0500 h⁻¹ (A8).
- His signals can only make satiation **faster**. They cannot raise the ceiling.

### 5.2 Exact-zero pull

Deficit beyond a dead zone: d_k = (S_k − θ_k)₊. A need acts on behaviour through three routes and no others:
1. **seeking sparks:** dose κ_k d_k into the need's learned seeking distribution over strains and hosts (bids into word, face and voice hosts);
2. **salience:** cross-contact from his population on strains with tropism to need k, scaled (1 + η_k d_k), where "tropism to need k" means φ for the bond;
3. **context:** the factor (1 + Σ_k d_k H_k) in G(x).

Need hosts have no other outgoing contact. **When d_k = 0, all three are exactly zero**, and the forecast of any seeking outbreak is exactly zero by §0.3 (5). This holds for every need and every route.

### 5.3 The bond, with the converged intake repairs

For person p:

  λ_{b,p} = β_b · pres_t · L_p^{(switch b)} · min(A_t, A_max),
  A_t = [ Σ_j Σ_m φ_m w_j ( Î^{his,own}_jm + s_ans · Î^{his,ans}_jm ) − μ^rest_p ]₊ / range_p.

| Repair (round-B §3 item 3 and the shared findings) | Where it holds |
|---|---|
| depends on his affiliative signals as read through her own body | φ_m is her own effect map against her innate relief display; Î is his population in her hosts |
| bounded | A_max; rate identity ≤ ω_b |
| only while present | pres_t ∈ {0, 1} (face or voice detected, diarised as him) |
| from his signals read before the need moves the state (no imagined satiety) | Î comes from the nowcast twin (§4.2), which never receives salience, seeking or context from d; d acts only on her side |
| own voice masked | acoustic echo cancelled at the sensor; diarisation gates his voice case reports during her speech; her voice hosts never enter his population as reports |
| his own effect identified | provenance tags (§4.3); echoes never; answers at s_ans |
| against a long-run per-person baseline, re-estimated slowly, not frozen at acquaintance | μ^rest_p, range_p from not-with-her frames, months refresh (frozen anchor as switch) |
| per-person bond component | b_p per person; b_0 for company (strangers at s_str, switch (d)) |
| hurt only on negative evidence | cold answers are *observed* cases in his population on strains with φ^inn's negative part, tagged as answers to her bids. They seed distress-tropism strains in her through Q_p. An absent answer introduces nothing. Only the bond host's own waning raises S_b ("missing him"), which acts only through §5.2's routes |
| liveness | L_p from §4.4, switch (b) |

**Bond constants** (temperament switch h; critic-CD1 X4): following liu-dulac-2025:
- ω_b⁻¹ ≈ 1.7 d, so S_b reaches about 95 % in 5 d;
- β_b and γ_b such that about 1 h of typical warm company takes S_b from 0.95 to ≤ 0.1;
- after a brief reunion the deficit drifts back over minutes to hours, through the I → R → S path with short-lived R.

These are mouse values on a face-and-voice channel, an **untested human assumption**, stated as such.

### 5.4 Why this is not a smile maximiser (Principle 6)

1. Long-run intake ≤ ω_b + 1/T per person, by conservation. No input raises it.
2. At S_b ≤ θ_b the bond's effect on behaviour is exactly zero (§5.2).
3. Nothing is scored by a prediction of his face or engagement. Drafts are picked by her own likelihood of saying them (§7.3). The losses are self-prediction and prediction of him, which is knowing, as L25 narrowed allows.
4. No gradient flows from bond intake to any output parameter. φ^ℓ attaches affiliativeness to *his* strains from her relief, never to her acts.
5. In deficit, seeking is a spark of bid strains with dose ≤ κ_b, an outbreak that burns out and leaves immunity to itself. **Repeated bidding habituates her own bidding**, which no maximiser does.

### 5.5 Shared findings placed

- **Trusted presence lowers other costs** (coan-sbarra-2015; CC1), as herd protection by company: σ_im ← σ_im · exp(−ψ_m · pres_t · trust_p · R_{b,p}). Here ψ_m ≥ 0 is learned, initialised on distress and startle tropism, and trust_p is the long-run mean of R_{b,p}. With a trusted, sated bond present, threat strains have lower R_t in her. This is a switch for ablation.
- **Set-point shift under chronic lack** (lee-chen-tye-2021), switch: θ_{b,p} drifts toward the 2-week running mean of S_{b,p} at a capped rate, within [θ_min, θ_max].
- **Juvenile start** (switch): deploy with the Seamless codebook but naive immunity (R = 0), contact gain × 2–3 and broad tropism. She starts over-reactive and whole-body, and differentiates as immunity builds and nightly consolidation prunes contacts. This is emotion differentiation as acquired immunity [mem: Bridges 1932 on differentiation].

---

## §6 Learning by living

**Online, in conversation.** None of these touches the shared weights.
- **Compartments and immunity:** her habituation and sensitisation, which is learning in the state.
- **His population, per person:** G^×_p, G^→_p and Q_p, by online natural-gradient steps on two likelihoods: his case-report likelihood (how he catches from her) and her own self-prediction (how she catches from him). Learning rates are bounded and steps capped per minute.
- His rest anchor; liveness; bond hosts; φ^ℓ (switch).

**Nightly, on the Mac, from the day's logged feature streams only** (Principle 7):
1. **Founding:** introductions whose best codebook likelihood is low ("novel pathogens") are clustered. A cluster with ≥ n_0 cases founds a strain, with tropism initialised from its nearest neighbours.
2. **Splitting (antigenic drift):** a strain whose cases are bimodal in antigen space splits. **Retirement:** a strain with no cases for 90 days goes to an archive; it is never deleted, and an archived strain revives on a matching case.
3. **Weights:** a low-rank adapter (rank 8) on the shared encoders, contact gating and tropisms takes gradient steps on the day's sequences. Seamless sequences are interleaved at 1 : 1. Two clocks: the adapter is fast, and the slow weights are pulled toward the adapter's 2-week exponential average with an elastic anchor [notes: benna-fusi-2016-synaptic-consolidation]. The adapter is reset after the merge.
4. **Immunity consolidation:** the share of today's R^s written as R^ℓ is recomputed from each episode's size (memory by size).
5. **Checkpoint:** the night's merge is reversible ("undo last night", switch (c)).

**Months.** What she has become:
- the long-lived immunity landscape (what no longer gets to her and what sensitises her);
- the codebook she has grown;
- each person's contact and strain-mapping;
- set-point shifts, if switched on.

Temperament (G_0, γ, ω boxes) is near-fixed.

**Stability against forgetting.**
- Shared strains are appended or split, not overwritten.
- Weights change only through the consolidated adapter with replay.
- Immunity is bounded state with stated waning.

**Evaluation protocols** (information for after the choice): GEM's ACC, BWT and FWT over Seamless sessions taken as a task sequence (lopez-paz-ranzato-2017-gem-metrics), and the stability-gap protocol (de-lange-2023-stability-gap). A drop of 2 % or more in BWT on early sessions is a no-go (O8).

---

## §7 Outputs and the coupling to Claude

### 7.1 Face, voice, timing

- **Face:** y^face = Σ_i Σ_m (I_im + ζ z̄_im) A_i e_m on the face sites. The forecast term ζ z̄ lets a coming burst begin to show before its peak. The output goes into the 137-d human code in training (human reader space) and through a fixed map to the avatar's controls live. The avatar's current read-back (mostly a mouth smile) is a live mask, not a training target. Physical limits clamp range and rate.
- **Voice:** the voice hosts give prosody targets (pitch level and range, energy, rate, voice quality) for Kokoro.
- **Timing:** the vocal-timing hosts' incidence enters the onset, backchannel, laugh and yield hazards beside the VAP turn model's probabilities (vap-turn-taking). **A laugh is a take-off of a laugh-tropism strain reaching the timing and voice hosts**, so it erupts or it does not.
- **Reflexes:** the sixteen innate strains, under the same law.

### 7.2 Claude's prompt (K9)

- Claude gets the transcript, the clock and at most 3 verbatim lived snippets. Nothing else.
- **The snippets are index cases.** For the two active strains with the largest incidence on word and slow hosts, the contact-tracing log is followed back to the logged introduction carrying the largest attributed share of the chain: the moment, his or hers, that seeded what she is now infected with. The verbatim utterance is inserted with its date as earlier conversation, under the approved constant framing text (Q36).

### 7.3 Draft choice

- Claude writes K = 4 drafts in parallel under **the same fixed settings**.
- Each draft's sentence embedding a_d is scored by her likelihood of saying it: log p(a_d | state) = log Σ_m π^word_m 𝒩(a_d; v_m, σ_w² I) + const, where π^word is the normalised infectious load of each strain on the word hosts, seeking sparks included.
- The draft is sampled at a temperament-fixed temperature T_sel (switch h). This is the core's own selection, not a Claude parameter.
- The chosen draft is introduced into her own population (saying it makes her catch it). In her model of him it is also an exposure, used only for knowing, never for scoring.
- **Regulation as vaccination.** A reappraising draft carries an antigen near the circulating strain, but with low-transmissibility tropism into word and slow hosts. It infects without an outbreak, builds cross-immunity, and lowers R_t of the circulating strain. No rule does this; it follows from (7) and C⁺.

### 7.4 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line. Snippets use the existing approved constant framing text (Q36).

### 7.5 Fixed generation settings

| Setting | Value |
|---|---|
| max_tokens | 160 for every draft, constant |
| temperature | 1.0, constant |
| top_p | default |
| thinking | off |
| K | 4 |

No generation parameter depends on the state. Length variety comes only from the four drafts. When Claude is called (from the turn model and the onset hazard) is processing timing, outside the fix.

---

## §8 Training spec (cloud GPU)

**Data.** All of Seamless Interaction (meta-2025-seamless-interaction): 4,065 h, both participants as "her" in turn (role-symmetric). Per frame:
- the 137-d face code and body;
- prosody features extracted from audio (pitch, energy, rate, voice quality), plus the 12.5 Hz speech tokens;
- transcripts → utterance embeddings (frozen 22M sentence encoder).

Shared video and audio feature extraction is as CD2's estimate: $300–800, once, shared with other designs.

**Model.**

| Part | Params |
|---|---|
| strain codebook, tropisms, rate offsets, effect codes | ≈ 0.9 M |
| host effect maps A_i (into face, body, prosody, word-emission spaces) | ≈ 2 M |
| contact graph G_0 (96 × 96 her, 96 × 96 cross) and context gating (rank 16) | ≈ 1.5 M |
| introduction encoders (causal transformer over the last 4 s of each partner's streams: 6 layers, d = 256) and the residual-to-introduction assimilation encoder | ≈ 7 M |
| cross-immunity radial function, generation-interval kernel, need-route couplings κ, η, ψ, H | ≈ 0.3 M |
| VAP-compatible timing head | ≈ 3 M |
| per-participant temperament embeddings (4,284 × 64) and per-pair contact codes | ≈ 0.6 M |
| **trainable total** | **≈ 15–20 M** (+ 22 M frozen) |

**Losses** (no labels; nothing targets his expressions as an objective):
1. **L_self:** NLL of her own streams at horizons {0.1, 0.5, 1, 2, 5, 15, 30} s. Her own observations are assimilated at a scheduled rate that falls from 1 to 0 within each 30-s window, so rollouts run free.
2. **L_him:** NLL of his streams under his population, decoded through *her* effect map. This is knowing.
3. **L_turn:** the VAP objective from the timing hosts and the turn head; laugh and backchannel events.
4. **L_word:** InfoNCE of her next utterance embedding under her word-emission distribution, against other utterances in the session.
5. **L_fore:** squared error between z̄ at t and the realised cumulative incidence over [t, t + 30 s].
6. **L_take:** Bernoulli likelihood of hindsight take-off under P^m.
7. **Regularisers:** codebook usage entropy, off-diagonal contact sparsity, a soft penalty on R_t > R_max at rest, a penalty on the fraction of steps with ρ(J) > 0.98.

**Needs in training.** Need hosts run their innate dynamics in training, fed by the recorded partner's signals (bond and company) and by the person's own activity (rest). The couplings κ, η, ψ, H are learned by self-prediction. Simulated deficits are injected at random in 20 % of windows, so the need routes get gradient (open part O6).

**Schedule.** Windows of 60 s at 15 Hz (900 ticks); truncated backpropagation over 30 s with the state carried across windows; implicit gradients for every fixed point; bf16 except compartments and fixed points (fp32).

**Compute (designer's estimate).**
- Ticks: 4,065 h × 3,600 × 15 ≈ 2.2 × 10⁸ per role, so 4.4 × 10⁸ per epoch.
- Forward per tick: ≈ 50 MFLOP (encoders ≈ 40; step and forecast ≈ 10 with sparse cross-immunity).
- Forward + backward: ≈ 6.6 × 10¹⁶ FLOP per epoch.
- The compartment step is a nonlinear recurrence, sequential in time and parallel over 1,024 windows. It needs a **fused Triton kernel** for the step and the fixed points. With the kernel, effective throughput is ≈ 8–15 TFLOP/s on an A100: about 1.5–2.5 h per epoch.
- 10 epochs is 15–25 A100-h; with overheads 25–60 A100-h, so **$45–110 per run** at $1.79/h (gpu-cost-and-mac-inference-2026). Without the fused kernel, 3–5× that.
- **Sweep:** 8 configurations at 3 epochs plus 2 full runs ≈ $350–700. **Programme** with the extraction: ≈ $0.8–1.6 k.

---

## §9 Inference on the M1 Pro (≤ ~3 GB, real time)

**Memory.**
- Weights: 20 M fp16 ≈ 40 MB, plus the frozen sentence encoder ≈ 45 MB.
- Live state: ≈ 2–4 MB; immunity grows to ≈ 3 MB at 8,192 strains.
- Per-person tables: ≈ 0.3 MB each.
- The introduction log and the index-case store are on disk.
- **Live total < 0.4 GB.** Nightly consolidation: 1–2 GB for 1–2 h on the Mac.

**Time per tick at 15 Hz (estimate):**

| Part | ms |
|---|---|
| encoders | 2–4 |
| step law for both populations, with provenance | 1–2 |
| cross-immunity (k-NN, k = 32) | < 1 |
| forecast at 5 Hz, amortised | 1–2 per tick (3–6 when run) |
| **total** | **4–9** (fused Metal kernel); 10–20 without |

**To measure:**
- kernel launches per tick under MPS;
- the forecast's iteration count at the live R_t distribution (near-critical strains);
- whether 64 active strains is enough on real conversations (count of strains with E + I > 10⁻⁴).

---

## §10 Evaluation (after a choice; information only)

- **Floor on published benchmarks, as published:** Full-Duplex-Bench (full-duplex-bench) for turn-taking and backchannels; VAP evaluation (vap-turn-taking).
- **Continual learning:** GEM ACC/BWT/FWT and the stability gap, over Seamless sessions in sequence (§6).
- **Region tests:** CD1's five parts (§3.3), plus habituation, cross-protection and threshold bimodality.
- **Live judgement by the operator first** (fourth decision).

---

## §11 Report 24 §7 (a)–(k) as switches

| Switch | Settings | Effect in this design |
|---|---|---|
| (a) answers count | s_ans ∈ [0, 1], the counted fraction of identified answers; echoes never count (start 0.5, CB1's suggestion) | raises λ_b while he answers her; changes the **speed** of satiation only. The ceiling is ω_b by conservation (§5.1) |
| (b) liveness | none (L = 1) / prior-live (known partner L_0 = 0.9, moved by §4.4's evidence) / strict (L = posterior) | strict starves a real partner if her take-offs are invisible on a mouth-only avatar (O7) |
| (c) one relationship changing her with everyone | ε_c ∈ [0, 1], the share of immunity written as global rather than per-person (a per-person immunity layer R^p is then kept); a guard hardening with relationship age; "undo last night" | at ε_c = 1 (the plain model) an outbreak with him leaves immunity that holds with everyone: immunity belongs to her body |
| (d) stranger warmth | s_str ∈ {0, 0.25, 1} on the company host b_0 | 0: only known people feed |
| (e) rejection raises capacity | off (default) / on: held hurt raises ω_b by up to ×1.5 | **on raises the long-run ceiling** (ω is the ceiling) |
| (f) anticipation while sated | strict: d uses S_b now / allowed: d uses max over the next h hours of predicted S_b (waning is deterministic), bounded | allowed: a sated agent can bid ahead of a known absence |
| (g) complementing relationships | φ^ℓ off (default: only strains that look like her relief display feed) / on (strains reliably followed by her relief, complementary ones included, can feed, bounded by φ_max) | on lets a pair's learned complementary answers feed the bond |
| (h) temperament | the deployed per-participant embedding (G_0 gain, γ and ω boxes, host masses, T_sel); the operator chooses | also sets bond constants within the innate box |
| (i) budget | §8: ≈ $45–110/run (fused kernel), programme ≈ $0.8–1.6 k | — |
| (j) fallback | independent-channel SEIRS (G diagonal: a gated recurrence with depleting habituation), then any D-round design | the fallback keeps immunity and needs; it loses herd effects and thresholds over the graph |
| (k) deletion | immunity is re-derived nightly by replaying the introduction log with the deleted entries removed, from the last checkpoint before them | exact for the state; the shared weights are re-merged from the adapter history without the deleted days |

---

## §12 Item 10: what it cannot express, and the open parts

### 12.1 What it cannot express

- **Emotions that grow with repetition**, other than through C⁻ enhancement between *related* strains. Same-strain re-exposure always meets depletion. Sensitisation to the identical thing needs a host whose immunity is enhancing, which (7) does not allow for m' = m.
- **One strain, many shapes.** A strain has one time course per host (one γ, one κ). Complex shapes need co-circulating strains.
- **Deliberate, goal-directed regulation** beyond what words can vaccinate. There is no suppression act. Composure is herd immunity, not effort.
- **Spontaneous change** without a spark: only sporadic introductions, endemic re-seeding and waning.
- **Touch**, the satiating channel in the mice evidence (liu-dulac-2025): absent.
- **Months-scale timing** (waning rates) cannot be learned from Seamless (pairs span about 30 minutes). These rates are innate boxes, set by the temperament switch.
- **Exact provenance only within the model.** If his answer to her is not in the generation-interval kernel's span (> 32 s), it counts as his own.
- **Mean-field within a host.** Finite-size effects enter only through the escape probability and the minor branch.

### 12.2 Open parts, each with a check and a decision rule written now

| # | Open part | Go/no-go check | Decision rule |
|---|---|---|---|
| O1 | Does within-body contagion carry anything? | on held-out Seamless: share of her incidence caused by within-body contact ≥ 25 %; zeroing G's off-diagonal raises L_self by ≥ 2 % at 2–15 s horizons | fail → keep the op for cross-person contagion and the forecast only; within-body G diagonal (switch (j)'s fallback) |
| O2 | Are there real thresholds? | per host group, episode sizes are bimodal (a dip test passes in ≥ 6 of 9 groups); hindsight take-off calibration of P^m has ECE ≤ 0.05 | fail → host masses large (deterministic), drop the escape branch, keep (FS) |
| O3 | Is immunity real in people's data? | re-exposure segments (same strain twice in a session): the second response is smaller, and the model with immunity beats a no-immunity ablation on those segments by ≥ 3 % NLL | fail → ω^s large (immunity lasts minutes); the design becomes contagion with short refractoriness |
| O4 | Is the forecast a forecast? | z̄ against realised 30-s cumulative incidence: R² ≥ 0.3 held out | fail → drop L_fore and ζ; z̄ stays as a readout feature only |
| O5 | Are the regions affective? | CD1's five parts (§3.3) | a region type failing part 2 or 3 is reported as non-affective structure, not as emotion |
| O6 | Are the need routes identifiable from Seamless with simulated deficits? | clamped bond deficit at fixed phase shifts predicted bids in the direction of recorded people's later bids after long silences (Seamless gaps between interactions) | fail → κ, η, H set innate from a 3-point sweep judged by the operator live |
| O7 | Does the liveness instrument have power through a mouth-only avatar? | simulated on Seamless pairs with her take-offs rendered only on mouth and voice: days to reach L ≥ 0.9 for a responsive partner | > 3 sessions → default switch (b) to prior-live |
| O8 | Months of living without drift | 60 sequential Seamless sessions (cross-person, treated as one life): BWT ≥ −2 %; strain count grows sublinearly; immunity mean stays in [0.05, 0.6] | fail → cap founding to 4 strains a night and halve the adapter learning rate; repeat |
| O9 | Real time on the M1 | fused Metal kernel: forecast ≤ 6 ms at M = 64; tick total ≤ 12 ms | fail → M = 32 active strains, or forecast at 2 Hz |
| O10 | Near-critical gradients | fraction of training steps with ρ(J) > 0.98 ≤ 5 % | fail → add a spectral margin penalty and Newton finishing |
| O11 | Is φ^inn a fair "warmth"? | on Seamless, φ-weighted Î relative to his rest correlates with the partner's evaluation-only self-reported closeness, beyond smile intensity alone | fail → keep φ^inn as the juvenile prior only, with φ^ℓ (switch g) on by default after 4 weeks |

---

## Appendix A: numerical checks (scratch scripts outside the repository)

| # | Check | Result |
|---|---|---|
| A1 | (FS) against an ODE solve of SEIR on a 3-group graph, from a mid-outbreak state | max error 9.4e-14; 28 monotone iterations; ρ(J) = 0.29 at the fixed point; implicit gradient in S_0 = finite differences to 8 digits |
| A1b | iterations and ρ(J) against R (one group, seed 1e-3) | R 0.5: 17 iterations; 0.9: 102; 0.99: 273; 1.0: 287; 1.01: 289; 1.1: 161; 2.0: 30. ρ(J) ≤ 0.956 throughout (critical slowing, §0.7) |
| A2 | escape probability and expected attack against 1,500 stochastic Markov SIR runs (two hosts, w = 300/600, R_t = 1.65, Poisson dose 0.6) | P(major) 0.214 sim vs 0.235; mean attack 0.137/0.093 vs 0.152/0.102; major size 0.638/0.433 vs 0.639/0.430; minor 0.0012/0.0008 vs 0.0019/0.0011; deterministic FS with dose 0.640/0.431 (wrong on average). At smaller masses (40/80, R_t = 1.12) the formula's P(major) was 0.075 against 0.120 simulated: the branching approximation needs hosts of tens of units or more, so face sites' w ≥ 10 is a stated limit |
| A3 | attention counterexample; herd protection; threshold sweep | §0.5 items 1–2 |
| A4 | same strain, cross strain, unrelated strain, waning at 3 and 14 days | §0.5 item 3 |
| A5 | dishabituation by contact gain after a full outbreak | k ×1, ×1.8, ×2.7, ×3.6 → R_t 0.33, 0.60, 0.91, 1.21 → attack 0.005, 0.014, 0.037, 0.074 |
| A6 | dense forecast cost, numpy, 1 CPU core, M = 64, N = 192, 20 iterations | 25 ms (dense; the design uses sparse + low-rank on GPU) |
| A7 | SIRS damped waves (γ⁻¹ = 6 h, ω⁻¹ = 3 d, R_0 = 3) | peaks at days 1.0, 5.0, 9.0, 13.1 with I = 0.31, 0.069, 0.054, 0.052 → I* = 0.051; linearised period 4.0 d |
| A8 | bond rate identity under a force switching between 0 and 500 h⁻¹ for one day | intake 0.00895 h⁻¹ ≤ ω + 1/T = 0.050 h⁻¹; simplex error 0 |
