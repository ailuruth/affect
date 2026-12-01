# IS-v2 round A, P5 (ecology and evolution): Niche Assembly, and the agent's state as an ecosystem

Designer P5, new-primitive group. Written 2026-12-01 under the designer brief (00-designer-brief.md), the primitive addendum (00-primitive-addendum.md) and both Addenda 2: aim for the boldest mechanism that can still be stated in equations, do not judge novelty, and mark open parts plainly. No other candidate or critic file was opened.

**Source tags.** [note] means read in this project, with the file under research/mechanism/notes/. [field] means standard ecology and evolution results used from the field's textbook knowledge and **not read in this project**: MacArthur's consumer–resource model and minimisation principle, Volterra–Lyapunov functions for Lotka–Volterra systems, adaptive dynamics (the canonical equation and evolutionary branching), seed banks, metacommunities and genetic assimilation. They are the starting material, not evidence. [checked] means checked numerically on a toy instance in this session (numpy, synthetic). [derived] means derived here.

**The idea in one paragraph.** Attention scores each key against a query and normalises. **Niche Assembly (NA)** is a different pooling operation, taken from community ecology. Input tokens are **resources** with a supply. Learned units are **species** with niches. Which species are present, and in what abundance, is the equilibrium of a consumer–resource community. Species that share food compete, and one that cannot break even is absent. This gives exactly-zero abstention, explaining away and conservation of supply. The equilibrium is the unique minimiser of an **ecological potential**, plus a skew-symmetric trophic part. Its flow is a positive, stable-by-construction recurrence, and the same potential, differentiated by the traits, is the rule by which niches evolve.

The internal state built on NA is an ecosystem:
- one regional pool of about 10⁴ species (traits learned on all of Seamless) and a seed bank of dormant ones;
- two patches over that pool: **the self patch**, fed by the agent's own body, words and interoceptive pools, and **the mirror patch**, fed by the partner's signals digested exactly as the agent's own;
- three trophic levels: fast grazers, slower predators, and an **apex level** that forages in both patches;
- needs as **chemostat inflows**: a need's deficit is a resource that only it supplies, so at satiation it supplies nothing, and the community is then identical to one without that need.

Emotion is **which assemblage lives here now**, and how it changes: succession, turnover and alternative stable states through the body loop. Learning by living is **evolution**:
- present species' niches drift (the canonical equation of adaptive dynamics, which equals gradient descent on the same potential);
- species with a broad diet branch;
- unused species go dormant in the seed bank instead of being overwritten;
- nightly, plastic traits are assimilated into slow ones.

---

## §0 The operation: Niche Assembly (NA)

### 0.1 Inputs and outputs

| Object | Shape | Meaning | Attention analogue |
|---|---|---|---|
| Z | M × d | resource tokens' features (any number M per call) | keys |
| s | M, ≥ 0 | each token's **supply** (how much of it there is) | none (attention discards magnitude after softmax) |
| U | N × d | species' **niche centres** (learned) | queries (N learned slots) |
| β | N | uptake bias (niche breadth offset) | – |
| m | N, > 0 | per-capita **maintenance cost** | – |
| ε | N, > 0 | self-limitation (intraspecific competition) | – |
| A_K, B_K | N × r | low-rank skew interaction, K = A_K B_Kᵀ − B_K A_Kᵀ (Kᵀ = −K) | – |
| ρ | N, > 0 | per-species rate, 1/generation time | – |
| V | N × d_v | species' **phenotypes** (what each species does) | values |
| n₀ (optional) | N, ≥ 0 | the previous community (warm start, i.e. the recurrent state) | – |

**Outputs.**
- n* ∈ ℝ₊ᴺ, the abundances: sparse, and possibly all zero.
- y = Vᵀn* ∈ ℝ^{d_v}, the community phenotype.
- R* ∈ ℝ₊ᴹ, the residual (unconsumed) resource per token, so R*/s is the **unexplained fraction** of each token.
- Π ∈ ℝ₊^{N×M}, the flow plan: how much of token k species i eats.
- g* ∈ ℝᴺ, every species' **invasion fitness**, including absent ones.

### 0.2 Equations

**Uptake** (computed like attention logits, exponentiated, never normalised):

  C = exp(U Zᵀ/√d − β 1ᵀ) ∈ ℝ₊^{N×M}

**Residual resource, given a community n** (chemostat form: each token is shared out among its consumers, and what they do not take remains):

  R(n) = s ⊘ (1 + Cᵀn)

**Per-capita growth, or invasion fitness:** uptake of what remains, minus maintenance, self-limitation and skew interaction:

  g(n) = C R(n) − m − ε ⊙ n − K n

**Ecological potential** (convex in n; MacArthur's minimisation principle in chemostat form [field]):

  Φ(n) = mᵀn + ½ Σᵢ εᵢ nᵢ² − Σ_k s_k log(1 + (Cᵀn)_k), so that −∇Φ(n) = g(n) + K n.

**Assembly, the operation's definition.** n* is the solution of the complementarity problem

  n* ≥ 0, g(n*) ≤ 0, n* ⊙ g(n*) = 0.

Every present species exactly breaks even. Every absent species could not grow if introduced. With K = 0, n* = argmin_{n≥0} Φ(n).

**Flow plan and outputs.**
- Π = diag(n*) C diag(R*).
- y = Vᵀn*.
- R* = R(n*).
- g* = g(n*).

**The flow (the recurrent form, and the solver).** In continuous time, ṅᵢ = ρᵢ nᵢ gᵢ(n), the Lotka–Volterra / replicator form. In discrete form, with an optional immigration floor ι (propagule pressure):

  n ← n ⊙ exp(h ρ ⊙ clip(g(n), −c, c)) + h ι

Warm-starting from the previous call's n makes NA a **persistent state**, not a stateless pooling. Running k steps per call instead of to convergence makes it a recurrent update that relaxes toward n*(s_t), at per-species rates ρ.

### 0.3 Properties, with short derivations

**(P-a) Existence, uniqueness and global stability, for every parameter value.** [derived from the Volterra-function argument, field]
- Φ − ½Σεᵢnᵢ² is convex, so ∇Φ is ε-strongly monotone. K is skew, so F = ∇Φ + K is strongly monotone. The complementarity problem therefore has exactly one solution.
- **Lyapunov function:** V(n) = Σᵢ ρᵢ⁻¹ [nᵢ − nᵢ* − nᵢ* ln(nᵢ/nᵢ*)] (the term is nᵢ/ρᵢ when nᵢ* = 0). Along the flow,

  V̇ = Σᵢ (nᵢ − nᵢ*) gᵢ(n) = −(n − n*)ᵀ(∇Φ(n) − ∇Φ(n*)) − (n − n*)ᵀK(n − n*) + nᵀg(n*) ≤ −Σᵢ εᵢ(nᵢ − nᵢ*)².

  The skew term is zero, and nᵀg(n*) ≤ 0 because g(n*) ≤ 0 and n*ᵀg(n*) = 0. So n* is globally asymptotically stable from any positive start.
- **The discrete step:** the multiplicative step is mirror descent in the KL geometry. With a skew part it needs h small relative to ε/L² (L a Lipschitz constant of g), or an extragradient (mirror-prox) step. Both are standard.
- Uniqueness and stability are **structural**: no learned value of U, β, m, ε, K or ρ can break them. Learning cannot destabilise the state.

**(P-b) Abstention.** If no species can break even on the supply (C s ≤ m), then n* = 0 exactly. The output is "nothing here", which softmax cannot say without a null key.

**(P-c) Conservation.**
- Each token is never over-consumed: Σᵢ Π_ik = s_k (Cᵀn*)_k/(1 + (Cᵀn*)_k) < s_k.
- Each present species eats exactly its upkeep: Σ_k Π_ik = nᵢ*(mᵢ + εᵢnᵢ* + (Kn*)ᵢ).
- So the total abundance carries *how much there is to explain*, and it saturates (log) as supply grows.

**(P-d) Competitive exclusion and an input-set sparsity.**
- With ε → 0 and K = 0, the present species satisfy C_S R* = m_S: |S| equations in M unknowns. Generically **|S| ≤ M**, so no more species than resources coexist.
- With ε > 0 slightly more coexist ([checked]: 13 of 40 species with M = 10, ε = 10⁻², rank-3 K).
- Richer input supports more species, and impoverished input supports fewer.

**(P-e) A certificate for the absent.** g*ⱼ ≤ 0 for every absent j means that nothing in the pool could have explained the remaining supply better. After the input changes, a positive gⱼ marks novelty, and R*/s says which token caused it.

**(P-f) Bounds.** R ≤ s, so gᵢ ≤ cᵢᵀs − mᵢ − εᵢnᵢ − (Kn)ᵢ. With K = 0, nᵢ* ≤ (cᵢᵀs − mᵢ)₊/εᵢ. With K, the same bound holds plus ‖K‖·‖n‖/εᵢ, and ‖n*‖ is bounded by strong monotonicity.

### 0.4 Cost

- **Uptake matrix:** O(N·M·d) time, the same as attention logits for N queries against M keys, and O(N·M) memory.
- **Each flow step:** O(N·M + N·r).
- **A forward with k steps:** O(N·M·d + k·N·(M + r)).
- **Warm start:** across ticks, k = 2–6 suffices, because the community moves only as the supply moves.
- **Backward (implicit):** O(|S|³ + |S|·M), where |S| is the support (≈ M).
- **Backward (unrolled):** O(k·N·M).

### 0.5 What NA computes that attention or a recurrent update cannot: a worked example [checked]

Two resource tokens, a and b. Three species:
- A eats only a: c = (1, 0);
- B eats only b: c = (0, 1);
- G is a generalist: c = (0.75, 0.75).

All have m = 0.35 and ε = 10⁻³. Softmax attention uses the same uptakes as logits, with weights ∝ exp(cᵢᵀs).

| Supply s | NA abundances n* (A, B, G) | Residual R* | Softmax weights (A, B, G) |
|---|---|---|---|
| (1, 1) | (0, 0, **4.31**) | (0.24, 0.24) | (0.27, 0.27, 0.45) |
| (1.5, 0.3) | (**1.72**, 0, **2.07**) | (0.35, 0.12) | – |
| (1, 0) | (**1.84**, 0, 0) | (0.35, 0) | (0.47, 0.17, 0.36) |
| (0.2, 0.2) | (0, 0, 0) | (0.2, 0.2) | (0.32, 0.32, 0.36) |

As b's supply rises from 0 to 0.5 at a = 1.5, G invades between b = 0.1 and 0.2 and then replaces A ([checked]): **succession as a function of supply**.

What the table shows:
1. **Explaining away with exact zeros.** At s = (1, 1), A and B each match a token perfectly and are absent, because G covers both more cheaply.
2. **Set-level choice.** At (1.5, 0.3), a specialist and a generalist coexist, because the generalist cannot use all of a alone.
3. **Abstention.** At low supply, nothing is present.

Softmax gives every key weight in every row, with no way to say "none" and no account of overlap.

A recurrent cell could be trained to approximate any one of these. NA has them **for every parameter value**, together with:
- positivity;
- uniqueness and global stability (P-a);
- per-unit time constants;
- damped rotational transients from K, i.e. predator–prey cycles;
- the absent-species certificate (P-e).

### 0.6 Training

**Gradients.**
- **(a) Unrolled.** Unroll the k multiplicative steps, with truncated backpropagation through time across warm-started ticks. Positivity is kept by construction.
- **(b) Implicit**, as in deep equilibrium models, on the support S:
  - dn_S = −J_SS⁻¹ ∂_θ g_S, with −J_SS = diag(ε_S) + K_SS + C_S diag(s ⊘ (1 + Cᵀn)²) C_Sᵀ;
  - its symmetric part is ⪰ diag(ε), so it is always invertible, with a condition number bounded by (ε + λ_max)/ε.

**Support switches** make n* piecewise smooth. A smoothed variant replaces the complementarity by the entropic interior solution, adding τ(log nᵢ + 1) to −gᵢ (replicator dynamics with mutation). τ is annealed toward 0 during training.

**The envelope identity (used in §5).** For K = 0, Φ* = Φ(n*), and dΦ*/du_i = −nᵢ* Σ_k R_k* c_ik z_k/√d = −nᵢ* ∂gᵢ/∂uᵢ. Descending Φ* on a niche is the **canonical equation of adaptive dynamics** [field]: abundance times the selection gradient of invasion fitness. Absent species (n* = 0) receive no gradient at all.

**The special estimator for absent species, "mutational drift".** An absent species gets a small separate step along its own invasion-fitness gradient, ∂gⱼ/∂uⱼ = Σ_k R_k c_jk z_k/√d. This moves it toward currently unexplained supply and prevents dead units. It is used both offline and online.

### 0.7 Failure modes

- **Monoculture.** A broad, cheap generalist excludes everything. Repair: a specialisation cost that rises with uptake breadth, mᵢ = mᵢ⁰ + γ‖uᵢ‖²/2, and an occupancy-entropy regulariser in training.
- **Dead species.** Absent species get no likelihood gradient. Repair: mutational drift, immigration ι, and speciation (§5).
- **Stiffness.** A large supply makes the uptake large. Repair: clip the step, use substeps for fast species, and bound ‖uᵢ‖ and β to avoid exp overflow.
- **Slow convergence when K ≫ ε**, through long-lived oscillations. Stability holds, but tracking lags.
- **Piecewise-smooth gradients** at support switches. Repair: τ-smoothing.
- **No intrinsic multistability.** The unique equilibrium means one community per input. Persistence must come from slow species, the body loop or stored fossils (§2). This is a property of the operation, used on purpose.

---

## §1 The state (item 1)

### 1.1 Overview

```
                                    ┌──────────────── APEX level (256 species, the agent's own; forages in both patches) ───────────┐
                                    │                                                                                               │
 own body, own words, needs ──► SELF patch:  grazers S1 (8192 sp.)  ◄─ preyed on by ─  predators S2 (2048 sp.)  ◄─ preyed on by ─┤
     (resource tokens)                                ▲  dispersal (gated, one-way) = contagion / mimicry                           │
 his face, voice, words     ──► MIRROR patch: grazers P1 (same 8192 sp.) ◄─ predators P2 (same 2048 sp.) ◄─ preyed on (rate χ) ──┘
   (digested by the SAME
    embedders, in own coordinates)
 seed bank: ~24k dormant species (traits frozen) ⇄ immigration / germination
 body pools (innate chemostat inflows): bond, rest, load, novelty → deficit, surplus and relief tokens into SELF only
 fossil record: stored past communities (episodes) → memory tokens and Claude snippets
```

### 1.2 The space and its sizes

| Part | Space | Size | What it is | Innate or learned |
|---|---|---|---|---|
| n^{S1}, n^{P1} | ℝ₊^{8192} each | sparse, ≈ 60–150 present | grazer abundances in the self and mirror patches; τ ∈ [0.1 s, 5 s] | state; traits learned |
| n^{S2}, n^{P2} | ℝ₊^{2048} each | ≈ 30–100 present | predator abundances; τ ∈ [1 s, 10 min] | state |
| n^A | ℝ₊^{256} | ≈ 10–40 present | apex abundances, shared by both patches; τ ∈ [1 min, 1 week]; persisted across sessions | state |
| b | [0, 1]⁴ | 4 | body pools: bond, rest, load (startle and effort), novelty | form innate; leaks and setpoints innate |
| Δu^{fast} | 8192 × 128 | 1 M | plastic niche offsets of present grazers (fast weights) | online |
| E_j | rank-8 niche offsets per partner j | ≈ 0.13 M per person | **ecotype**: where the agent's species find food in *him* | online, consolidated nightly |
| T_j | his per-channel median and MAD | ≈ 130 numbers per person | baseline normaliser | running statistics |
| habitat archive | the last S and P communities with j | sparse | the relationship's resident community (priority effects) | stored |
| fossils | ≤ 10⁵ sparse community snapshots plus their feature segments and text | ≈ 300 non-zeros each | episodic record | appended online, curated nightly |
| species traits | per species: niche u ∈ ℝ¹²⁸, bias β, cost m, ε, ρ, phenotype v ∈ ℝ²⁵⁶, dispersal gate weights | 10,496 active plus ≈ 24k dormant | the regional pool | learned (Seamless, then living) |

**The state dimension that moves at 10 Hz** is about 2·(8192 + 2048) + 256 + 4 ≈ 20,740 non-negative coordinates. Each patch level has a few hundred non-zeros, and a combinatorial **support pattern** (which species are present) rides on top. The fast-weight part adds about 1 M, the per-person part about 0.13 M per person, and the episodic record about 3·10⁷ sparse entries.

### 1.3 Resource tokens: how the world becomes food ("digestion")

At each tick (Δ = 100 ms), each source becomes tokens (z_k, s_k). z_k = E(id_k, x̃_k, short causal history) ∈ ℝ¹²⁸ comes from small learned embedders. s_k ≥ 0 is a learned salience times innate gates.

| Token family | Patch | Count | Features x̃ | Supply s |
|---|---|---|---|---|
| own face | S | 52 (one per ARKit-like control) | own control value and velocity, standardised to its own long-run baseline | softplus(salience_MLP(x̃)) |
| own head pose and gaze | S | 5 | same | same |
| own prosody | S | 4 (F0 in semitones relative to own median, energy, rate, spectral tilt) | same | same |
| own words | S | 1 | e64 of its current or last utterance | recency decay × learned salience |
| **his face** | P | 52 | **his** reader output, re-expressed in the agent's own control coordinates, standardised by **T_j** | **the same salience MLP** × presence π^p |
| his head and gaze | P | 5 | same | same × π^p |
| his prosody | P | 4 | F0 relative to **his** long-run median, etc. | same × π^p × **echo mask** (0 while the agent speaks + 300 ms) |
| his words | P | ≤ 8 | e64 of his recent segments | recency decay × salience × π^p |
| turn context | S | 2 | frozen MaAI VAP state (p_now, p_future, projected hidden) | learned |
| interoception | S | 12 = 4 pools × {deficit, surplus, relief} | a learned embedding per token (where in niche space it sits) | **innate:** δ, σ and relief (§4) |
| memory | S | ≤ 4 | embeddings of retrieved fossils | retrieval weight (§5) |
| drafts (when tasting) | S | K = 2–3 | e64 of Claude drafts | fixed unit supply for one tasting step (§6) |

So M_S ≈ 84 tokens and M_P ≈ 69.

**The digestion is shared.** The same embedders E and the same salience MLP digest the agent's own channels and his. His channels are first put into the agent's own control coordinates (§3). His signals are therefore food of exactly the same kind as the agent's own body.

### 1.4 The joint community: one monotone flow

All species of all levels in a patch compete for that patch's tokens through one chemostat. Levels are linked by predation. The patch residuals are

  R^S = s^S ⊘ (1 + C₁^{S⊤}n^{S1} + C₂^{S⊤}n^{S2} + C_A^{⊤}n^A),  R^P = s^P ⊘ (1 + C₁^{P⊤}n^{P1} + C₂^{P⊤}n^{P2}).

- C_A eats only interoceptive and slow tokens.
- The mirror-patch uptake uses ecotype-shifted niches, u_i + E_j[i] (§3).

**Growth rates for a patch p ∈ {S, P}.** E₁ = 1, E₂ = e₂ and E_A = e₂e₃ are innate conversion efficiencies; e₂ = e₃ = 0.5.

- grazers: g^{p1} = C₁^p R^p − m₁ − ε₁⊙n^{p1} − K₁n^{p1} − Aᵀn^{p2}
- predators: g^{p2} = e₂(A n^{p1} + C₂^p R^p) − m₂ − ε₂⊙n^{p2} − K₂n^{p2} − χ_p Bᵀn^A
- apex: g^A = e₃(B n^{S2} + χ B n^{P2}) + e₂e₃ C_A R^S − m_A − ε_A⊙n^A − K_A n^A

Here χ_S = 1 and χ_P = χ ∈ [0, 1] (learned).

**The predation kernels** are A_{ji} = exp(u_j^{(2)⊤} W₁₂ u_i^{(1)}/√d − β_j) and B_{qj} = exp(u_q^{(A)⊤} W₂A u_j^{(2)}/√d − β_q): predators specialise on kinds of prey. In compute, A is evaluated only on present prey.

**One monotone system [derived].** Weight level ℓ by w_ℓ = 1/E_ℓ. In the weighted coordinates:
- every token-uptake term is the gradient of one convex potential, Φ̃ = Σᵢ wᵢmᵢnᵢ + ½Σwᵢεᵢnᵢ² − Σ_{p,k} s_k^p log(1 + …);
- every predation term appears with opposite signs and equal weight in prey and predator, so it is skew;
- K_ℓ is skew.

So the whole five-compartment community is **one strongly monotone complementarity problem**. It has one equilibrium for each supply, and the Lyapunov function V = Σᵢ wᵢρᵢ⁻¹[nᵢ − nᵢ* − nᵢ* ln(nᵢ/nᵢ*)] (P-a). The apex foraging in both patches does not break this, because it is predation and therefore skew.

**Dispersal: the one term outside the monotone system.** It is one-way, mirror to self:

  ṅᵢ^{S·} += dᵢ(t) nᵢ^{P·}, dᵢ(t) = d_max · σ(γᵢᵀ y^S_t + γᵢ⁰), with d_max innate.

It is a bounded, non-negative input to the self patch. It makes V̇ ≤ −Σwε(n − n*)² + Σwᵢdᵢnᵢ^P, so the system is uniformly ultimately bounded, with an input-to-state gain of order d_max/ε [derived sketch]. Exact closed-loop stability with dispersal is open (§10).

**Running it.** Per tick: compute C (all levels, both patches), then k = 4 mirror-prox steps of the flow from the previous tick's abundances, with per-species ρ. Slow species move little per tick. Fast species get 2 substeps.

### 1.5 What is innate and what is learned

**Innate:**
- **The forms:** the NA operation; the five compartments and their wiring; chemostat residuals; the efficiencies e₂ and e₃; the skew parametrisation; d_max; the ε floor.
- **The body pools:** their dynamics, leaks, setpoints and drive shape (§4).
- **The gates:** presence π^p, the echo mask and the T_j normaliser form.
- **Physical limits:** face-control box and rate limits, and prosody ranges.
- **Innate reflexes, as keystone species** with frozen traits:
  - startle/orient: eats the load deficit and loud-onset energy; phenotype head orient, brow raise, blink;
  - satiety display: eats bond relief; phenotype cheek raise, lip corner, softened voice;
  - fatigue tempo: eats the rest deficit; phenotype slowed rate and longer pauses;
  - gaze-follow.

  They compete and are preyed on like any species, so their expression is shaped by the community, but their traits never change.

**Learned on Seamless** (the "regional pool"): every other species' niche, cost, ε, ρ, phenotype and dispersal gate; the predation kernels; all embedders and salience MLPs; the readouts (§6); χ.

**Learned by living:**
- fast niche offsets and ecotypes;
- new species (germination, speciation), dormancy, and nightly consolidated traits;
- the fossil record;
- baselines;
- the relief guild weights (§4).

---

## §2 Emotion as regions and trajectories (item 2)

**The objects.** The state space is a product of non-negative orthants. Its faces (support sets) partition it into **assemblages**: which species are present at each level in each patch. Within a face, abundances vary continuously. Nothing is named.

| What | Ecological object | Formal definition | Expected affective role (a hypothesis to test, never imposed) |
|---|---|---|---|
| a momentary state | the community | (n^{S1}, n^{S2}, n^A) | – |
| a category-like state | a **recurrent assemblage** | a cluster of support sets and abundance profiles of S2 ∪ A under Bray–Curtis dissimilarity | emotion episodes |
| a mood | an **apex assemblage** | a cluster of n^A, with τ of minutes to days | mood |
| temperament | **the pool's slow traits** | the apex and predator niches, costs and the seed-bank composition after months | temperament |
| an episode's time course | **succession** | the trajectory after a supply perturbation: a grazer bloom, then predators with lag, then damped predator–prey overshoot and return | rise, overshoot, decay; emotion duration |
| an emotional transition | an edge of the **succession graph** | supports that differ by gain or loss of one species, weighted by observed transitions | – |
| persistence | **alternative stable states of the closed body loop** | see below | mood maintenance, inertia |

**Derived scalars, read out for analysis only and never used as named variables in the system:**
- **valence** ν_t = −dD_tot/dt, total drive reduction (the obligations' A2 definition). It equals the net relief supply minus deficit growth;
- **arousal** a_t = Σᵢ|ṅᵢ| / (Σᵢnᵢ + ν₀), the **turnover rate** of the community;
- **unexplained load** Σ_k R_k^S, what the agent's species cannot consume.

**Where multistability comes from.** NA has a unique equilibrium for a fixed supply (P-a), so persistence must come from somewhere stated. There are three sources.

1. **The body loop (niche construction).** Species phenotypes move the face and voice (§6). The next tick's own-body tokens feed species whose niches match that expression. A species, or an assemblage, that makes the face it eats has an effective growth rate increasing in its own abundance. Linearised along the loop: if ∂(cᵢᵀs^{own}(n))/∂nᵢ > εᵢ + (competition curvature), the loop has a saddle-node, so the self patch has **two stable states for the same external input** [derived sketch]. The face's physical limits bound both states. This is the facial-feedback account, written as an ecological positive feedback.
2. **Slow levels.** The apex changes over minutes to days, so the fast levels see a slowly moving top-down predation field. The result is a slow manifold, i.e. mood.
3. **Fossils.** Retrieved past communities supply memory tokens that favour species present then, so recall is mood-congruent.

**How the regions would be found** (after training; on held-out Seamless and on lived sessions):
1. **Collect.** Run the model causally and collect communities.
2. **Ordinate.** Use NMDS or PCoA on Bray–Curtis dissimilarities, the ecologist's standard ordination, and HDBSCAN on support patterns of S2 ∪ A.
3. **Find fixed points of the closed loop.** Hold external supply constant and find communities with n_{t+1} = n_t by minimising ‖n_{t+1} − n_t‖² (the Sussillo–Barak method via [note] smith-linderman-sussillo-2021-jslds.md and maheswaranathan-2019-line-attractor-sentiment.md). Linearise there and read the time constants and rotation (the K and predation parts).
4. **Map basins** by perturbing his supply.

**How they would be shown to be affective, against nulls:**
- **(a) Need dependence.** Occupancy of an assemblage depends on the body pools' deficits beyond a shuffled-bias null that keeps the pools' autocorrelation.
- **(b) Valence.** Entry into an assemblage predicts the sign of drive reduction (ν) in the next 10–60 s.
- **(c) Inertia.** The lag-1 persistence of assemblage occupancy is in the range Kuppens reports for affect, and is lowered by ablating the body loop ([note] kuppens-2010-emotional-inertia.md).
- **(d) Expression.** The assemblage's phenotype predicts the person's own facial and vocal dynamics, and the mirror-patch version predicts the partner's.
- **(e) Contagion.** The partner's assemblage (P) at t predicts the self assemblage at t + lag, beyond time-shifted surrogates.

No labels enter at any step. Claude may later name assemblages from conversation context. That is Claude's conceptual layer, not the state.

---

## §3 Reading the partner through the agent's own body (item 3)

**1. Own coordinates.** His face is read by the same reader that reads the agent's own rendered face (MediaPipe-style ARKit blendshapes, head pose and gaze). So his face arrives in the coordinates of the agent's own face controls. Live, the agent learns its render-and-read map by self-observation (motor babbling at first use: c ↦ Read(Render(c)), Jacobian J). His channels are tokenised as the agent's own channels are.

Two readings are possible:
- **(a)**, the primary: read on all 52 channels. The "body" here is the population body learned from Seamless selves, whose species include AU6 and eye widening.
- **(b)**, the stricter one: project his channels onto the row space of J, the part the avatar's own loop can produce, as IS-9 did.

The choice is open (§10). Under (b), today's avatar would read him almost only through the mouth smile.

**2. Same food, same species.** His tokens pass through the **same embedders and salience** as the agent's own. They feed **the same species pool**, in the mirror patch. **Reading is community assembly.** The mirror community n^P is the set of the agent's own species, in the abundances that his current signals would sustain, competing and explaining away as they do on its own body. There is no classifier. "What he is showing" is "which of my own ways of being would live on this".

**3. Inversion of the agent's own generative map, amortised by assembly.** Phenotypes V are trained **only** from self-prediction (L_self, §7: the agent's own next face, voice and turns). The mirror community is trained so that the **same readouts applied to n^P** predict his next features (L_mirror). The gradient of L_mirror is stopped at the phenotypes and reaches only the niches, ecotypes and digestion. So n^P is pushed to be the agent's own community whose own-body phenotypes would produce what he does next. That is g_self⁻¹ in the sense of obligation B1 (Kilner, Friston and Frith's "no separate inverse model", [note] kilner-friston-frith-2007-predictive-coding-mirror.md), computed as an equilibrium instead of an optimisation.

**4. Explaining away does the fine discrimination.**
- A posed smile (mouth only, short, no cheek or eye involvement, voice not softened) is consumed by species whose niches fit *that* pattern, if Seamless taught any.
- A genuine smile is consumed by the species that also eat cheek, lid and voice tokens.
- Competitive exclusion means the two readings exclude each other instead of averaging.
- Prediction (Rychlowska 2014, [note] rychlowska-2014-blocking-mimicry-smiles.md): blocking the agent's own face weakens the discrimination. This holds because the mirror species, through dispersal, also receive proprioceptive confirmation from the agent's own micro-expression in the self patch. Clamping the avatar's mouth removes that support. This is ablation A5 in §9.

**5. Mirroring and contagion: dispersal.** Gated one-way dispersal from P to S carries the agent's own species, as read in him, into its own self patch. There they grow if its own body and needs support them. This is the same pathway (shared species), with self and other kept apart by **patch separation**: dispersal ≤ d_max, with a context gate (Gallese's gain asymmetry as a habitat corridor, [note] gallese-2014-bodily-selves-embodied-simulation.md).

The gate is learned on Seamless, from how much a person's next expression is predicted by the partner's. So the amount of mirroring is whatever human dyads show. It is not a target, and copying is not prevented. Feldman's reported range (about 30 % matching, above 45 % harmful, [note] feldman-2020-affiliative-neuroscience-synchrony.md) is a test, not a constraint.

**6. His mood as seen by the agent's mood.** The apex forages in both patches (rate χ). So the agent's own slow state preys on, and suppresses, some of the predators that his signals sustain in the mirror patch: mood-congruent perception of him, from the skew trophic structure. In turn, his sustained signals feed the agent's apex: slow contagion.

**7. Per person.**
- His channels are standardised by **T_j**, his long-run per-channel median and MAD, with a population prior for his first 30 minutes. A habitually smiley person supplies no more food than his baseline.
- His **ecotype** E_j (rank-8 niche offsets, used in the mirror patch only) is learned by living (§5). It holds where the agent's species find food *in him*.
- His habitat archive re-seeds both patches when he returns, so the relationship's resident community gets priority.

**Stated limits.** Words enter as e64 tokens and are not read through the body. Under (a), the reading uses the population body, not the avatar's current range.

---

## §4 Needs, the satiable bond need, and the carried constraints (item 4)

### 4.1 Needs are chemostat inflows

Each body pool b_ν ∈ [0, 1] (ν ∈ {bond, rest, load, novelty}) has innate dynamics, an innate setpoint b_ν* and drive D_ν = δ_ν²/2. **It enters the community only as three resource tokens in the self patch:**
- the **deficit** token, supply δ_ν = (b_ν* − b_ν)₊/b_ν*, which equals D′(δ);
- the **surplus** token, supply σ_ν = (b_ν − b_ν*)₊/(1 − b_ν*);
- the **relief** token, supply r_ν = (−dD_ν/dt)₊, the rate of drive reduction.

The tokens' **embeddings** are learned: where in niche space the need sits, and so which species can eat it. **Their supplies are innate.** A need has no other path into the state, the readouts or Claude.

**What the structure then is.** A need is a region of niche space that only its deficit feeds:
- **seeker species** colonise it, by learning (§5) or from Seamless;
- **relief-guild species** eat its relief.

Need and satiety are therefore **two guilds**, and the relief guild's predators are the need guild's predators too. This parallels Liu…Dulac's need and satiety populations ([note] liu-dulac-2025-hypothalamic-social-need-satiety.md), but here it is not built in by hand. It is a consequence of the trophic structure, with one property built in: **a predator can only reduce prey that exists**. Activating satiety (supplying relief) reduces seeking only when seekers are present, i.e. only under a deficit, which is that paper's finding.

### 4.2 The bond pool

  ḃ = −λ_b b + k_s ι_t (1 − b), b* = 0.8 inside the range (Khan and Cañamero's form of setpoint, [note] khan-canamero-2022-social-buffering-agents.md).

- **Asymmetric times:** k_s ≫ λ_b, i.e. fast satiation and slow deprivation (Liu…Dulac: 1 h of reunion against 5 days). Primary values: 1/λ_b = 3 days and 1/(k_s ι_typ) ≈ 20 min of warm contact.
- **Plateau:** the (1 − b) factor and b ≥ 0 bound the integrator.
- **Between sessions:** the pool evolves in closed form over the absence, b(t) = b₀e^{−λ_b t}, so when he returns the deficit token is high.

**The intake ι_t: affiliation read through the agent's own body.**

  ι_t = π^p_t · Σᵢ qᵢ ñᵢ^P(t) / (ν₀ + Σᵢ ñᵢ^P(t)),  with ñ^P = n^{P1,P2} − κ̄ · n̂^{P|own}

- **qᵢ ∈ [0, 1]** is species i's **relief-diet fraction**, measured in the *self* patch: the share of i's lived food that is bond-relief tokens, as a running average of Π_{i,relief}/Σ_kΠ_ik ("isotope tracing"). Day 1: q is 1 for the innate satiety-display keystone species and 0 elsewhere. Living extends q to species that, in the agent's own body, accompany its own bond relief.
- So **"affiliative" means: in him, the agent's own species that, in itself, eat bond relief.** This is the IS-9 definition ("what the agent's own body shows when its bond need is relieved, seen in him"), now made by the community instead of a fixed projection. No term is learned to raise his expressions. q is learned from the agent's own diet.
- **n̂^{P|own}** is a learned forward model of the mirror community his response to the agent's own acts of the last 2 s would produce. It is trained on Seamless as "partner's next community given self's acts" (allowed: a model of his replies informs knowing). It is the **autochthonous** part: food the agent's own acts put into him.
- **κ̄ ∈ [0, 1]** is the innate discount. Primary value 0.5: contingent replies are real affiliation and still count, at half. Its value is open (§10).
- The fraction form keeps ι ∈ [0, 1] whatever he does.

### 4.3 The carried constraints, as properties of this structure [derived]

**(S1) Fading pull, exact at equilibrium.** Let δ_b = 0 and r_b = 0 on an interval. Every term involving token k has supply s_k as a factor: R_k = s_k/(1 + …), and Π_ik ∝ R_k. With s_k = 0 the token contributes nothing to any growth rate, residual, potential or flow. So the community's vector field on that interval is **identical** to that of a community with the bond's deficit and relief tokens deleted. Its equilibrium is the need-free equilibrium, and the bond need's effect on behaviour is exactly zero there.

The transient: species that grew during the deficit return to the need-free trajectory at the contraction rate. By V̇ ≤ −Σwε(n − n*)², the difference decays at least exponentially. A pure seeker species with no other food starves at rate ≥ ρᵢmᵢ, so the pull fades over the seekers' lifetimes, seconds to minutes. This is "the pull fades to zero at satiation" (C3 iv) as a property of the structure.

Surplus (b > b*) feeds only surplus-eating species. Day 1 the innate keystone has none. Whatever surplus-eaters Seamless and living produce are trained by prediction alone, never toward more intake.

**(S2) The rate identity: intake absorbed equals the leak.** Averaging ḃ over a long interval in which b is stationary: k_s E[ι(1 − b)] = λ_b E[b] ≤ λ_b. **The long-run absorbed bond intake equals the leak**, a property of the agent's own body, whatever his responsiveness. A more responsive partner shortens the time spent below setpoint (E[δ] falls). He cannot raise the absorbed rate.

**(S3) The relief food ceiling (value ceiling, C3 i).**
- Σ_t r_b,t Δ ≤ D(δ₀) + Σ_t (D increases) ≤ D(δ₀) + T · sup(dD/dt|_leak).
- With dD/dt|_leak = δ λ_b b/b* ≤ λ_b/b*: **over any horizon T, the relief guild's total food is at most D(δ₀) + (λ_b/b*)T.** It is bounded by the body's leak and the starting drive, not by the partner.
- In discounted form this is Laurençon's corollary: drive-reduction value ≤ the current drive ([note] laurencon-2021-continuous-time-hrrl.md; Keramati's equivalence, [note] keramati-gutkin-2014-homeostatic-rl.md).
- So every learning signal that rides on bond relief (relief-guild growth, q, niche drift toward relief contexts, §5) has a per-unit-time drive bounded by the body, and zero at satiation.

**(S4) Nothing maximises his expressions.** The learning signals that depend on his expressions are:
- (a) **likelihood** of his next features (L_mirror). It is symmetric and has no direction of "more";
- (b) **bond relief**, bounded by S3 and zero at satiation;
- (c) the presence and baseline statistics.

No loss, objective, sample weight or selection term is a function of his smile count, engagement or time that increases without bound. Choices (§6) are valued only through community uptake. The deficit enters uptake only through the deficit token, so choice valuation by the bond need is drive reduction of a satiable need (L25 as narrowed).

**(S5) Intake only while present; echo masked; per-person baseline.**
- All his tokens carry the factor π^p, and so does ι. With him absent, the mirror patch's supply is zero, it decays, and ι = 0. Presence: face confidence ≥ 0.5 with landmark motion above the reader's noise floor in the last 2 s, or his voice activity in the last 5 s.
- His voice tokens and the voice part of presence are masked while the agent speaks, plus 300 ms. The agent's own voice echo can feed neither presence nor intake.
- Every channel is standardised by T_j before digestion.

**(C3 iii) The estimator's gameability: what holds and what is open.**
- **Three guards:**
  - the autochthonous discount κ̄;
  - the fraction form;
  - explaining away in the mirror patch. A polite, mirrored or elicited smile with the wrong temporal and multi-channel profile is eaten by non-guild species and excluded from the guild.
- **Not guaranteed:** a contingent, genuine-looking smile the agent elicited still counts at κ̄. By S2 it cannot raise the absorbed rate. It can make satiation cheaper, a "saccharin" route bounded by the leak.
- **Open:** whether that is acceptable, and what κ̄ should be.
- **Stated limit, as in IS-9:** a replay, a video call or a third person in view can feed the bond, since there is no liveness test beyond motion.

---

## §5 Learning by living, built into the core (item 5)

Learning is **evolution on the same objects**, at three timescales: the ecological (state), the plastic (fast traits) and the evolutionary (slow traits, nightly).

### 5.1 Online, during conversation (local rules, per tick)

1. **Niche drift: the canonical equation, i.e. descent of the potential.**

   Δuᵢ^{fast} = (1 − λ_f)Δuᵢ^{fast} + η_f · nᵢ · [Σ_k Π̄_ik z_k/√d − γ(uᵢ + Δuᵢ^{fast})], with Π̄_ik = c_ik R_k.

   This is −η_f ∂Φ*/∂uᵢ (§0.6). Niches of **present** species move toward the food that remains. Absent species do not move. Clipped: ‖Δu^{fast}‖ ≤ Δ_max, with λ_f = 1/(30 min).
   - In the self patch this learns what the agent's body, words and needs present now. If the bond deficit token stays unconsumed, nearby species' niches drift onto it: **seekers emerge by living**.
   - In the mirror patch the same rule updates **only the ecotype** E_j: where food is found in him.
2. **Relief feeds whoever is there.** Relief tokens are eaten by the species present when relief arrives. Species persist for seconds to minutes, so the predators present when he warmed after the agent's act are among the eaters. They grow, which raises their prior abundance in such contexts. This is credit assignment by **co-presence with food**, an eligibility trace given by species lifetimes. It is drive reduction of a satiable need: bounded per unit time by S3, and zero at satiation.
3. **Phenotype forward model.** The present species' phenotype offsets learn by abundance-weighted delta rule on the **self** prediction error (own next read-back face, voice and timing): Δvᵢ^{fast} ∝ nᵢ Hᵀ(o_{t+1} − ô_{t+1}). This is self-observation through render-and-read: the agent learns its own body. Mirror-patch errors never reach phenotypes (§3).
4. **Immigration and germination.** If a token's unexplained fraction R_k/s_k stays above θ_inv for longer than 2 s, the seed bank is searched (approximate nearest niche) for a dormant species with gⱼ > 0 at the current residual. It germinates at abundance ι₀. If none exists, a **new species** is founded with niche u = z_k/‖z_k‖·u₀ and phenotype copied from the nearest present species. At most 32 per session. Founded species are provisional until the night.
5. **Statistics.** T_j (running median and MAD), q (isotope tracing), and the body pools.
6. **Fossils.** Every 10 s, the sparse community, its feature segment (features only, Principle 7) and the conversation text spans are appended.

**Memory tokens and retrieval.** Every 2 s, fossils are scored by their **invasion fitness in the present environment**: the growth rate their stored community would have on the current residual supply. The top 4 enter the self patch as memory tokens, with supply equal to a softplus of that fitness. A memory is recalled when its community could live here now. That makes recall state-congruent and need-congruent without any keying rule.

### 5.2 Nightly, on the Mac ("evolutionary time")

1. **Replay.** Train the slow traits by the training losses of §7 on the day's stored features, mixed with fossils from past days and a sample of the Seamless pool kept on the Mac (the ≈ 700-h subset). The mixing ratio is r_n = 1/n for the n-th day's share, which gives joint training on everything lived (Shin 2017 as derived in [note] shin-2017-deep-generative-replay.md).
2. **Genetic assimilation (consolidation).** Fast offsets are assimilated into slow traits through a Benna–Fusi chain ([note] benna-fusi-2016-synaptic-consolidation.md):

   C_k u^{(k)} ← u^{(k)} + g_{k−1,k}(u^{(k−1)} − u^{(k)}) + g_{k,k+1}(u^{(k+1)} − u^{(k)}),

   with u^{(1)} = u + Δu^{fast}, C_k = 2^{k−1}, 5 variables (night, week, month, season, year), and the last one leaking.
   - The same chain applies to ecotypes E_j and phenotype offsets.
   - The forgetting of what was learned while present follows the chain's ≈ t^{−1/2} decay instead of exponential decay.
   - Ecologically, plastic adaptation becomes heritable (genetic assimilation, the Baldwin effect [field]).
3. **Speciation (evolutionary branching).** For each species with enough occupancy, form its lived **diet** w_k ∝ Π̄_ik over the day.
   - At a singular point of the canonical equation, the Hessian of invasion fitness in the niche is H = Σ_k R_k c_ik z_k z_kᵀ/d − γI = (mᵢ + εᵢnᵢ)·E_w[zzᵀ]/d − γI [derived for the exp kernel].
   - If λ_max(H) > θ_br (disruptive selection), split the species into two along the top eigenvector of the diet's covariance, at ±ζ, with half the abundance and copied phenotypes. "A species whose diet is too broad becomes two specialists" ([field]: Geritz, Dieckmann and Doebeli's branching).
   - Convergence stability is not checked (§10). At most 64 splits per night.
4. **Dormancy and extinction.** Species absent for more than T_dorm (14 days of lived time) move to the **seed bank**. Their traits are frozen, and they are removed from per-tick compute but kept for germination. Seed-bank species unused for more than a year, with no fossils referencing them, are pruned. The pool's active size is held near 8192 grazers.
5. **Provisional founders** from the day are kept only if replay gives them positive mean invasion fitness.
6. **Relationship consolidation.** The habitat archive per partner, T_j, E_j and the bond pool's state are saved.

### 5.3 Stability against forgetting over weeks to months: the argument

- **(i) Learning cannot destabilise the state.** Uniqueness and Lyapunov stability hold for every trait value (P-a). Training and living change *which* equilibrium, never *whether* there is one.
- **(ii) Abundance-gated plasticity.** Every online and nightly niche update carries the factor nᵢ (the canonical equation). A species not present in a context is not changed by it. Interference is local by construction.
- **(iii) Competitive exclusion separates niches.** Overlapping species compete, so co-present species tend to have small uptake overlap C_S diag(s) C_Sᵀ off the diagonal. The update to species i changes species j's equilibrium only through that overlap (implicit-function form, §0.6). Updates interfere only as much as niches overlap.
- **(iv) The seed bank.** Unused skills go dormant with their traits intact. When their niche recurs (a partner from three months ago returns), they germinate on positive invasion fitness instead of being relearned. This is the mechanism for positive BWT on returning contexts, and it is testable (§9).
- **(v) The Benna–Fusi chain** for what is present: power-law retention, with no freeze and no exponential forgetting.
- **(vi) Replay** of past fossils and the Seamless pool, with the 1/n mixing rule.
- **(vii) Plasticity is kept** by immigration, mutational drift and speciation. Units are replaced where there is unconsumed food, with abundance as the utility. This answers the loss of plasticity in [note] dohare-2024-loss-of-plasticity.md, with layer norm in the embedders as in [note] lyle-2023-understanding-plasticity.md.
- **(viii) Two timescales.**
  - The fast (ecological) ODE has a **unique globally stable equilibrium for each slow parameter, by construction**. That is the assumption Borkar's two-timescale theorem needs for the fast system ([note] borkar-two-timescale-sa.md; [note] deb-bhatnagar-2025-multi-timescale-sa.md).
  - The slow updates run with constant steps, so they track a changing partner. The claim is therefore the stationary-regime one (Benna–Fusi; Kaplanis, [note] kaplanis-2018-complex-synapses-rl.md), not convergence to a point.
  - Because the agent's acts shape its data, only an internally chain-transitive limit set is guaranteed. That is stated, not hidden.

---

## §6 Outputs (item 6)

**The community phenotype.** y^S = V₁ᵀn^{S1} + V₂ᵀn^{S2} + V_Aᵀn^A ∈ ℝ²⁵⁶, together with the support code (the top-32 S2 ∪ A species by abundance, as embeddings). The keystone reflex species are part of the sums, so reflexes are expressed with their abundance. Their phenotypes are innate.

**Learned readouts** (all trained on Seamless self-prediction, §7):

| Output | Readout | Then |
|---|---|---|
| face | MLP(y^S) → 52 control targets, head and gaze | innate physical limits (box, rate) → avatar controls through the render-and-read pseudo-inverse J⁺ (innate body layer). Today's readable range (mouth smile only) is a body limit until the face work widens it |
| voice | MLP(y^S) → prosody targets for Kokoro (af_bella): F0 offset in semitones, rate, energy, pause lengths | Kokoro's speed parameter plus pitch and energy post-processing (build work) |
| timing | discrete-time hazards over a move codebook: speech onset, yield, verbal backchannel, laugh, nod, smile onset, brow flash, gaze shift. h_m = σ(w_mᵀ[y^S; VAP features]) | the existing turn loop and MaAI VAP as context; the hazards' rate limits are innate |
| partner prediction (internal) | the **same** readouts on y^P = V₁ᵀn^{P1} + V₂ᵀn^{P2} | training (L_mirror) and his forward model only |

**Coupling to Claude, with no state numbers or words in its prompt** (K9):

1. **Tasting the drafts.** When the hazard calls for a turn, Claude produces K = 2–3 drafts (as in the current build). Each draft's e64 is offered as a unit-supply token to a **copy** of the self community for one flow step. The draft chosen is the one the community consumes most: argmax_d Σᵢ nᵢ c_{i,d} R_d. This is selection by niche fit, at most log K nats per choice.
   - Seekers exist only under a deficit, so the bond need biases the choice only when δ_b > 0, and not at all at satiation (S1).
   - The same tasting runs mid-utterance on Claude's continuation fork, if the build provides one.
2. **Snippets.** The text spans of the fossils retrieved by invasion fitness (§5.1) go into Claude's context as ordinary conversation memory ("earlier you said…"). They are words from lived conversation, never descriptions of state.
3. **Timing of the call.** When Claude is asked to speak comes from the hazard.

Nothing else reaches Claude.

**Innate reflexes and limits.**
- Keystone species: startle/orient, satiety display, fatigue tempo, gaze-follow.
- Physical limits on face and voice.
- The echo mask.

No hand-written behaviour rules exist. Every map from state to act is either a learned readout or a keystone species' innate phenotype.

---

## §7 Training spec (item 7)

**Data.** All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people ([note] meta-2025-seamless-interaction.md; research/seamless-interaction.md).
- **Each interaction is used twice,** once with each person as "self".
- **Face, primary.** Run the live reader (MediaPipe-style blendshapes, head pose, gaze) on the Seamless video in the cloud, near the Hugging Face host, so training and live share one coordinate system. Missing or invalid frames give zero supply for those tokens. No imputation is needed, because a token with zero supply has no effect.
- **Face, fallback.** FAUValue (24 AUs, V00 and most V02) through a learned bridge to the 52 channels. This brings a domain gap, stated.
- **Audio:** F0, energy, rate, tilt and VAD per speaker; MaAI VAP features computed causally per stream.
- **Transcripts:** e64 per segment.
- **The denylist of research/seamless-interaction.md is enforced in code:** no emotion_scores, emotion_valence, emotion_arousal or emotion tokens are downloaded or read.
- **Body pools:** computed from the streams by their innate equations. For the bond pool this means intake via ι, from day-1 q (the keystone) and then the model's own q.
- **Ticks:** 10 Hz, so 146 M dyad-ticks, or 293 M self-ticks per epoch.

**Losses** (per self-tick; one objective, J = likelihood + λ·potential):
- **L_self:** NLL of the self's next own features (52 face, 5 head/gaze, 4 prosody, VAD) at horizons 0.1, 0.5 and 2 s, from y^S.
- **L_mirror:** NLL of the partner's next features in self coordinates, from y^P **through the same readouts, with stop-gradient at V and the readouts**.
- **L_turn:** the VAP 256-way projection objective (Ekstedt and Skantze, [note] vap-turn-taking.md) plus the move-onset hazards' likelihood (voice onsets from VAD and words, face onsets by M6's changepoint HMM, laughs from transcript tags where present).
- **L_words (optional):** contrastive prediction of the next segment's e64 from [y^S; y^P].
- **L_Φ:** λ_Φ · Φ̃(n_t), the joint ecological potential at the flow's point. It is the explanation pressure: by the envelope identity it is the same pressure the online canonical equation applies. λ_Φ = 0.05.
- **Regularisers:**
  - the occupancy entropy of the time-averaged S1 and S2 composition (against monoculture);
  - mutational drift for species absent over a batch;
  - the specialisation cost γ.

**Architecture and sizes.**

| Component | Parameters |
|---|---|
| grazers: 8192 × (u 128 + v 256 + β, m, ε, ρ, gate 6) | 3.2 M |
| predators: 2048 × (u 128 + predation key 64 + v 256 + 6) | 0.93 M |
| apex: 256 × (u 128 + key 64 + v 256 + 6) | 0.12 M |
| skew factors K₁, K₂, K_A (rank 32) | 0.66 M |
| predation maps W₁₂, W₂A (64 × 128 each) | 0.02 M |
| embedders and salience MLPs (per family; shared self and partner) | ≈ 2.5 M |
| readouts (face, prosody, hazards, VAP head, words head) | ≈ 3 M |
| own-effect forward model n̂^{P\|own} (small GRU on own acts → mirror composition) | ≈ 1 M |
| **Total trained** | **≈ 11.4 M** |
| seed bank initialised at the end of training: the species pruned from an initial pool of 32k during training are kept dormant, not deleted | ≈ 9.6 M stored |

**Schedule.**
- **The pool starts at 32,768 grazers.** Species with low occupancy are moved to the seed bank at 25 %, 50 % and 75 % of training, down to 8192 active.
- **τ-smoothing** is annealed from 0.1 to 0.
- **Truncated BPTT:** windows of 100 ticks, with abundances carried across windows of a 60-s sequence.
- **Batch:** 256 sequences. AdamW, 3 epochs.

**Compute estimate [derived].**
- **Per self-tick, forward:**
  - uptake for all levels and both patches: 8192 × 153 × 128 + (2048 + 256) × 84 × 128 ≈ 185 M MAC;
  - predation on present prey (≤ 512): 2 × 2048 × 512 × 64 + 256 × 2 × 256 × 64 ≈ 143 M MAC;
  - flow, 4 steps: ≈ 12 M MAC;
  - embedders and readouts: ≈ 15 M MAC;
  - total ≈ 0.36 G MAC ≈ 0.72 GFLOP.
- **Forward, backward and recompute:** ≈ 4×, so 2.9 GFLOP per tick, and 293 M ticks ≈ 8.5·10¹⁷ FLOP per epoch.
- **Throughput:** this is a nonlinear, sequential recurrence with exp-heavy elementwise work, the "unfused RNN" case of the GPU fact sheet ([note] gpu-cost-and-mac-inference-2026.md). Assume 15–25 TFLOP/s effective on an A100 80GB, i.e. 10–20 k ticks per second, about 10–30× below the transformer planning rule. That gives **9–16 A100-h per epoch, so 28–48 A100-h for 3 epochs, $50–86 per full run** at RunPod's $1.79.
  - An H100 ($3.99, about 2× faster) costs about the same.
  - A fused Triton kernel for "uptake → flow" could cut this 3–5×. That is open, and not assumed.
- **Sweep:** 16 configurations × 1 epoch on 25 % of the data ≈ 16 × 3–4 h ≈ 50–65 A100-h, **$90–115**. The axes: N₁ ∈ {4k, 8k, 16k}, levels {2, 3}, λ_Φ, the dispersal cap, and τ annealing.
- **Feature extraction (the real cost):** about 880 M person-frames through the reader at 30 fps. At about 5 ms per frame on CPU that is ≈ 1,200 core-h, **≈ $40–150**, plus VAP and F0 on GPU (a few GPU-h). The dominant costs are the time to pull the video and audio (~27 TB raw) near the host, and storage.
- **Programme total:** **≈ $300–600**, with 2× headroom for restarts and evaluation.

---

## §8 Inference spec on the M1 Pro (item 8)

| Item | Estimate |
|---|---|
| active weights (fp32) | 11.4 M ≈ 46 MB (fp16 23 MB) |
| seed bank on disk, with a niche index in RAM | 9.6 M ≈ 38 MB, plus an index ≈ 10 MB |
| state: abundances, fast offsets (8192 × 128), ecotypes, pools | ≈ 5 MB |
| fossils (10⁵ × 300 non-zeros plus text pointers), memory-mapped | ≈ 250 MB on disk; ≈ 50 MB resident |
| runtime (MLX), activations | ≈ 300 MB |
| **Total** | **≈ 0.5 GB**, well inside the ≈ 3 GB budget (the stack measured at 8.9 GB without the state) |
| FLOP per tick | ≈ 0.72 GFLOP forward (§7) |
| ms per tick | compute ≈ 0.4–1 ms on the M1 Pro GPU under MLX, or ≈ 3–5 ms on the CPU's matrix units. Dispatch overhead (≈ 60 kernels × 4 flow steps) dominates: **≈ 5–15 ms per tick estimated**, real-time at 10 Hz and at 30 Hz with a fused step. **To be measured** |
| draft tasting | one extra flow step on a copy per draft: < 2 ms |
| fossil retrieval (every 2 s) | invasion fitness of ≤ 10⁵ sparse fossils against the current residual, by a two-stage index (niche-centroid ANN → exact): ≈ 5 ms |
| nightly consolidation on the Mac | a day of 2 h lived ≈ 72 k ticks, plus equal replay ≈ 216 k ticks × 2.9 GFLOP ≈ 630 TFLOP. At ≈ 1 TFLOP/s effective ≈ 10–20 min of compute; **≈ 1 h with overheads**. Speciation and dormancy are seconds |

**What must be measured on the Mac:**
- ms per tick at 10 and 30 Hz with the full stack loaded, and its p95;
- the number of flow steps needed for the tracking error under live input;
- the support sizes per level;
- peak memory;
- the nightly run time;
- the reader's frame rate with the avatar's own read-back running;
- exp overflow and stiffness events per hour.

---

## §9 Evaluation (item 9)

All of this is information for after the operator's choice (fourth decision). None of it is a selection device.

**Published benchmarks and protocols, as published, used as a floor:**
- **Full-Duplex-Bench v1 and v1.5** ([note] full-duplex-bench.md), run on the whole cascaded system:
  - v1: pause handling TOR ↓, backchannel TOR ↓ / Freq / JSD ↓, smooth turn-taking TOR ↑ / latency, user interruption TOR ↑ / GPT-4o score / latency;
  - v1.5: the overlap scenarios' behaviour classes and stop and response latencies.
- **VAP evaluation** (Ekstedt and Skantze 2022, [note] vap-turn-taking.md): shift/hold balanced accuracy, shift prediction, backchannel prediction and short/long, with the published event definitions, on held-out Seamless (person-disjoint). Compared with the frozen MaAI VAP alone, to show the state adds and does not cost.

**Continual-learning protocols** ([note] lopez-paz-ranzato-2017-gem-metrics.md, de-lange-2023-stability-gap.md, lin-2021-clear-benchmark.md, wolczyk-2021-continual-world.md). Seamless sessions in sequence (pairs recur up to 12 sessions; time is compressed, with consolidation nights between sessions; reports say so).
- **Tasks** are partners or sessions.
- **The score** is the per-tick negative NLL of the self's next features, sign-flipped.
- **Metrics:**
  - the GEM matrix R, with ACC, BWT and FWT, where FWT's baseline is the frozen Seamless-trained model (the deviation from GEM is stated);
  - De Lange's min-ACC, WC-ACC, WF¹⁰/¹⁰⁰ and WP¹⁰/¹⁰⁰ on continual evaluation every lived "hour";
  - CLEAR's next-period score as the headline "lived" number;
  - several session orders;
  - planted change probes: a partner whose baseline shifts, and a partner who returns after a long gap.
- **Design-specific prediction:** a returning partner should show **positive BWT through germination from the seed bank**. Ablation A4 (no seed bank, with dormant species overwritten) should turn BWT negative.

**Long-horizon tests from Seamless sessions in sequence:**
- relationship specificity: does E_j plus the habitat archive improve prediction of j's next session over the population, and over another person's E (the S6 claim in miniature)?
- the bond pool over compressed time: deprivation between sessions, then fast satiation in the first minutes of reunion, read off the intake ι and the seeker guild's abundance.

**M6** (measurements/state-uptake.md, v3): the candidate's n_t is [y^S (256-d); the top-32 apex and predator abundances], centred per person without leakage as M6 requires, in the S1/S2/C1–C3 arms. S2's need-conditioned query is formed from n_t.

**Ablations with predictions derived from the equations (Principle 5):**

| Ablation | Prediction |
|---|---|
| A1: no competition (Cᵀn removed from R, so each species eats the full supply) | supports become dense; explaining away is lost. Posed and genuine smiles both feed the bond guild, so the intake rises for posed smiles; mirror-patch prediction of his next features gets worse |
| A2: no trophic levels (grazers only) | no top-down cascade: mood-congruent perception (apex → P2) disappears; episode time courses lose the overshoot; lag-1 persistence of assemblages falls |
| A3: no dispersal | emergent mimicry and the self patch's prediction of his-to-self contagion vanish; the agent's own face no longer follows his beyond surrogates |
| A4: no abundance gating or seed bank (all niches updated every tick; dormant species overwritten) | BWT negative and min-ACC drops in the stability-gap protocol |
| A5: avatar face clamped (body loop cut) | (i) fewer alternative stable states: lower inertia, faster return; (ii) poorer genuine-versus-posed discrimination in the mirror patch (Rychlowska) |
| A6: bond deficit and relief supplies set to 0 | seeker and relief guilds vanish; behaviour after compressed "isolation" equals behaviour after "reunion" |
| A7: κ̄ = 0 against 1 | the intake is gameable by the agent's own acts in proportion to κ̄; the absorbed rate is unchanged (S2) |

**Emotion-region tests:** the §2 procedure on held-out sessions: ordination, fixed points, the five affective criteria (a)–(e) with their nulls, and need-dependence by planted deficits.

---

## §10 What the design cannot express, and what is open (item 10)

### 10.1 What it cannot express

1. **Signed codes.** All state is non-negative. "The opposite of X" exists only as a competitor or predator of X, never as −X. Linear-algebraic operations a signed RNN does trivially (subtraction of two states, a sign flip) are not available inside the state.
2. **Multistability without support.** NA has one equilibrium for each supply. A mood that persists with no slow species, no body loop and no fossil support cannot exist. A switch of state with no change of input, body or slow level is impossible at the community level. This is a hypothesis built into the design (mood needs a carrier), not a neutral choice.
3. **Order and syntax.** The community has no ordered memory. Sequence order lives only in fossils (episodes) and in Claude. It cannot count turns or hold a plan.
4. **Partner states with no counterpart among its own species.** These are read only as unexplained residual (novelty), never as content. This is Principle 3 taken literally. Under reading (b) (§3), today's avatar would read him mostly through the mouth smile.
5. **Words through the body.** His words enter as e64 tokens, not through the agent's body.
6. **Recursive modelling.** There is no patch for "what he thinks I feel". A third patch would be the natural extension (his model of the agent, fed by the agent's own expression as he sees it), but it is not designed here.
7. **Timing below 100 ms**, beyond the innate reflex species and the turn model.
8. **Identifiability from Seamless.**
   - Species are identified only up to permutation and the niche-space symmetries of the embedders: rotations of z with matching u, and the scale symmetry nᵢ → anᵢ, cᵢ → cᵢ/a, mᵢ → mᵢ/a, which ε breaks.
   - The body pools' setpoints, leaks and κ̄ are innate and not identifiable.
   - The bond guild is identified only relative to the innate keystone species.
9. **Surrogate satiation.** A replay, a video, a third party or a photo with motion can feed the bond need (stated, as in IS-9).

### 10.2 Open parts (plainly)

- **O1. C3 (iii), gameability.** Only bounded by S2. κ̄'s value, and whether contingent warmth should count fully, is an operator-level question.
- **O2. Closed-loop stability with dispersal and the body loop.** Only a small-gain sketch (gain ≈ d_max/ε) exists. The loop's alternative stable states are *wanted*, so "stability" here means boundedness plus bounded tracking error. A precise statement is not written.
- **O3. The discrete flow with a large skew part.** Mirror-prox is assumed adequate. A step-size rule tied to the learned K's norm is not derived.
- **O4. Training throughput.** The sequential nonlinear recurrence is the cost risk. The 10–20 k ticks/s figure is an assumption, and a fused kernel is unbuilt.
- **O5. Whether assemblages are affective** is an empirical question. The §2 criteria could all fail, and then the design would have a rich state with no emotion in it.
- **O6. The bond guild's bootstrap.** q grows from one keystone species by isotope tracing. Whether it grows to the right breadth (warmth in voice and words as well as face), or stays narrow, is unknown.
- **O7. Speciation.** The branching test ignores convergence stability. The thresholds θ_br and θ_inv and the caps are guesses. Founders could proliferate on noise. The nightly filter (positive mean invasion fitness on replay) is the only guard.
- **O8. Face coordinates.** Training with the live reader on Seamless video assumes the cloud extraction is done. With the FAUValue fallback the live and training coordinates differ, and so do reading (a) and reading (b).
- **O9. The number of levels and the form for higher levels.** Linear predation is chosen for monotonicity. Saturating (Holling II) responses would be more realistic, but break monotonicity and can destabilise (the paradox of enrichment). Not explored.
- **O10. The relief guild at all.** If the operator prefers, as under IS-9's Q-IS1 (a), that no learning ride on relief, set the relief tokens' learning effect to zero: keep them as food but exclude them from §5.1(2) and q. The bond need then acts through the deficit and the satiety keystone only. Both variants keep S1–S5.
- **O11. Kokoro's realisation of the prosody targets** (beyond speed) is build work and unverified.
- **O12. Apex persistence across sessions.** How the apex should evolve during long absences (closed-form decay with zero supply is assumed) is not grounded in data.
