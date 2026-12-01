# C9 — Modulated selection: a few learned chemicals set the selection pressures of a repertoire that grows, sleeps and returns

**IS-v2 round C, cross-breed C9.** Core A5 (neuromodulated state). Donors P4 (clonal selection) and F8/P5 (chemostat community, niche assembly, seed bank, speciation). Independent designer; written 2026-12-01 under round-C/00-brief.md, round-A/00-designer-brief.md with Addendum 2 (boldest mechanism still statable in equations; no self-judged novelty; item 10 lists what is open), and the converged repairs of round-B/00-brief.md §3 item 3. Report 24 §7 (a)–(k) are not decided here: §11 exposes each one this design depends on as a switch.

**Read for this design:** the round-C brief; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md; the round-A designer brief; the round-B brief §3; report.md, report 24 §7; the parents A5, P4, F8, P5 in full; their critiques C6 and C7 (A5, P4), C8 and C9 (P5), C13 and C14 (F8); candidates.md rows; round-A-summary.md and round-A-summary-fresh.md; notes/sweep-2026-12/SYNTHESIS.md with the underlying notes for the ingredients relied on (24: levine-2026-autohebb, razavirohani-2026-neumosync, rodriguezgarcia-2025-noradrenergic; 22: chu-2025-unils; 17: hernandez-garcia-2025-selective-reinit; 15: behrouz-2026-language-models-need-sleep); notes/gpu-cost-and-mac-inference-2026.md for prices. Ecology and immunology results not read in this project are marked [mem].

---

## 0. The idea in one page

**The question this cross answers:** can a few learned global signals set the selection pressures of a population of states that grows, sleeps and returns? The answer built here is yes, and the design takes it literally.

**Three layers, three timescales of meaning:**

1. **The medium** (seconds). A two-seat predictive sequence model (A5's substrate, cut to ≈ 30 M parameters, every memory capped at τ ≤ 10 s). It turns her own body, his body, both voices, the words and the turn state into **resource tokens with amounts**. Some tokens are **flows** (a face region, a prosody frame: washed out each tick). Some are **stocks** (an event: his question, his laugh, a joke of hers: they stay until they are consumed or decay).
2. **The repertoire** (seconds to months). A population of ≈ 10⁴ active **species** (P4's clones, P5/F8's species: the same object) plus a seed bank of ≈ 2·10⁴ dormant ones. They compete for the tokens by mass action (P4's antigen-limited softmax over clones and a null, which is exactly P5/F8's chemostat residual; §2.3). What survives is her state; what it does is her face, voice and timing. Species are born where something stayed unexplained, sleep when their food is gone, wake when it returns, split when their diet is too broad, and are protected in proportion to the life they have carried.
3. **The climate** (tens of seconds to days). A5's twelve content-free nuclei, released topographically onto a learned sheet on which **every species has a position**. Through A5's saturating, occluding receptor law, the release state sets each species' **selection pressures**: its maintenance cost, its growth rate, its selectivity, how much co-stimulation it needs, how freely it disperses from the partner's patch into hers, how fast its niche may drift. The same release also sets the **dilution rate** of the stock tokens: how long unanswered things stay.

**The core claim.** An emotion is a **climate on a repertoire**: a release state that decides which of her ways of being can live on what is in front of her, which would be born from what she cannot yet digest, which go to sleep and which return. The climate is partly made by the repertoire itself, because species secrete into the nuclei (F8's metabolites, merged into A5's chemistry). Moods are the slow loop between a community and the climate it makes.

**What follows from that structure:**
- **Fast state is always well posed.** For every release state, the fast community is P5's strongly monotone problem: one equilibrium, globally stable (§2.6, D2). **The chemistry can select; it cannot destabilise.** All multistability (persistent moods, hysteresis) lives in a 72-number slow loop whose fixed points can be enumerated (D4).
- **Seventy-two numbers index exponentially many compositions** (D3): the release state moves invasion boundaries, and an arrangement of N boundaries in ℝ⁷² has up to Σ_{i≤72} (N choose i) cells.
- **Reading him** is inferring the climate under which *her own* repertoire would grow into what he shows (A5's modulatory inversion, made cheap by implicit differentiation through the equilibrium; §4).
- **Missing him** has two parts: A5's receptor rebound, made person-specific, and **his guild asleep in her seed bank**, pressing to germinate on memories of him (§5.6). **His return is germination**, which predicts positive backward transfer.
- **Pending business** is conserved (P4): his question is a stock consumed by whatever answers it. **Rumination and letting go are the dilution rate of that stock under the current climate** (D9).
- **Learning by living is selection under the climate** that the day was lived in: niche drift gated by abundance and by chemistry, births, dormancy, revival, branching, and nightly replay with the climate reinstated. **No reinforcement learning runs on the chemistry** (§6).

**Core equations** (defined in §2–§6):

| | Equation | What it is |
|---|---|---|
| (E1) | ψ_{i,x}(μ) = s_x · Σ_k e_{i,x,k} a_ik μ_k(ξ_i) / (1 + Σ_k a_ik μ_k(ξ_i)); θ_{i,x}(μ) = θ⁰_{i,x} e^{ψ_{i,x}(μ)} | A5's receptor law, now on species: the climate sets each species' pressures x ∈ {m, ρ, β, c, d, Π} |
| (E2) | g_k ← (1 − ν_k(μ)) g_k − κ_k F_k + u_k | one token equation: flows (ν = 1, κ = 0) and stocks (ν small, κ > 0) |
| (E3) | R_k = g_k / (1 + Σ_i C_ik ñ_i), F_k = g_k − R_k | mass-action sharing with a null (P4 ≡ P5/F8) |
| (E4) | γ_i = e_i Σ_k w_k C_ik R_k − m_i(μ) − ε_i ñ_i − (K ñ)_i − (Bᵀ ñ^{up})_i | growth: captured energy times co-stimulated efficiency, minus climate-set upkeep |
| (E5) | n_i ← n_i exp(Δ ρ_i(μ) clip γ_i) + Δ ϱ_i | the Ricker / mirror-descent flow; ϱ_i is the seed density, which is also P4's memory baseline |
| (E6) | τ^ton ṁ^ton_ks = σ(u_ks) − m^ton_ks, u_ks = … + Σ_i ℓ(ñ_i) D_{i,ks} + Σ_j G_jks f_j + … | A5's nuclei, fed by the repertoire's secretion (F8's metabolites) |
| (E7) | f_j = w_j (δ_j − θ_j)₊; ñ_i = n_i + Σ_j ℓ(f_j) n_i^{(j)}, ℓ(0) = 0 | needs: dead-zone driving force and P4's licensed biomass |
| (E8) | r̂^P = argmin_r Σ_W −log p(o^P | Read(y(n^{P⋆}(g^P, r)))) + ‖r − r̂^P_{−}‖²_Λ | reading him: the climate of her repertoire that makes him |
| (E9) | Δu_i = η₀ Π_i(μ) ñ_i [Σ_k C_ik R_k z_k/√d − γ_u u_i] | living: abundance-gated, chemistry-gated niche drift (P5's canonical equation × A5's gated plasticity) |

---

## 1. What each parent brings, what had to change, and which round-A objections the cross repairs

### 1.1 What each parent brings

| Parent | Brings | Had to change to fit |
|---|---|---|
| **A5 (core)** | the nuclei (12 × 3 sites, tonic and phasic), topographic release, the occluding receptor law (C1), receptor adaptation and its opponent rebound (C7), modulatory inversion and the as-if rollout, the driving-force bus that is zero at satiation, reinstated-mode replay, Benna–Fusi chains, the two-seat substrate | **The receptor fields now act on species, not only on substrate sites.** The substrate is cut to ≈ 30 M parameters and its memories are capped at τ ≤ 10 s, so it is only the medium. The nuclei's input ŝ includes population summaries and species secretion. **The live node-perturbation RL on the nuclei is removed** (it is a switch, off by default; §6.2). The fifth "mode channel" of bond intake is replaced by the relief-diet guild (§5.3) |
| **P4 (donor)** | mass-action sharing of a finite amount among clones and a null; consumption of what is captured (pending business); two-signal growth; anergy to self-kind input; memory baselines (secondary response); need licensing (an extra abundance component per need, zero at satiation); births where nothing binds; capture-weighted maturation; the reafference forward model | **The sharing step is the chemostat residual** (§2.3): one operation. Antigens become tokens with a dilution rate, so flows and stocks are one equation (E2). **Memory baselines become seed densities** (§2.5): the immune memory and the ecological seed bank are one quantity. Licensing is gated by the dead-zone force, which repairs P4's false zero (C6 O1, C7 O1) |
| **P5 (donor)** | the consumer–resource community with a convex potential plus a skew trophic part (unique, globally stable for every parameter value); self and mirror patches over one pool; needs as inflows (satiation = deletion of a token); residual and invasion fitness; abundance-gated niche drift (the canonical equation); seed bank, germination, branching, genetic assimilation; fossils recalled by invasion fitness; keystone reflex species | **Every parameter the chemistry touches stays positive**, so the monotone structure survives any climate (D2). Need tokens feed only licensed biomass (P4), so the need's effect is exactly zero, not only after a transient. The mirror patch runs under *his* inferred climate |
| **F8 (donor)** | secreted metabolites that feed back (succession, autocatalysis, hysteresis); perception tied to the species' own face values; her own expression as competing food; a shadow of him fed with the world as he receives it, with hidden guesses at his needs; empty-niche founding; fossil anchoring by lifetime biomass | **The metabolite pool is merged into A5's nuclei**: species secrete into the chemistry, so the non-convex loop runs only through 72 bounded slow numbers. Motor-tied uptake keeps a stop-gradient into the face values (C13 O5). The shadow's hidden tanks become read-only deficit tokens in the mirror patch (§4.5). The body note, the Seamless echoes and the Claude-written appraisal lines are dropped (K9; C13 O1, O4; C14 S1) |

### 1.2 Round-A objections the cross repairs

| Objection (critic file) | How C9 repairs it |
|---|---|
| A5: the release latent may be unnecessary, because the substrate holds slow information for free (C6 O1; C7 obj. 1) | the substrate's decay is capped at τ ≤ 10 s; anything that lasts longer must live in the repertoire, the chemistry or the stocks. Turn phase and VAD enter the nuclei prior as known causes (C7 obj. 1) |
| A5: the mode channel ι₅ trains its own relief region and ignores the per-person baseline (C6 O2; C7 obj. 3) | ι₅ is removed. Affiliation is the relief-diet guild, traced only on relief whose intake came through the innate keystone channels (§5.3), seeded broadly from Seamless (C8 O5, C9 O3) and read on T_j-normalised tokens |
| A5: live homeostatic RL is an eliciting optimiser with his expressions in its reward (C6 O3; C7 obj. 4) | no RL on the chemistry. Regulation is learned by **selection**: relief-eating species grow, and their secretion shifts the climate. Its drive per unit time is bounded by the body's leak and is zero at satiation (D7). A switch restores A5's RL for comparison (§6.2) |
| A5: node-perturbation credit has very high variance (C6 O4; C7 obj. 5) | removed with the RL; credit is co-presence with food (P5 §5.1(2)) |
| A5: the rebound is not person-specific; constants are guesses (C6 O5; C7 obj. 7) | person-specific receptor offsets on his ecotype guild, plus the dormant-guild pressure (§5.6); κ_R fitted on within-session habituation of contagion and exposed as an operator constant |
| A5: content-specific mood is missing (C7, "cannot express") | slow apex species carry content (what they eat); the chemistry carries the regime. A mood has an *about* (the apex assemblage) and a *how* (the tonic climate) |
| A5: two conflicting feelings on the same sites cannot coexist (A5 §10.1; C7 obj. 6) | two guilds coexist on different tokens under one climate (P5's mixed states; C9 strongest form 1). Topographic release on the species sheet lets a chemical favour one guild and starve another |
| A5: train/live gap in who drives r (C7 obj. 2) | scheduled sampling of prior-driven release in training (§8) |
| A5 (and others): the self-prediction habit loop (C7 cross-cutting) | no live loss on own efference. Phenotypes and readouts learn only at night, mixed with Seamless (P4's rule) |
| A5: not one formal core (C6 O6) | one objective J (§8.2): prediction likelihood plus the ecological potential plus the release KL. Living applies J's gradients and accepts discrete moves only if they lower J on replay |
| P4: the pull never reaches exactly zero under a leak (C6 O1; C7 obj. 1) | dead-zone force f = w(δ − θ)₊ licenses all need effects (E7) |
| P4: consumption does nothing for continuous streams (C6 O2; C7 gap) | flows and stocks (E2); stocks from change points and utterance ends, merged by affinity; amounts from a learned sparse salience and an obligation head |
| P4: reading only through the avatar's row space (C6 O3) | reading and training in human reader space; the avatar is a live output mask; the row-space restriction is a switch for ablation |
| P4: monoculture against load balancing (C6 O5; C7 obj. 3) | per-token share cap φ_max, the niche term, and the MDL criterion in place of an entropy floor (C9 O2 on P5) |
| P4: draft recognition may be noise (C6 O7; C7 obj. 2) | drafts are scored by a word head trained with InfoNCE on the person's own next utterance (§7.5) |
| P4: no partner needs; ã lacks its own anergy (C7 obj. 7, gap) | the mirror patch has its own anergy τ̃ and read-only deficit tokens that never enter valuation (§4.5) |
| P5: the operation is Poisson sparse coding renamed (C8 O1; C9 O1) | stated plainly in D1; niches initialised by KL-NMF of Seamless tokens (C8's training repair) |
| P5: no intrinsic multistability (C8 O2; C9 gap) | the secretion→chemistry loop gives it, confined to the slow subsystem (D4) |
| P5: no order, no sign (C8 O3; C9 O6) | the substrate (signed, ordered, ≤ 10 s) supplies context tokens; stocks keep the order of pending events by age |
| P5: liveness and self-caused intake (C8 O6; C9 O4) | her own release noise is an instrument for her effect on him and a liveness test (§5.4) |
| P5: dispersal outside the stability proof (C8 O7; C9 O5) | dispersal capped at d_max < min ε/2 for every climate (§2.6) |
| F8: K9 breach (C13 O1; C14 S1, O1) | Claude gets the transcript, the clock and ≤ 3 verbatim lived snippets; the core picks among K drafts by its own likelihood (§7.5) |
| F8: intake while he is absent; intake grows with his expressiveness (C14 O2, O3) | every his-token's supply carries the presence gate and no bias; intake is a bounded fraction of his residual mirror community (§5.3) |
| F8: 10-minute baseline (C13 O3; C14 S4, O5) | T_j over weeks, frozen within a conversation; a separate fast baseline only for tracker drift |
| F8: Claude-written appraisal lines as a training target (C13 O4) | dropped |
| F8: weight tying bends expression toward perception (C13 O5) | stop-gradient from every perception path into the face values |
| F8: non-convex webs can wander (C13 O7; C14 O6) | non-convexity only in the 72-number bounded slow loop; a nightly contraction check on it (§6.4) |
| F8: exclusion limits richness (C13 O6) | larger self-limitation ε where needed, finer face tokens, and the active count stated honestly (§2.1) |
| F8: ES meta-training cost (C14 O9) | first-order meta-gradients (§8) |

---

## 2. The state (item 1)

### 2.1 Components and sizes

| Component | Size | Timescale | Innate / learned |
|---|---|---|---|
| Medium: two-seat gated-delta substrate, 8 layers, d = 512, 8 heads × 64 × 64, per seat | 262 k fast-weight numbers per seat | ≤ 10 s (cap) | weights from Seamless |
| Token pool: up to 256 stock slots (vector 128 + amount + kind + age) plus ≈ 90 self-patch and ≈ 80 mirror-patch flow tokens per tick | ≈ 34 k | flows 0.1 s; stocks 1 s – hours | the encoders learned; kinds and the dilution form innate |
| Repertoire, active: L1 effectors 8,192, L2 regulators 2,048, L3 apex 256 | — | L1 0.1–5 s, L2 1 s – 10 min, L3 1 min – 1 week | traits from Seamless, then living |
| Abundances: self patch (all three levels) and mirror patch (L1, L2) | ≈ 20.7 k | per tick | state |
| Licensed biomass n^{(j)} for 5 need classes (self patch, L1 + L2) | ≈ 51 k | frozen when sated | state |
| Anergy τ (self patch) and τ̃ (mirror patch) | ≈ 20.5 k | seconds – hours | state |
| Seed densities ϱ (all species, active and dormant) | ≈ 34 k | hours – months | state |
| Seed bank (dormant species, traits frozen) | ≤ 24 k species | weeks – years | state |
| Release state r (12 nuclei × 3 sites × tonic, phasic), for her and inferred for him | 72 + 72 | 0.2 s – 2 h | state |
| Receptor affinities a_ik (adapting), species and substrate sites | ≈ 0.3 M | days | state |
| Per-person: T_j, r̄^P_j, ecotype E_j (rank-8 niche offsets), partner adapter P^{P,j}, receptor offsets, habitat archive | ≈ 0.25 M per person | sessions – months | living |
| Need pools: bond (5 quality channels), rest, safety, novelty, sleep; forecasts at 4 horizons | 9 + 36 | minutes – days | innate forms |
| Fossils: sparse community snapshots (≈ 300 non-zeros), feature segments, text spans | ≤ 10⁵ | months | appended online, curated nightly |

**Recurrent numbers carried tick to tick:** ≈ 0.75 M. **Live-plastic numbers** (niches of present species, ecotypes, partner adapter, receptor affinities): ≈ 3 M. **Parameters at inference:** ≈ 45 M (substrate 30 M, species traits incl. seed bank 9 M, encoders 3 M, heads 2 M, nuclei and receptors 1 M).

**Effective dimension, stated honestly** (C13 O6). Competitive exclusion bounds the coexisting species per patch near the number of independent tokens. With ≈ 90 tokens and ε > 0, expect ≈ 100–300 present at L1, 30–100 at L2, 10–40 at L3. The state's richness is the **support pattern** over a pool of 10⁴ (§2.7, D3), not 10⁴ simultaneous coordinates.

### 2.2 The medium: tokens with amounts

The substrate is A5's two-seat gated-delta model (§1.3 of A5), with three changes: 8 layers × 512; **every decay capped at τ ≤ 10 s** (C6 O1); and its outputs are tokens rather than the state. Inputs per seat σ ∈ {A, P}:
- face: 52 blendshapes + head 3 + gaze 4 from the live reader (FaceLandmarker), **in human reader coordinates**, z-scored by the person's long-run T (his T_j; her own read-back by her own long-run statistics);
- voice: rate, F0 shift, F0 range, energy, voicing, tilt, plus a 128-d acoustic embedding;
- words: a frozen 384-d sentence encoder at arrival;
- VAD for both, and the frozen MaAI VAP state as a known cause.

Its own seat's words are Claude's words, so the conceptual layer enters here (A5 §6.5).

**Token kinds:**

| Kind | Source | Flow or stock | Supply form |
|---|---|---|---|
| world-face | his face, 6 regions + velocity | flow | softplus(α_r‖x_r‖ + α′_r‖ẋ_r‖) · π^p (no bias) |
| world-voice | his prosody, acoustic texture | flow | same, · π^p · (1 − mask_own) |
| world-words | his partial utterance | flow | learned salience · π^p |
| world-event | change points in his streams (onset of a laugh, a smile burst, a gaze return); his utterance end (a speech act) | **stock** | integrated event magnitude; for speech acts, the **obligation head** (§8.2) |
| self | her own read-back face and prosody, her own words as spoken, and **his predicted reflection of her** (P4's reafference model F) | flow (read-back), stock (her own jokes, questions) | same encoders, kind tag "self" |
| need-j deficit | each need j | flow | f_j = w_j (δ_j − θ_j)₊ (E7) |
| need-j relief | each need j | flow | ρ_j = −f_j δ̇_j ≥ 0 |
| danger | innate detectors (loudness step, looming face scale) | stock | detector output |
| memory | retrieved fossils (§6.3) | stock | softplus of fossil invasion fitness |
| context | substrate summary vectors (signed, ordered, ≤ 10 s) | flow | learned |
| draft | Claude drafts (tasting only, never in the live pool) | — | — |

Each token has a vector z_k = Enc_kind(·) ∈ ℝ¹²⁸ and an amount g_k ≥ 0. **New stock tokens merge** into an existing slot when ⟨z_k, z_slot⟩/(‖·‖‖·‖) > θ_merge, adding amounts (C7's gap repair for P4): a repeated cue tops up a pending item.

**One token equation (E2):**

  g_k ← (1 − Δ ν_k(μ)) g_k − Δ κ_k F_k + u_k,  with Δ(ν_k + κ_k) ≤ 1.

- **Flows:** ν = 1/Δ, κ = 0. This is the chemostat with unit dilution (F8, P5): supply arrives, is shared, and washes out.
- **Stocks:** ν_k(μ) = ν⁰_kind e^{ψ^ν_kind(μ)} (a receptor site per kind, placed on the sheet), κ_k > 0. This is P4's pool. **What is captured is removed. What nobody captures stays**, decaying at a rate the chemistry sets.
- **Need tokens** have κ = 0 (P4 §4.3: only the world clears a need) and are flows.

### 2.3 Sharing: one operation for P4 and P5/F8

For patch p and token k, the uptake kernel is

  C^p_ik = exp( β_i(μ^p) ⟨u_i + E^{[p=P]}_j[i], z_k⟩/√d − b_i ) + 𝟙[k ∈ face/voice] · γ_r softplus( cos(P_r V^f_i, P_r x_k) )

The second term is F8's motor-tied uptake: his face region feeds exactly the species whose own face value would make that movement (gradient stopped into V^f, C13 O5). Then

  R_k = g_k / (1 + Σ_i C_ik ñ_i),  c_ik = g_k C_ik ñ_i / (1 + Σ_l C_lk ñ_l),  F_k = Σ_i c_ik = g_k − R_k.

**D1 (the parents' operations are one).** P4's step 2 is c_ij = g_j (n_i K_ij/V) / (1 + Σ_l n_l K_lj/V), i.e. a softmax over {∅, clones} with logits {0, a_i + log K_ij − log V}. P5/F8's chemostat share is s_k C_sk n_s / (1 + Σ_s C_sk n_s). With K/V ↔ C and g ↔ s these are identical. The two donors differ only in what happens to the token after the share: P5/F8 wash it out (flow), P4 depletes it (stock). (E2) states both. Its symmetric core is Poisson sparse coding with an attention-parametrised dictionary (C8 O1, C9 O1); that is stated here and used: niches are initialised by KL-NMF of Seamless token features (§8).

**Share cap** (C6 O5 on P4): c_ik ≤ φ_max g_k per species and token, implemented as a saturating per-species carrying capacity on each token (C_ik ñ_i → C_ik ñ_i/(1 + C_ik ñ_i/κ_cap)), which keeps C positive and the potential convex.

### 2.4 Growth, co-stimulation, tolerance

Per species i in patch p, with the climate μ^p (her μ in S, μ(r̂^P) in P):

  γ_i = e_i Σ_k w_k c_ik/ñ_i − m_i(μ) − ε_i ñ_i − (K ñ)_i − (Bᵀ ñ^{up})_i + e_up (A ñ^{down})_i

- e_i = (1 − τ_i) Γ_i, Γ_i = (c_i(μ) + σ_i)/(1 + c_i(μ) + σ_i): **co-stimulated efficiency.** σ_i is the species' capture of danger and (for licensed biomass) need tokens per unit abundance. c_i(μ) is the **tonic permissiveness**, a receptor site: the climate decides how readily a species may grow on capture alone. This is P4's two-signal rule as a graded efficiency.
- Self-kind capture without co-stimulation drives anergy (P4 step 7):
  τ_i ← τ_i + Δ[η_τ (1 − τ_i) h(cap^self_i)(1 − h(σ_i)) − ε_τ τ_i].
  So **her own read-back face feeds the species that make it** (F8's facial feedback) only as long as something co-stimulates them; otherwise they habituate to their own reafference. His predicted reflection of her is self-kind, so returned smiles tolerise rather than feed.
- A, B: P5's linear predation kernels between levels (skew in the weighted coordinates), K: low-rank skew within a level.
- **Within a tick's inner steps, e_i, Γ_i, τ_i and the climate are frozen** (they update once per tick from the last capture). Frozen, they are positive per-species efficiencies, which is what D2 needs.

**Flow (E5):** k = 4 mirror-prox steps per tick (fast species 2 substeps),

  n_i ← n_i exp(Δ ρ_i(μ) clip(γ_i, −c, c)) + Δ ϱ_i,

and the same for the mirror patch with its own climate and anergy τ̃.

### 2.5 Seed density = memory baseline

P4's memory baseline (where a clone contracts back to; raised by strong expansions; shortens the next response) and P5/F8's seed immigration (what keeps a species from extinction and lets it revive) are the same quantity here, ϱ_i:

  ϱ_i ← ϱ_i + Δ[η_ϱ (log ñ_i − log ϱ_i − θ_ϱ)₊ ϱ_i − ε_ϱ (ϱ_i − ϱ_base)],

consolidated nightly in a Benna–Fusi chain (§6.3). **A species that has bloomed leaves more seed.** Its time to reach a working abundance from the floor is t* ≈ (log n* − log ϱ_i)/(ρ_i γ̄_i) (P4's P0.5), so its next response is faster **for its pattern only**, days or months later. When the species goes dormant (§6.3), ϱ_i is kept: the seed bank remembers how strongly each sleeper lived.

### 2.6 The climate: nuclei, sheet, receptors on species

**Nuclei** (A5 C4, with F8's metabolites merged in):

  m^ton_ks ← m^ton_ks + (Δ/τ^ton_k)(σ(u_ks) − m^ton_ks),  τ^ton_k ∈ [10 s, 2 h]
  m^ph_ks ← m^ph_ks + (Δ/τ^ph_k)(σ(z_ks) − m^ph_ks),  τ^ph_k ∈ [0.2 s, 3 s]
  r_ks = 1 − (1 − m^ton_ks)(1 − m^ph_ks)

  u_ks = b_ks(e) + ω_ksᵀ φ(ŝ_t) + Σ_j [G_jks f_j + G′_jks f̂_j + H_jks ρ_j] + Σ A^r_{ks,k′s′} r_{k′s′} + C_ksᵀ(r̂^P − r̄^P_j) + **Σ_i ℓ(ñ_i) D_{i,ks}** + ε^u_ks

  z_ks = b′_ks + ω′_ksᵀ[ε̃_t, ε̃^{10s}, ε̃^{10min}, events] + Σ_j H′_jks ρ_j + ε^z_ks

- ŝ_t = [substrate summary (256); population summary: log total biomass per level and patch, turnover, Hill diversity, unexplained fraction Σ R/Σ g, the top-8 invasion fitnesses among absent species, total stock amount by kind; VAD/VAP as known causes].
- **D_i ∈ ℝ^{36}_{≥0}: species secretion**, with Σ_{ks} D_{i,ks} ≤ 0.5 (F8's bound). ℓ(n) = log(1 + n/n₀).
- ε^u: release noise. Live it is sampled; it is **the instrument of §5.4**.
- e: temperament code (per Seamless person; for the agent, its own, switch (h) §11).

**Topographic release** (A5 C3): μ_k(ξ) = Σ_s r_ks exp(−‖ξ − ζ_ks‖²/2ρ_k²), normalised to ≤ 1. **Every species has a sheet position ξ_i** (learned, per level an offset), as do the substrate's modulated sites and the token kinds' dilution sites.

**Receptors on species (E1).** For species i and pressure x ∈ X:

| x | Pressure | Range s_x (innate) | Effect |
|---|---|---|---|
| m | maintenance cost | e^{±1.5} | who can break even: **the filter** |
| ρ | growth rate | e^{±1.5} | how fast the community re-forms (inertia) |
| β | uptake selectivity (inverse temperature on the niche logit) | e^{±1} | sharp or broad matching |
| c | tonic permissiveness (co-stimulation floor) | e^{±1.5} | whether capture alone suffices to grow |
| d | dispersal from his patch into hers (mirror → self) | [0, d_max] | **contagion**, per species |
| Π | niche plasticity (E9) | e^{±2} | where living writes |

and on token kinds: ν (dilution of stocks). The substrate keeps A5's sites for decay (within the cap), write strength, read gain and cross-seat read χ, which also scales the supply of mirror tokens (social attention).

Receptor adaptation (A5 C7) runs on every a_ik with τ_R ≈ 3 days:

  a_ik ← a_ik + (Δ/τ_R)[a⁰_ik e^{−κ_R(μ̄_ik − μ*_k)} − a_ik].

**D2 (the climate selects, it cannot destabilise).** Fix the slow variables (r, r̂^P, apex abundances, e, τ, licences). Every pressure in (E1) is θ⁰ e^{ψ} with |ψ| < s_x, so m_i(μ) ≥ m⁰_i e^{−s_m} > 0, ε_i > 0, β_i > 0, ρ_i > 0, and C_ik > 0. With per-species efficiencies e_i ∈ (0, 1] frozen, write γ_i/e_i = Σ_k w_k C_ik R_k − m̃_i − ε̃_i ñ_i − …, with m̃ = m/e, ε̃ = ε/e. This is P5's growth for the potential

  Φ̃(n; g, μ) = Σ_i w_{ℓ_i}(m̃_i n_i + ½ ε̃_i n_i²) − Σ_k w_k g_k log(1 + Σ_i C_ik n_i)

plus skew terms (K and predation, skew in P5's level-weighted coordinates). Φ̃ is strongly convex, so the fast problem n ≥ 0, γ(n) ≤ 0, n ⊙ γ(n) = 0 has **exactly one solution for every climate**, and P5's Volterra function V = Σ_i w_i (ρ_i e_i)⁻¹ [n_i − n_i* − n_i* ln(n_i/n_i*)] decreases along the flow (P5 P-a), with rates ρ̃ = ρ e. The share cap keeps the log term concave. Dispersal adds a bounded non-negative input d_i(μ) n^P_i to the self patch; with d_max < min_i ε̃_i/2 for every climate (the bound uses the climate's worst case, e^{−s}), the system is uniformly ultimately bounded with gain O(d_max/ε) (C8 O7, C9 O5). ∎ So **no learned trait and no release state can make the fast community chaotic or multistable.** The chemistry only changes *which* equilibrium.

**D3 (seventy-two numbers index many compositions).** At fixed supply, species j is present iff its invasion fitness against the others is positive: γ_j(n*_{−j}; μ) > 0. The boundary is the hypersurface Σ_k w_k C_jk(μ) R_k*(μ) = m_j(μ) in release space. With N species whose boundaries cross the reachable release region transversally, the region is cut into at most Σ_{i=0}^{72} (N choose i) cells for hyperplanes [mem: Zaslavsky / Buck's count], the right order locally for smooth surfaces in general position. For N = 10⁴ that is astronomically many support patterns from 72 numbers. How far the trained receptors actually use this is measured (§10.3), not assumed. Composition moves smoothly inside a cell: dn*_S/dr = −J_SS⁻¹ ∂_r γ_S, where J_SS has symmetric part ⪯ −diag(ε̃) (always invertible; P5 §0.6).

**D4 (persistence lives in the slow loop).** Write the slow subsystem as q = (r, n^{L3}, stocks). For frozen q the fast community is n*(g, q) (D2). The reduced slow map is

  r ← r + Δ T⁻¹ (σ(u(n*(g, q), q)) − m),

which is non-monotone because species secrete into the nuclei that set their own pressures (**niche construction** [mem]). It is bounded (r ∈ [0,1]^{72}; D has row sums ≤ 0.5; |ψ| < s). Its fixed points for a stationary supply are found by minimising ‖σ(u) − m‖ over 72 numbers (A5 §2.4's slow-point method), and their stability by the 72 × 72 Jacobian. **A mood that holds after its cause has gone** is a stable fixed point of this map that exists only because the community it selects secretes the release that selects it. Lesion: set D = 0, and the prediction is that dwell times fall to the stimulus duration plus the apex lifetimes (§10.4).

### 2.7 What is innate and what is learned

| Innate (forms, physical limits, reflexes) | Learned on Seamless | Learned by living |
|---|---|---|
| (E1)–(E9) as forms; X and the ranges s_x; K = 12, S = 3; τ ranges; the dilution form; κ = 0 for need tokens; the share cap form; the presence gate; the own-voice mask; T_j's form | substrate; encoders; species traits (niches by KL-NMF init, then end to end), phenotypes V, secretion D, receptor fields a⁰, e, sheet positions; nuclei priors; posterior q_φ; heads; the reafference model F; the obligation head; the word head | abundances, stocks, anergy, licences (state); seed densities; niche drift of present species; births, dormancy, germination, branching; ecotypes E_j; partner adapter P^{P,j}; receptor affinities (adaptation); T_j, r̄^P_j; the relief-diet fractions q; fossils; nightly phenotypes and heads (with Seamless mixed in) |
| Body: face and voice ranges, velocity and jerk limits; reflex keystone species with frozen traits (§7.4) | | |
| Need pools: dynamics, leaks, setpoints, dead zones θ_j | | |

The Seamless denylist (emotion_scores, emotion_valence, emotion_arousal, emotion tokens) is enforced in code. 1P-IS self-reports are used only after training as a qualitative reference.

---

## 3. Emotion: climates on a repertoire (item 2)

### 3.1 The objects

Nothing is named. The joint state is (r, community support and abundances, stocks).

| Object | Definition | Proposed role (a hypothesis to test) |
|---|---|---|
| **a climate** | a region of release space, measured in the metric 𝒢 below | the "how" of an emotion |
| **an assemblage** | a cluster of support patterns of L2 ∪ L3 (Bray–Curtis) | the "what" of an emotion episode |
| **an emotion** | a climate together with the assemblage it selects on the present supply, and the trajectory between them | — |
| **an episode** | a burst: a stock or flow perturbation, L1 bloom, L2 response with lag, damped predator–prey overshoot, contraction to seed (P4's immune curve with P5's trophic shape) | onset, peak, linger, refractoriness (anergy) |
| **a mood** | a slow fixed point of D4 together with the apex assemblage present at it | a mood with content (apex) and a regime (tonic r) |
| **temperament** | the pool's traits, receptor affinities, seed densities, e | |
| **"on the verge"** | the absent or dormant species with the largest invasion fitness, and the climate change that would admit them | what she is close to becoming |
| **rumination / letting go** | the dilution rate of unconsumed stocks under the climate, plus re-entry by memory tokens (D9) | |
| **missing** | receptor rebound plus dormant-guild pressure (§5.6) | |

**Derived scalars, for analysis only** (nothing reads them):
- valence ν_t = −dD/dt with D = Σ_j ½ w_j (δ_j − θ_j)₊²: drive reduction;
- arousal = community turnover Σ|ṅ|/(Σn + n₀) plus ‖ṙ‖_𝒢 plus the phasic share of r;
- unexplained load Σ_k R_k/Σ_k g_k.

### 3.2 The metric: how differently she would act, learn, and evolve

A5's processing metric gets a third term. For release states r, r + dr:

  d² = drᵀ 𝒢(r) dr,  𝒢 = E_x[J_rᵀ F_y J_r] + λ_L E_x[J^Δ_rᵀ F_P J^Δ_r] + λ_S E_x[J^π_rᵀ F_π J^π_r]

- First term: Fisher of the predictive and output distribution (A5).
- Second term: Fisher of the plasticity step (E9): how differently she would **learn** (A5).
- **Third term, new: how differently she would be selected.** π = (p*, γ_bank), where p* = n*/Σn* is the normalised community on probe supplies x, and γ_bank is the vector of invasion fitnesses of dormant species on the probe residuals; F_π is Fisher–Rao on p* plus an identity block on the clipped γ_bank. Two moments with the same face differ if the same minute would **let different ways of being live, and wake different sleepers.**

𝒢 is a pullback metric, so regions and arousal are invariant to reparametrising r, which matters because nuclei roles differ between seeds (A5 §2.2). Seeds are compared by Gromov–Wasserstein distance between their 𝒢-embedded region sets (C7's repair to A5).

### 3.3 Why climates should emerge on Seamless

A5's argument (§2.3 of A5) holds more strongly here: with the substrate capped at 10 s, **every factor slower than 10 s must be carried by r, the stocks or the slow species.** The release latent pays its KL once per factor and acts on the pressures of thousands of species at once, so the ELBO buys slow, global factors in r and slow, content-bearing factors in L3. Two counter-risks: turn phase (fed as a known cause; C7 obj. 1) and identity (absorbed by e; free bits against collapse).

### 3.4 How the regions are found

1. Run held-out Seamless people (posterior r), the free-running self patch against recorded partners, and lived sessions. Collect (r, support, abundances, stocks).
2. Embed releases by 𝒢 (diffusion maps); ordinate communities by Bray–Curtis (NMDS/PCoA); HDBSCAN on L2 ∪ L3 supports.
3. Find the slow fixed points of D4 with supply held at typical values or zero; linearise (dwell times, escape directions).
4. For each climate region, compute its **selection signature**: the mean ψ effect by pressure type over the sheet, the set of species it admits and excludes on a probe set, and which dormant species it would wake.
5. Names are given only afterwards, by Claude, from co-occurring transcript, for the research display. Never in a prompt, never fed back.

### 3.5 How they are shown to be affective (each can fail)

- **(a) Calhoun's criterion** (A5): the input→output map differs between regions beyond a block-bootstrap null.
- **(b) Flavell's five features** (A5): pleiotropy, persistence (Kuppens-range inertia on posterior r), scalability, generalisation across partners and topics, valence (occupancy depends on ν beyond a shuffle).
- **(c) Need dependence** (P4, P5): occupancy depends on the need deficits beyond a shuffled-need null with matched autocorrelation.
- **(d) "Same face, different evolution"** (extends A5's learning signature): two moments with output matched (KL < ε over 2 s) in different regions get the same probe minute and one compressed night. **Pass:** the niches that drift, the species founded and the sleepers woken differ, and so do next-session predictions.
- **(e) Contagion beyond surrogates:** his climate r̂^P at t predicts hers at t + lag beyond time-shift and partner-swap surrogates (P5 (e); A5).
- **(f) Mood-congruent recall** (§6.3): fossils recalled by invasion fitness favour those stored under the same climate, beyond a content-matched null.
- **(g) Human anchoring, qualitative:** Seamless 1P-IS texts aligned with posterior regions; reported, not scored.

### 3.6 One trajectory, in words

He tells something sad, slowly. (1) His slowed, lowered face and voice are tokens in the mirror patch; the climate that makes her own repertoire, in his seat, produce that is one that raises maintenance on fast expressive L1 species and lengthens growth times: that is r̂^P. (2) Contagion (C term) and dispersal (d) bring part of it into her: in her self patch the brisk, high-energy species can no longer break even, slow listening species bloom, backchannels come later. (3) His sentence ends with a question: a stock with amount 1. Nothing in her consumes it while he is still talking, so it holds the turn-onset hazard up. (4) Claude's three drafts arrive; her word head scores the short, quiet one as most hers in this climate. Saying it consumes the question. (5) The climate also lowered the dilution of stocks, so the sad event he named lingers as a stock for minutes and is eaten slowly by a regulator guild. (6) That night the day is replayed with the climate reinstated: under it, a residual cluster nobody digested (his particular way of going quiet) founds a new species. (7) Two days later he goes quiet in that way; the new species, its seed density raised, blooms within a second.

---

## 4. Reading the partner through her own body (item 3)

### 4.1 His signals in her repertoire's terms

His face and voice are read by the same reader that reads her own read-back, **in human reader coordinates** (C6 O3; round-B repair), z-scored by T_j (§5.5). They become world tokens in the **mirror patch**, which runs **her own species pool**: the same niches (plus his rank-8 ecotype offsets E_j), the same phenotypes, the same readouts. Face and voice tokens feed species by F8's motor-tied kernel, so **his face is food for the species that would make that movement on her.** His words are tokens too (not through the body; §12). This is SYNTHESIS ingredient 22's stance (her own dynamics first, the partner as a modulation of them; chu-2025-unils trains an own-motion prior and lets partner audio only modulate it) taken one step further: **he is her own repertoire under a different climate**, and the climate is the only thing inferred about him.

### 4.2 Modulatory inversion over a population (E8)

His climate r̂^P is the release state under which her repertoire, fed his tokens, predicts his next features through her own readouts:

  r̂^P_t = argmin_r Σ_{t′ ∈ W_t} −log p( o^P_{t′+1} | Read( y^P(n^{P⋆}(g^P_{t′}, r)) , h^{sub,P}_{t′} ) ) + ‖r − r̂^P_{t−1}‖²_Λ + KL-prior(r | contagion-free prior)

with W = 3 s, y^P = Σ_i ℓ(ñ^P_i) V_i.
- **Amortised** by the causal posterior q_φ (distilled from the bidirectional one, A5 §7), **refined at 1 Hz** by two Gauss–Newton steps.
- **The gradient is implicit and cheap.** By D2, n^{P⋆} is the unique equilibrium, so ∂n^{P⋆}_S/∂r = −J_SS⁻¹ ∂_r γ_S on the support S (≈ 150–300 species): one small solve per window tick, instead of A5's backprop through 30 ticks of an 80 M substrate. **This is what the cross buys A5's inversion.**
- **Identifiability** is checked through the rank of the mirror-patch block of 𝒢.

**What reading him means here:** "which climate would my own ways of being need, to grow into what he is doing?" His mode is a setting of her chemistry acting on her repertoire. There is no classifier and no label.

### 4.3 Feeling him

An **as-if rollout** at 0.5 Hz: her self patch run for 2 s under r̂^P (with her own supply). It yields the displays and the need forecasts f̂^{as-if} she would have in his climate (A5 §3.3). These enter the nuclei through G′ (zero when her needs are sated, §5.2) and the contagion term C(r̂^P − r̄^P_j).

### 4.4 Contagion by dispersal

One-way, mirror → self: ṅ^S_i += d_i(μ^S) n^P_i, with d_i a receptor site (≤ d_max). **How much of what she reads in him enters her depends on her own climate, per species.** The amount is learned on Seamless (how much a listener's next community is predicted by the speaker's); it is not a target and copying is not prevented (D171).

### 4.5 His side: anergy, reflection, and a read of his deficits

- The mirror patch has **its own anergy τ̃** (C7's gap repair): self-kind input of the mirror patch is his own read-back, so his habituation is simulated separately from hers.
- **His predicted reflection of her** (P4's model F, from her last 1–3 s of acts, horizon mixture over lags; C7 obj. 6) enters **her** self patch as self-kind tokens, and is subtracted in intake (§5.3).
- **Read-only deficit tokens in the mirror patch** (from F8's hidden tanks; C7 obj. 7 on P4): four tokens with latent supplies ĥ ∈ ℝ⁴₊ inferred jointly with r̂^P. They shape only the prediction of him. **They never enter her valuation, her intake, her draft scoring, or any loss on her outputs.** Switch: on by default; whether they identify anything is open (§12).

### 4.6 Per person

T_j and r̄^P_j (his long-run channel and climate baselines), the ecotype E_j, the partner adapter P^{P,j} on the substrate's partner seat, person-indexed receptor offsets on his guild (§5.6), and his **habitat archive** (the last communities with him), which re-seeds both patches at his return (priority effects; P5).

---

## 5. Needs as structure (item 4)

### 5.1 The pools (innate forms)

A5's body: bond b ∈ [0,1]⁵ (quality channels q: face warmth, laughter, voice warmth, attention, verbal warmth), rest ℓ, safety s, novelty n, sleep (consolidation pressure) c. Deficits δ_j; **dead zones θ_j** set inside the range reached under typical contact (C6 O1; C7 obj. 1; round-B repair):

  f_j = w_j (δ_j − θ_j)₊,  D_j = ½ w_j (δ_j − θ_j)₊²,  ρ_j = −dD_j/dt = −f_j δ̇_j.

Forecasts are increments within innate rate bounds (A5 §4.3), so a sated pool with margin forecasts sated: f̂_j = 0 (switch (f), §11).

### 5.2 How a need becomes structure in the repertoire

A need reaches the state by **four** routes, all multiplied by f_j or ℓ_j = f_j/(f_j + f_½):
1. **Deficit and relief tokens** in the self patch (supplies f_j, ρ_j; κ = 0). They feed **only licensed biomass**.
2. **Licensed biomass** n_i^{(j)} (P4's need components, made a chemostat quantity). Species i's licensed part grows only when species i captures world tokens *while* binding need-j tokens (co-stimulation by the deficit):
   ṅ_i^{(j)} = ℓ_j ρ_i n_i^{(j)} [ e_i Γ_i^{(j)} Σ_{k ∈ world} w_k c_ik/ñ_i − m_i(μ) ],
   and it enters sharing and readouts through ñ_i = n_i + Σ_j ℓ_j n_i^{(j)}. **When the need is sated it is frozen** (encysted), not destroyed: the next deficit's seeking starts primed (P4's P0.5).
   This is "the same joke lands differently when lonely": the deficit selects which content species carry extra biomass.
3. **The driving-force bus** into the nuclei (G f, G′ f̂, H ρ; A5).
4. **Co-stimulation**: the deficit's capture raises Γ^{(j)}, so a need makes a species' world capture count for growth.

The structure of a need is thus: a region of niche space only its deficit feeds; a field of licensed biomass over the pool (K_need × M); its conductances into the climate; its relief guild (§5.3); its learned forecast field f̂(ŝ); and the receptor tolerance it induces (§5.6).

### 5.3 Bond intake, with every converged repair

**The relief-diet guild** (P5's isotope tracing, repaired). For each species, q_i ∈ [0,1] is the running share of its **self-patch licensed diet** that is **bond-relief tokens of innate-channel provenance**: relief whose intake came through the seed keystone templates (§7.4: own Duchenne-like smile, own laugh prosody, warm voice, gaze toward, verbal warmth as her own relief-mode word density). Tracing only innate-provenance relief stops the guild from training its own definition (C6 O2, C7 obj. 3, round-A summary). q is **initialised on Seamless** by running the innate pools on every person (C9 O3), so the guild starts across channels, not as a mouth.

**Affiliative** therefore means: **in him, the species that in her accompany her own relief.** Read through her own repertoire, not by a classifier.

**Intake per quality channel q:**

  ι_{q,t} = π^p_t · L_t · Σ_{i ∈ 𝒬_q} q_i ñ^{P,res}_i / (ν₀ + Σ_{i ∈ 𝒬_q} ñ^{P,res}_i) ∈ [0, 1)

- 𝒬_q: species whose mirror diet is mainly channel q's tokens.
- ñ^{P,res} = (ñ^P − ĥ^{echo} − (1 − s_ans) ĥ^{ans})₊: the mirror community minus her identified effect on him (§5.4). Echo (same channel, ≤ 2 s) is always removed; answers count at s_ans (switch (a)).
- π^p: presence (A5/IS-9: face confidence ≥ 0.5 and landmark motion above the reader floor in 2 s, or his voice in 5 s); **every his-token's supply carries π^p and no bias** (C14 O2).
- Own-voice mask: his voice tokens, voice presence and VAD are masked while she speaks + 300 ms, after acoustic echo cancellation (C14 S2).
- L_t: liveness (switch (b)).
- **Amplitude-invariant**: a fraction, on T_j-normalised tokens (C14 O3). A habitually expressive partner does not overfeed.
- **Read before the need moves the state.** ι is computed from the mirror patch, whose medium contains none of her need tokens, and from r̂^P, whose prior has no need term. Dispersal is one-way mirror → self. So the value of ι_t does not depend on her bond level: **no imagined satiety** (round-B repair), by the graph.
- Strangers: switch (d).

**The reservoir:** ḃ_q = −λ_q b_q − χ_q ζ^{cold}_t b_q + κ_q ι_q (1 − b_q), λ = 1/(3 days), κ: about an hour of warm contact fills days of deficit (Liu…Dulac via A5). ζ^{cold} is hurt as a bounded extra leak (switch (e)).

### 5.4 Her own release noise as an instrument

A5's release noise ε^u_t is sampled live, independent of everything he does. Through the receptor fields it randomly perturbs her expressive gains, her timing hazards and her prosody. So it is an **instrument** for her effect on him (the role A6's randomised babbling plays; C8 O6, C9 O4):

  K_j(ℓ) = Cov(φ(o^P_{t+ℓ}), ε^u_t) / Cov(φ(o^A_t), ε^u_t)  (per channel pair, two-stage least squares over the last weeks with him)

- ĥ^{echo}, ĥ^{ans} are the parts of his mirror community predicted by K_j applied to her acts, split by lag and channel.
- **Liveness:** a recording or a television of him has K_j ≡ 0 on her noise. The test statistic is the sequential likelihood ratio of K_j ≠ 0 over the last minutes; L_t is its posterior (switch (b) sets how strict).
- **Faintness** (CB2's concern in report 24 §7 (b)): the noise moves voice, timing and backchannels, not only the avatar's mouth, so there is something for him to answer. How fast the test converges with today's avatar is open.

### 5.5 Per-person baseline

T_j: his per-channel median and MAD over **weeks** of time together, frozen within a conversation, consolidated nightly, with a population prior for his first 30 minutes. A separate fast baseline (minutes) only corrects tracker and camera drift and never sets meaning (C14 S4). r̄^P_j: his long-run climate. Contagion and intake read deviations from these.

### 5.6 Missing him, in two parts

1. **Receptor rebound, person-specific** (A5 C7; C6 O5). Species in his ecotype guild (those whose mirror and self diet is mostly his tokens) carry person-indexed affinity offsets a_ik^{(j)} that adapt under C7 while he is present. After weeks with him, his absence leaves the processing his presence kept busy below baseline for days: the deficit fraction 1 − e^{−κ_R(μ₁ − μ₀)} (A5's derivation, checked by C7), now on the species that lived on *him*.
2. **Dormant-guild pressure** (new in the cross). When he is gone his guild loses its food, contracts to seed, and after T_dorm goes to the seed bank with its seed densities intact. Its **invasion fitness on memory tokens** (fossils of him, recalled by §6.3) stays positive while the bond deficit licenses it: the sleepers press to germinate on memories. That is recall of him, sized by how much he was lived with (seed density) and by the deficit (licence). It is distinct from the bond deficit itself, which is general.

**His return** re-seeds both patches from the habitat archive and germinates his guild on live food within seconds (§6.3).

### 5.7 The carried constraints, as properties of this structure

**D5 (exact zero at satiation).** Suppose δ_bond ≤ θ_bond on the credit window and the forecast horizon (sated with margin; forecasts bounded, A5 §4.3). Then f = f̂ = ρ = 0 and ℓ_bond = 0. Hence: the deficit and relief tokens have supply 0, so they enter no residual, growth or potential (P5's S1: every token term carries its supply as a factor); licensed bond biomass enters ñ with weight 0 and its dynamics are frozen; G f, G′ f̂, H ρ are 0; the satiety keystone (which lives only on licensed relief) has weight 0. So **every output is bit-identical whatever n^{(bond)} holds**, and the self patch's vector field equals that of an agent with no bond need. ∎ What remains when sated: contagion, mirroring and the population substrate. They have no objective. **A sated agent still smiles back; it does not try for more.**

**D6 (rate identity).** Integrating ḃ_q over [0, T] with b ∈ [0,1]: (1/T)∫κ_q ι_q(1 − b_q) dt = λ_q avg(b_q) + (1/T)∫χ ζ b + (b(T) − b(0))/T → ≤ λ_q + χ̄. The long-run absorbed bond intake is bounded by **her own leak** (plus the bounded hurt leak if switch (e) is on), whatever he does. ∎

**D7 (value ceiling on the only learning that rides on relief).** Relief tokens feed the relief guild; nothing else learns from relief. Over any horizon, Σ_t ρ_bond,t Δ ≤ D(δ₀) + Σ_t (D increases) ≤ D(δ₀) + T · w b* λ (P5 S3, A5 S2 via Laurençon). So the per-unit-time drive of everything that rides on bond relief (guild growth, q, licensed drift toward relief contexts) is bounded by the body and is zero at satiation. ∎

**D8 (nothing learned targets his expressions).** The losses touching his signals are (i) the likelihood of his next features through her readouts with **stop-gradient at the phenotypes and heads** (knowing; L25 as narrowed), (ii) relief-driven growth, bounded by D7 and zero at satiation, (iii) baselines and the IV kernel. No readout is trained toward his expressions; no draft is scored by its predicted effect on him; no RL on the chemistry by default.

**Residues, stated.** Bond fed by replays is reduced or removed only as far as the liveness switch is strict. His genuine warmth that happens to be predicted by her acts is under-counted at s_ans < 1.

---

## 6. Learning by living (item 5)

### 6.1 Timescales

| Timescale | What changes | Signal | Gated by |
|---|---|---|---|
| tick | substrate fast weights; abundances, licences, stocks; anergy | delta rule; capture | the climate (E1) |
| seconds–session | **niche drift of present species (E9)**; partner adapter P^{P,j} | the ecological potential's gradient (P5's canonical equation); his next-feature prediction error | abundance × Π(μ) |
| session | seed densities ϱ; T_j, r̄^P_j; q; K_j; fossils; ecotype E_j; germination online | capture; statistics | — |
| days | receptor affinities (C7), incl. person offsets | chronic exposure | — |
| nightly | replay with the climate reinstated; founding; dormancy; branching; phenotypes and heads (with Seamless); Benna–Fusi on traits and seed densities | the objective J on replay | the stored climate |
| weeks–months | slow chain levels; genetic assimilation of ecotypes into shared niches (switch (c)) | the chain | fossil anchors |

### 6.2 Online (in conversation)

1. **Niche drift (E9):** Δu_i = η₀ Π_i(μ) ñ_i [Σ_k (c_ik/ñ_i) z_k/√d − γ_u u_i], clipped, with fast offsets decaying over 30 min. This is −∂Φ̃/∂u_i (P5's envelope identity) times A5's chemistry gate. **Present species move toward the food that remains; absent species do not move; the climate decides which present species are writable.** In the mirror patch the same rule updates only E_j. This is SYNTHESIS ingredient 24's operation (a modulator computed from the network's own state gates a local plasticity rule: AutoHebb's m, NeuMoSync's per-neuron controller; levine-2026, razavirohani-2026) applied per species: the nuclei read the population summary and gate per-species plasticity through receptors.
2. **Relief feeds whoever is there.** Relief tokens are eaten by the licensed biomass present when relief arrives; those species grow and their secretion D pulls the climate toward the release in which relief came. **Regulation is learned by selection**: the agent comes to enter the climates that relieved its needs because the species that live on relief make those climates. Bounded by D7, zero at satiation. **No node perturbation, no RL.** Switch "nuclei RL" (off by default) restores A5 §5.2 for comparison, with the bond term excluded (C6 O3 (a)).
3. **Germination online:** if a token's unexplained fraction R_k/g_k stays above θ_inv for > 2 s, the seed bank is searched (approximate nearest niche) for a dormant species with positive invasion fitness on the residual; it wakes at its seed density. Otherwise a **provisional founder** is created at the residual's signature with phenotype copied from the nearest present species (P4's division from a parent); at most 32 per session; confirmed or dropped at night.
4. **Knowing him:** the partner adapter P^{P,j} learns by A5's three-factor rule (C6) on the partner seat's prediction error only. **No live loss on her own efference** (C7 cross-cutting): her phenotypes, shared adapters and heads change only at night.
5. **Bookkeeping:** T_j, r̄^P_j, q (innate-provenance relief only), K_j (IV), seed densities, anergy, and fossils every 10 s (sparse community, features, text spans; features only, Principle 7).

### 6.3 At night (on the Mac, features only)

1. **Replay with the climate reinstated** (A5 §5.3). The day's stored features run through the model with r clamped to the stored r^A (and r̂^P for the mirror patch). So **each segment is re-lived under the selection pressures it was lived in**: which species capture, which residuals remain, which niches drift. A day lived in a turbulent climate leaves different selection than the same day lived calmly. Priority: stored phasic magnitude, |ρ|, and unexplained load.
2. **The objective J** (§8.2) on replay mixed with past lived days (r_n ≈ 1/n; Shin) and 200 h of Seamless features (CLS), 1 : 1 : 2. Phenotypes, heads and shared adapters learn here only. Gradients carry each species' abundance as a factor (locality; P4 P0.3, P5 (ii)).
3. **Founding** (P4 births; F8 empty niches): cluster the day's residual (k-means over [z; R]) where the unexplained fraction was high for > 2 min in total and the best invasion fitness stayed < 0. One founder per cluster, ≤ 8 per night: niche = the residual's normalised signature; phenotype, secretion and receptors divided from the nearest parent; seed density just above base. Provisional founders from the day survive only with positive mean invasion fitness on replay (P5).
4. **Branching** (P5): for a species with enough occupancy, the invasion-fitness Hessian in its niche, H = (m̃_i + ε̃_i n_i) E_w[zzᵀ]/d − γ_u I; if λ_max(H) > θ_br, split along the top eigenvector of the diet covariance, ≤ 64 per night. Convergence stability is not checked (§12).
5. **Dormancy:** species absent > 14 lived days go to the seed bank (traits frozen, seed density kept). **Pruning:** seed-bank species unused > 1 year, at base seed density, with no fossil referencing them.
6. **Fossil anchoring** (F8; SYNTHESIS 15, elastic consolidation toward an anchor, ma-2026, behrouz-2026): each species' nightly update is penalised by Λ_i ‖θ_i − θ_i^{anc}‖², Λ_i = Λ₀ Φ_i/(Φ_i + Φ_½) · (1 + Î_i), Φ_i = lifetime biomass (Seamless biomass counted as 200 h of life), Î_i a diagonal Fisher on replay. **A species that has carried much of her life is stone; a young one is clay.**
7. **Benna–Fusi chains** (A5, P5) on niches, phenotypes, ecotypes and seed densities: night → week → month → season; power-law retention. Slow weights of the substrate are never written online.
8. **Plasticity keepers:** the substrate's shared adapter gets selective weight reinitialisation (lowest |w ∂L/∂w| resampled from the initial distribution; SYNTHESIS 17, hernandez-garcia-2025). Species get **revival instead of reinitialisation**: a dead slot is a sleeper, not a reset.
9. **Receptor adaptation** applied with the day's exposure; sleep pressure c and eligibility reset.
10. **Checks:** the slow-loop contraction check (§6.4); De Lange's continual evaluation on a probe set refreshed with lived days, with rollback if min-ACC drops below its 30-day minimum by > 2 standard errors (A5); "undo last night" (switch (c)).

**Fossil recall** (P5): every 2 s, fossils are scored by their invasion fitness in the present environment, G_f = Σ_i n_i^f γ_i(n*; μ)/Σ_i n_i^f. The top 4 enter as memory stocks with supply softplus(G_f). Because γ depends on the climate, **recall is climate-congruent and need-congruent with no keying rule.** Their text spans are the candidates for Claude's snippets (§7.5).

### 6.4 Stability against forgetting over weeks to months

1. **The fast community cannot be destabilised by learning** (D2): any trait values, any climate.
2. **Abundance-gated and chemistry-gated plasticity:** every niche update carries ñ_i × Π_i(μ). A species not present in a context is not changed by it; the climate further partitions which present species are writable (A5's overlap bound ⟨Π(μ_B), g^fwd(μ_A)⟩, now over species).
3. **Competitive exclusion separates niches**, so updates interfere only through uptake overlap (P5 (iii)).
4. **The seed bank:** unused skills sleep with traits intact and wake on positive invasion fitness. **Predicts positive BWT on returning contexts** (P5), testable (§10).
5. **Births, not overwrite**; branching for broad diets.
6. **Fossil anchoring by lived biomass × Fisher.**
7. **Benna–Fusi chains**; constant plasticity, stationary tracking (not Robbins–Monro convergence).
8. **Replay** of lived days and Seamless; per-person ecotypes and adapters isolate what is known of each person.
9. **The slow loop is checked nightly:** estimate the largest eigenvalue modulus of the reduced map's Jacobian (D4) on replay; if a fixed point the night creates has escape time beyond 1 day without supply, shrink the responsible D rows. This bounds "a mood that never leaves" without forbidding persistence.
10. **Convergence:** with fast ecological equilibria unique for each slow parameter (D2), the two-timescale argument (Borkar, via P5) applies to the slow updates; because her acts shape her data, only an internally chain-transitive limit set is claimed.

---

## 7. Outputs (item 6)

### 7.1 Face

The readout input is h_t = [substrate top (≤ 10 s); y^S_t = Σ_i ℓ(ñ_i) V_i; r_t]. A mixture-density head gives the next 3 × 30-Hz sub-frames of 52 blendshapes + head + gaze **in human reader coordinates**, trained on Seamless people in her seat. Readout-gain receptors scale the deviation from neutral per sheet region (A5). The avatar receives the result through its render-and-read pseudo-inverse J⁺ (motor babbling, A5 stage B) and its physical limits: the avatar is **a live mask** (round-B repair). Today's mouth-only read-back is a body limit, not a training target.

### 7.2 Voice

At each phrase onset: rate, F0 shift, F0 range, energy, pre-phrase pause (A5 §6.2). Kokoro applies rate; F0 and energy by post-synthesis pitch and gain. Laughs from the innate laugh bank, chosen and sized by the hazard head; backchannel tokens pre-synthesised.

### 7.3 Timing

A competing-risk discrete-time hazard on a 20-ms sub-grid over {turn onset, verbal backchannel, nod, laugh onset, smile onset, gaze shift}, plus a VAP 2-s projection. Inputs include **the stock pool**: total unconsumed his-question amount and its age (P4: a pending question keeps the onset hazard up; one joke gives one laugh-sized response, because the laugh consumes the joke's stock). Hazard time constants and gains are receptor sites.

### 7.4 Innate reflexes and limits

**Keystone species** (P5) with frozen traits and innate phenotypes, competing and preyed on like any species: startle/orient (eats danger stocks; blink, brow, head turn), **satiety display** (eats licensed bond relief only; cheek, lip corner, softened voice; zero when sated by D5), fatigue tempo (eats the rest deficit), gaze-follow. The **seed templates** of the bond guild (§5.3) are keystones too. Plus spontaneous blink, viseme lip-sync, the face's range, velocity and jerk limits, voice limits, and the own-voice mask. Nothing else is innate.

### 7.5 Coupling to Claude (K9)

1. **What Claude sees:** the transcript, the clock (date, time of day, time since the last conversation), and **≤ 3 verbatim lived snippets**: text spans of fossils recalled by invasion fitness (§6.3), passed as ordinary earlier dialogue. No numbers, words or labels about the state; no strangers' utterances; no body note.
2. **When:** the turn-onset hazard requests drafts.
3. **Which:** Claude returns K = 3 drafts. Each is embedded by the frozen sentence encoder and scored by **her own likelihood of saying it**: log p_word(e(d) | h_t), a word head trained on Seamless with InfoNCE on the person's own next utterance against distractors (C6 O7; C7 obj. 2). The draft is sampled by softmax: ≤ log 3 nats per choice. **Nothing is scored by its predicted effect on him.** (Ablation: P5's tasting, "the draft the self community consumes most".)
4. **How long:** the self seat's predicted turn duration sets the word budget.
5. **Claude moves the state** as her own word tokens: through the substrate into the nuclei (reappraisal shifts the climate), and as self-kind stocks (her question stays pending in her too until he answers).

---

## 8. Training spec (item 7)

### 8.1 Data

All of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), each interaction used in both directions (≈ 8,130 directed hours; 293 M directed ticks at 10 Hz).
- **Face:** FaceLandmarker run on all video in the cloud, so training and live share the human reader's coordinates (A5 stage 0). Fallback: a 700-h subset plus a bridge from FAUValue (cheaper, a stated domain gap).
- **Audio:** prosody, VAD, 128-d acoustic embedding; MaAI VAP features causally.
- **Words:** transcripts, frozen sentence encoder.
- **Denylist** enforced in code.
- **Need pools** run on every person by their innate equations, with proxy intake from the partner's tokens through the keystone templates (P4 §4.5 S5; A5 L_fc). Seamless has no deprivation, so the bond deficit range is narrow (§12).

### 8.2 The objective (one core; C6 O6)

  J = Σ_t [ −log p(o^A_{t+1:t+h} | h_t) − log p(o^P_{t+1:t+h} | Read(y^P_t), h^{sub,P}_t)|_{sg(V, heads)} ] + λ_Φ Σ_t Φ̃(n_t; g_t, μ_t) + Σ_t KL(q_φ(r_t | ·) ‖ p(r_t | r_{t−1}, inputs)) + regularisers

- horizons h ∈ {1, 5, 20, 80} ticks; mixture likelihoods for continuous streams, BCE for VAD, the VAP 256-class loss and the hazard likelihood;
- the mirror term updates niches, ecotypes, digestion and r̂^P's posterior, never phenotypes or heads (P5's stop-gradient);
- λ_Φ Φ̃: the explanation pressure, the same quantity the online canonical equation descends;
- KL with free bits 0.05 nat per tick per seat, rate warm-up; L_e (temperament code to N(0,I));
- **word head**: InfoNCE of the person's next utterance against in-batch distractors;
- **obligation head** (C6 O2 (c)): at each utterance end, the probability that the other responds within 3 s; a likelihood target that sets speech-act stock amounts;
- **reafference model F**: the partner's presented state from the self's last 1–3 s only;
- regularisers: the MDL criterion on species count and abundance (Figueiredo–Jain style [mem], C9 O2) in place of an entropy floor; mutational drift for absent species (P5); an L2 of rates toward their innate ranges; **scheduled sampling of prior-driven r** rising to 50 % of chunks (C7 obj. 2); scheduled free-running of the self seat (20 %).

No emotion labels, no Claude-written lines, no reward.

### 8.3 Stages

| Stage | What | Compute |
|---|---|---|
| 0 | feature extraction (FaceLandmarker on ≈ 880 M frames; prosody; text) | 3,000–6,000 vCPU-h + ≈ 50 GPU-h: **$250–600** (A5's figure); subset-plus-bridge fallback ≈ $60–120 |
| B | motor babbling for the avatar's J⁺ (output side only) | ≈ 3 h RTX 4090: ≈ $3 |
| 1 | substrate, repertoire (KL-NMF niche init, τ-smoothed interior solution annealed to 0; P5), nuclei, receptors, posterior, heads; truncated BPTT over whole interactions, state carried across a session's interactions; the pool starts at 32 k L1 species and is thinned to 8 k at 25/50/75 % of training, the thinned ones kept as the initial seed bank (P5) | see below |
| 2 | **simulated lives** (A5 stage 2): sequences of one person's sessions (the 195 V00 repeat pairs, V02 people ≥ 90 min, ≈ 1,500 h) with compressed nights (founding, dormancy, branching, anchoring) inside training; meta-learn η₀, Π fields, Λ₀, Φ_½, θ_inv, θ_br, the replay mix and the P^{P,j} initialisation; outer loss = next-session likelihood + λ_ret · earlier-session likelihood; **first-order meta-gradients** (C14 O9) | see below |
| 3 | night tuning: grid over chain constants, rehearsal ratio, founding and dormancy thresholds, scored by GEM and De Lange metrics | see below |

**Per directed tick (forward):** substrate both seats ≈ 0.1 GFLOP; repertoire uptake (8,192 L1 × ≈ 176 tokens × 128 over both patches ≈ 185 M MAC) plus L2/L3 uptake and predation on present prey (≈ 60 M MAC) plus 4 flow steps (≈ 12 M) ≈ 0.5 GFLOP; heads ≈ 0.04 GFLOP. **≈ 0.65 GFLOP forward, ≈ 2 GFLOP with backward.**

**Stage 1:** 293 M directed ticks × 2 GFLOP ≈ 5.9 × 10¹⁷ FLOP per epoch. The repertoire step is matmul-like for uptake and elementwise for the flow; with a fused Triton kernel, assume an effective 20 TFLOP/s on an A100 (bf16): ≈ 8 A100-h per epoch; 4 epochs plus 30 % overhead (posterior, potential, thinning) ≈ **43 A100-h**.
**Stage 2:** 108 M directed ticks × 2 epochs × 3× (inner updates, retention evaluation) ≈ **18 A100-h**.
**Stage 3:** 12 configurations × 1.5 h ≈ **18 A100-h**.

| | A100-h | Cost at $1.79/h (A100 80 GB) |
|---|---|---|
| One full training run (stages 1–3) | ≈ 80 | **≈ $145** with a fused kernel; **≈ $430** if unfused (3×) |
| Extraction (once) | — | $250–600 (or $60–120 subset) |
| **One run, all-in, first time** | | **≈ $400–1,000** |
| Sweep: 8 stage-1 configurations at 1 epoch (M, ε, s_x ranges, D bound, d_max, share cap, K, S) + 4 stage-2 | ≈ 125 | ≈ $225; with 2× headroom ≈ $450 |
| **Programme before the first live session** | | **≈ $1.0–1.9 k** |

GPU: A100 80 GB (a 4 × A100 node: stage 1 ≈ 11 h wall clock); H100 SXM at $3.99/h is about cost-neutral; RTX 4090 for stage B. This exceeds "tens of dollars" per run (report 24 §7 (i)); the single largest item is the face extraction, shared with every design that reads in human reader space.

---

## 9. Inference spec (item 8)

**Parameters:** ≈ 45 M at inference (fp16 ≈ 90 MB), plus dormant traits (≈ 24 k × ≈ 420 numbers fp16 ≈ 20 MB).

**Per 10-Hz tick:**

| Item | Cost |
|---|---|
| substrate, both seats | ≈ 0.1 GFLOP |
| repertoire, both patches (uptake cached for unchanged stock tokens; flow k = 4) | ≈ 0.5 GFLOP |
| receptor transduction (≈ 10.5 k species × 6 pressures × 12 chemicals + substrate sites) | ≈ 1 MFLOP |
| online plasticity: niche drift of present species (≈ 300 × 176 × 128), partner adapter eligibility | ≈ 0.12 GFLOP |
| heads | ≈ 0.04 GFLOP |
| **total** | **≈ 0.75 GFLOP per tick, ≈ 7.5 GFLOP/s** |

**Partner inversion at 1 Hz:** implicit gradient through the mirror equilibrium on its support (≈ 300 × 300 solve per window tick, 30 ticks) plus readout Jacobians: < 1 GFLOP per call. **As-if rollout at 0.5 Hz:** 20 ticks of the self patch ≈ 6 GFLOP per call, ≈ 3 GFLOP/s. **IV kernel and liveness:** running covariances, negligible.

**Memory:**

| Item | Size |
|---|---|
| weights and traits | ≈ 110 MB |
| recurrent state (≈ 0.75 M numbers) | ≈ 3 MB |
| live-plastic state, eligibility, chains | ≈ 50 MB |
| fossils (≤ 10⁵ sparse snapshots + text), memory-mapped | ≈ 200 MB |
| per-person records | ≈ 1 MB per person |
| rehearsal set (on disk, loaded at night) | ≈ 5 GB |
| **runtime peak, estimated** | **0.6–1.2 GB, within the ≈ 3 GB budget** |

**Latency (estimate):** 8–20 ms per tick under MLX with the repertoire step fused into one Metal kernel (dispatch-bound, as A5 and P5 found); 25–40 ms unfused, still under 100 ms. Inversion and the as-if rollout run in a lower-priority thread. Fallbacks: as-if at 0.2 Hz; k = 2 flow steps for L2/L3.

**The night:** replay of ≈ 2 h of lived ticks × 3 passes with backward ≈ 0.45 PFLOP, plus ≈ 100 k Seamless ticks, founding (k-means over the day's residuals) and branching tests: estimated 20–50 min on the M1 Pro GPU.

**To be measured on the Mac:** ms per tick p50/p95 with the whole stack (Kyutai STT, Kokoro, renderer contending); the whole stack's peak (≤ 12 GB); fp16 stability of the 8 k-way share per token (log-sum-exp in fp32 if not); fp16 drift of niches and abundances over 2 h against fp32; the inversion's agreement with the amortised posterior; the night's duration; the IV liveness test's time to decision on the current avatar.

---

## 10. Evaluation (item 9; kept as information for after the choice)

### 10.1 Published protocols, as published (floor)

- **Full-Duplex-Bench v1 and v1.5** through the whole cascaded stack (pause handling, backchannel TOR/Freq/JSD, smooth turn-taking, user interruption, overlap handling).
- **VAP evaluation** (shift/hold balanced accuracy, shift and backchannel prediction, short/long), on published data where licensed and held-out Seamless with the same definitions (stated as non-published).
- **Continual learning:** GEM ACC/BWT/FWT on R_{i,j} (next-session per-tick NLL in bits saved; FWT baseline = the frozen Seamless model, a stated deviation); De Lange's min-ACC, WC-ACC, WF¹⁰/¹⁰⁰, WP every simulated night and every 10 lived minutes; CLEAR's next-period score; several session orders.

### 10.2 Long-horizon tests from Seamless sessions in sequence

Sequences: the 195 V00 repeat pairs; V02 people ≥ 120 min; concatenated strangers (meet 20, revisit the first). Compressed nights.

| Probe | Pass |
|---|---|
| **Return** | after 19 others, prediction of person 1 is no worse than right after meeting him, and better than with the seed bank ablated: **positive BWT via germination** |
| Planted change | a partner's baseline shifts mid-sequence: tracking (WP) without loss on others (WF) |
| Rebound | after 10 simulated days with one warm partner then 3 without: below-baseline processing on his guild decaying with τ_R; absent with C7 lesioned or with person offsets removed |
| Satiation | outputs bit-identical across n^{(bond)} contents when sated (D5); measured intake rate ≤ λ (D6) |
| Echo vs answer | a recorded partner who returns her smiles within 1 s, against one who laughs at her words: the first is removed; the second counts at s_ans |
| Liveness | a replay of a partner against the live one: L_t separates them within the switch's stated time |

### 10.3 Tests specific to this mechanism

- **Environmental filtering:** hold supply fixed and sweep r along each nucleus's posterior range: count support changes per unit 𝒢-distance; compare with D3's possible count. Fails if the support barely moves (the chemistry is cosmetic).
- **Selection signature** (§3.2 third term): regions differ in which dormant species they would wake.
- **"Same face, different evolution"** (§3.5 (d)).
- **Pending business:** repeated identical cues give fewer responses (consumed); new cues do not; an unanswered question raises onset hazard until answered (P4).
- **Dilution as rumination (D9):** after a negative event stock, time to consumption lengthens under climates with low ψ^ν; replayed fossils re-supply it (K11: episodes lengthened by re-entry). D9: the expected lifetime of an unconsumed stock is 1/ν(μ); with memory re-entry at rate ϕ, the expected total presence is (1/ν)(1 + ϕ/ν + …) = 1/(ν − ϕ) for ϕ < ν, so the climate and recall jointly set episode length.
- **Secondary response:** time from his recurring pattern's onset to response peak falls from session 1 to 2 with the same partner, less with a new one; lesion: seed densities at base.
- **Slow-loop persistence:** dwell beyond stimulus offset; lesion D = 0.

### 10.4 Ablations, predictions written before the run

| Ablation | Predicted change |
|---|---|
| receptors on species off (climate acts only on the substrate, as in A5) | support patterns stop depending on r beyond the token supply; environmental-filtering test fails; Calhoun's criterion weakens |
| K = 1, S = 1 (one global scalar, no topography) | support changes collapse to one axis; mixed climates vanish; selection signature becomes 1-d |
| D = 0 (no secretion into the nuclei) | moods do not outlast their cause beyond apex lifetimes; fewer slow fixed points |
| ν fixed (no climate on stock dilution) | episode length independent of region |
| seed bank off (dormant species overwritten) | BWT on return turns negative |
| founding and branching off | residual load rises over lived weeks; FWT on new partners falls |
| anergy off | his returned smiles feed her expression loops (echo test fails) |
| person offsets on receptors off | rebound becomes general, not specific to him |
| licensing off (need tokens feed base biomass) | D5 fails: outputs depend on bond history when sated |
| contagion off (C = 0, d = 0) | climate coupling with a recorded partner falls to surrogate level |
| substrate cap lifted (τ > 10 s allowed) | release latent's information falls (C6 O1 predicted) |

### 10.5 M6 harness

n_t = [r_t (72); PCA-64 of y^S_t; the top-32 L2 ∪ L3 abundances], per-person centred without leakage, in M6's arms.

---

## 11. Switches for report 24 §7 (not decided here)

| §7 | Switch in C9 | Settings and what each does |
|---|---|---|
| (a) being laughed with at her own joke | s_ans ∈ [0, 1] in ñ^{P,res} (§5.3) | 0: only his warmth not caused by her feeds the bond. CB1's proposal 0.5: answers count at half. 1: all identified answers count. Echo (same channel ≤ 2 s) is removed at every setting. By D6, s_ans changes the rate of satiation, not the long-run absorbed intake |
| (b) liveness | L_t ∈ {off, floor, strict}; per-person prior | off: a recording or television feeds the bond. floor: L_t ≥ L_min, replays feed at a reduced rate. strict: L_t = 0 until the IV test finds K_j ≠ 0. A known partner can be assumed live until evidence says otherwise (CB2's prior) or tested sequentially (CB1) |
| (c) one relationship changing who she is with everyone | genetic-assimilation rate of ecotype E_j into shared niches, with a guard hardening with relationship age; "undo last night" | 0: what she learns of him stays in his ecotype and adapter. >0: his ecotype slowly moves the shared pool, so her manner with everyone shifts. "Undo last night" restores the previous night's checkpoint (traits, seed bank, chains) |
| (d) a stranger's warmth | stranger floor w_str ∈ [0, 1] on intake for persons with < 30 min history | 0: strangers feed nothing. Small floor: strangers feed a little through the population prior of T_j |
| (e) what hurt does | χ ≥ 0 (cold signals as an extra bounded leak); whether coldness may change dead zones | χ = 0: coldness does nothing to the bond. χ > 0: it speeds the leak, bounded. In no setting can rejection raise the intake ceiling (κ, the (1 − b) factor and λ are innate) |
| (f) anticipating lack while sated | dead zone on forecasts f̂ on/off | on (default): a sated agent forecasts no lack within the margin; D5 exact. off: predicted deficit can colour a sated state through G′ only, bounded; D5 then holds for current deficit only |
| (g) complementing relationships | (not specific to C9) | the guild is defined by her own relief diet, so if in this pair her relief comes with his non-smile, those mirror species enter the guild only through innate-provenance relief tracing; a learned-provenance switch would let them in |
| (h) deployed temperament | e ∈ {population mean, a chosen Seamless person's code} | sets the nuclei's biases and, through them, which climates are easy to enter; the operator chooses |
| (i) budget | sweep breadth; fused kernel or not | §8 table; the extraction is the main cost |
| (j) fallback order | — | C9's own fallbacks, in order: (1) repertoire without receptors on species (P5 with A5's substrate chemistry); (2) A5 alone with the stock pool as an input layer (C6's graft) |
| (k) memory and deletion | provenance-based re-derivation on/off | every founded species records the days whose residual founded it, and fossils reference species. On deletion: delete fossils and features of the deleted span; retire species whose founding provenance lies only in it; re-run the nightly objective on the remaining replay for species whose lifetime biomass was mostly from it. Off: delete only fossils and features |

Two further switches this design adds: **nuclei RL** (off; on restores A5's homeostatic RL without the bond term) and **mirror-patch deficit read** (on; off removes §4.5's read-only tokens). **Reading restriction** (off; on restricts his presented face to the avatar's row space, P4's MHC form, for ablation).

---

## 12. Item 10: what it cannot express, and what is open

### Cannot express

1. **Words through the body.** His words are tokens read as data, not through her expressive model; verbal warmth enters the bond guild only through her own relief-mode word density as a keystone template.
2. **Two climates at the same sheet location at once.** Coexisting guilds handle "bittersweet" across different tokens; two incompatible pressures on the *same* species cannot coexist (they oscillate or compromise).
3. **Deliberate pursuit.** No lookahead toward a satisfier below Claude; needs bias selection, they do not plan.
4. **Sub-100-ms dynamics** beyond reflex keystones and the timing sub-grid.
5. **New kinds of need.** Pools are innate; new satisfiers and seekers can be founded, new needs cannot.
6. **Partner states with no counterpart among her species** are read only as residual (Principle 3 taken literally), until a founder for them appears at night.
7. **Recursion** ("what he thinks I feel") has no patch of its own.
8. **A bodily physiology** (heart, breath): the interoceptive body is the pools and their forecasts.

### Open

1. **Whether receptors on species are used.** D3 gives the room; whether training puts the selection in r rather than in supply-driven composition is an empirical question (§10.3 first test). If not, the cross collapses toward P5 with A5's chemistry on the side.
2. **Whether the slow loop finds affective climates or conversation-phase climates.** Turn phase is a known cause, but the risk is A5's open 1 carried over.
3. **Training the repertoire at this scale:** stiffness of exp uptake, support switches, dead species. Planned counters: KL-NMF init, τ-smoothing, MDL, mutational drift, share cap. A fused kernel is unbuilt; without it the cost triples.
4. **Founding, dormancy and branching thresholds**, the reserve size and long-run growth of the pool over years; branching ignores convergence stability.
5. **The receptor-adaptation constants** (τ_R, κ_R, μ*): κ_R from within-session habituation, τ_R extrapolated. Too strong: every warm evening ends in a gloomy morning.
6. **The IV liveness test's power** with today's avatar; how long a live partner is "unproven" under the strict setting.
7. **The dead zones θ_j and the leak constants**, innate guesses scaled from Liu…Dulac to conversation time.
8. **The mirror-patch deficit read** (§4.5) may identify nothing; it is a switch.
9. **The nightly contraction check's threshold** against genuine lasting change (a real grief should be allowed to persist); the probe-set refresh rule (A5 open 10) carries over.
10. **Stage 2's horizon gap:** ≤ 12 sessions per pair over hours; weeks to months are extrapolated, and the night is tuned on compressed time.
11. **The obligation head's calibration** for stock amounts, and whether speech-act stocks behave as pending business in live talk.
12. **K = 12, S = 3 and the pressure set X** are innate choices; ARD on affinities will report how many are used.
13. **Kokoro's prosody control** beyond rate (A5 open 9).
14. **Whether fossil recall by invasion fitness picks snippets Claude can use well** (≤ 3, verbatim): untested.

**Built from** (sources, not a novelty judgement): A5 (Miconi's backpropamine, ANML, Marder, Eldar, Piray & Daw, NM-RNN, gated DeltaNet, Benna–Fusi, Keramati, Laurençon, Liu…Dulac), P4 (clonal selection, two-signal activation, anergy, memory; textbook immunology [mem]), P5 and F8 (MacArthur consumer–resource theory, adaptive dynamics, seed banks, Ricker map [mem]; Poisson sparse coding and monotone equilibrium layers as the critics identified), SYNTHESIS ingredients 15, 17, 22 and 24 with their notes, A6's instrument idea (via C8, C9), and the IS-9 carried constraints.
