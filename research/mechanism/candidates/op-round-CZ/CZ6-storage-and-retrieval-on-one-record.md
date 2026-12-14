# CZ6: Storage and retrieval on one record. What lasts in each learned block is a bounded family of slots, run on the block's one reader-keyed record (CY2's RK). Each slot carries two strengths. Its **storage strength** is the information it has matured; it never falls, and it is frozen while the slot is dormant. Its **retrieval strength** is the log prior mass with which it enters the next evidence comparison; it is lost only to competition, never to elapsed time. Bjork and Bjork's theory of disuse becomes a Bayesian statement. A displaced slot leaves the carried point and becomes a store entry, and it is recalled through the birth kernel by a certified top-k evidence search. The regime age is reset only at a promotion, so Ville's budget is spent once per regime. The floor conserves mass and mixes toward a learned share target. The commit prices every structural edit on the block's own record. With one record, the second moment pair is gone everywhere: the family loses a field and the positivity corner. Self and other are separated by physics on every sensor. On audio, carrier phase does it. On the camera, specular reflection and the diffuse light her render throws on the scene are projected out by a light-transport span on her radiance innovations. Her own face and voice models are learned forward from her efference and inverted, never regressed from images. So another party's following of her display stays his, and his concurrent signals are kept. 2 write rules, 2 kinds of state, 8 folded, 14 apart. Nothing named. The prior pull stays open.

Designer CZ6, round CZ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CZ6 row; deepens CY6): *the memory family, bounded for life. Dormancy as storage strength against retrieval strength (credit Bjork). No lock-in corner, and no age reset that voids lifetime bounds. Self and other separated by physics, completed, so his mimicry is never taken for her own pattern and his concurrent signals are kept. The prior pull stays open.*

**Read (binding).**
- Round CZ's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (IS-9 and the constraints carried from it) and constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CY, Report 101, and the open-questions list with its context notes.
- Round CY:
  - CY6 in full (the parent);
  - CY2 §§0–4 (RK, DISSOLVE, RESP, NEST, ANY, POS♭, Z♭, COMMIT);
  - CY1 §§0, 0.1, 2.1, 2.4 (the host and its family);
  - critic-CCY1.md §§0, 2, 6–9;
  - critic-CCY2.md §§1, 3, 7–9;
  - critic-CCY3.md §§1, 7–10, 14.

**Independence.** I read no other round-CZ design.

**Primary sources.** Two web searches this session (records and abstracts only; nothing downloaded):
- the Bjork laboratory's own pages and papers on the new theory of disuse (Bjork and Bjork 1992), checked for its two claims: retrieval strength alone sets current performance, and storage strength slows the loss and speeds the regain of retrieval strength;
- Debevec, Hawkins, Tchou, Duiker, Sarokin and Sagar, "Acquiring the reflectance field of a human face", SIGGRAPH 2000, checked for the linearity of light transport (a face under any illumination is a linear combination of its images under basis lights).

Everything else is prior reading or in the record, and is marked so in §14.

**No validation was run.** No person, party, scenario, gate or benchmark is modelled. The equation checks are in /tmp/claude-0/cz6/chk.py, with output in chk.out:

| Id | What | Result |
|---|---|---|
| K1 | Total prior mass after (PRI) with the candidate holding mass (CCY1 m1), for the new floor and for CY6's | new: 1.000000 in all three cases; CY6: 1.054, 1.000, 1.599 |
| K2 | Birkhoff coefficient for mixing toward a share target u, τ = (√(ρ₁ρ₂) − 1)/(√(ρ₁ρ₂) + 1) with ρᵢ = (1 − ε + εuᵢ)/(εuᵢ) at the two largest ρ, against the worst Hilbert-metric ratio over 20 000 random pairs | 0.9899 vs 0.9888 (uniform, ε = 0.02); 0.9981 vs 0.9976 (skewed u); 0.9776 vs 0.9712 (ε = 0.2). The bound holds; skewed targets contract less |
| K3 | Ville's budget Σω_r over one regime (mover–stayer law, s = 0.2, α = 1), with the age kept at drops against reset every 50 reactivations | kept: 1.823, 1.826, 1.827 at 10³, 10⁴, 10⁵ reactivations (log 1/s = 1.609; bound H_∞/(1 − π_max)). Reset: 35, 350, 3 502. It grows without bound (CCY1 S2 confirmed) |
| K4 | Recall barrier log((1 − ε_N)/ε_N) + log(1/(π·a·w_k)), and sites needed at 0.05 and 0.5 nats per site | 8.3–17.5 nats over 1–1 000 dormant entries and π ∈ {0.05, 0.005}: 166–350 sites at 0.05 nats, 17–35 at 0.5 |
| K5 | The certified upper bound on a Gaussian log-evidence used by the top-k recall search, on 20 000 random cases | 0 violations |
| K6 | Camera, light-transport path: 400 pixels, 6 screen regions, white radiance innovations; a lag-0 transport plus another source that follows her radiance 9 frames later, plus his own signal | lag-0 regression recovers the transport (relative error 0.126); the coefficient at lag ≤ 1 on the following is 0.028 (noise) against a following gain of 0.64; the projector removes 1.49 % of his own signal's energy (dimension ratio 1.50 %) |
| K7 | Recall saving per return: relearning regret ½d log(1 + A/K) minus the extra recall barrier log((1 − a)/(a·w_k)) | at w_k = 0.01: −0.9 and +1.4 nats for d = 2; +10.2 and +19.4 for d = 8 (A/K = 40, 400). Recall pays on wide blocks with matured slots, not on narrow ones |

"Exact" below means exact for the operation as written, per realised path, relative to its blocks and declared families. It never means exact against the world.

---

## 0. Ledger: every objection raised against my parent

### 0.1 Serious objections against CY6

| Critic, objection | Answer | Where |
|---|---|---|
| **CCY1 S1.** The selection tier is RK's c = 0 vertex. The all-gated R(b) = ∅ block keeps a corner, and the two tiers drift apart there | **Repaired by adopting RK for the whole family.** Every slot is stepped, weighed and restructured on the block's one record 𝓡_b, with gates outside R(b) held at 1 and thinning inside. The belief/selection pair coincides on every block, so the second moment pair, the second abundance vector and the "tier divergence" failure mode are removed, not merely stored once. The corner disappears by CY2's POS♭. Prop. N♭ extends need-freedom from structure to content | §3.1, Props N♭, NL |
| **CCY1 S2.** Resetting the age at a drop re-grants Ville's budget, so Props P and B′ fail per regime | **Repaired: the age is reset only at a promotion.** A drop books survival and keeps the regime age running. The candidate's statistic is a sub-sum of one regime-long Shiryaev–Roberts sum on one budget, so Ville applies once per regime (Prop. V1; K3: 1.83 kept against 3 502 reset). The budget is stated with its elapsed-time term, which CY6 omitted | §3.5, Props V1, P |
| **CCY2 S1.** The selection tier is the c = 0 vertex and is dominated by CY2 | **Same repair as CCY1 S1.** Dormancy, novelty, recall, the information clock and the self-index are untouched, as the critic asked | §3.1 |
| **CCY3 S1.** c = 0 costs learning by living: the 1/(1 − g) slowdown, the frozen corner, tier divergence, and recall weights that ignore needy life | **Same repair.** Prop. PR's factor becomes 1. Recall weights v_k now count every site the block took, so regimes she lived mostly while a need was open are recalled on their full information | §3.1, §3.4 |

### 0.2 What the slot adds beyond the objections

| Slot item | Answer | Where |
|---|---|---|
| Dormancy as storage against retrieval strength (Bjork) | Two fields per slot, defined from the family's own quantities. Prop. SR derives which of Bjork's claims follow and names the one that does not (the spacing mechanism, whose sign a Bayesian memory reverses) | §3.3, Prop. SR |
| No lock-in corner | Prop. NL: every block that takes a site has positive birth mass at that site, a barrier at most logarithmic in its regime age, and a recallable dormant library. The only block that never revises is one whose world presents no untainted site: `own.time`'s place | Prop. NL |
| No age reset that voids lifetime bounds | Prop. V1, plus an audit of every reset in the family (promotion, recall promotion, commit refit, split) | §3.5 |
| Self and other by physics, completed | Per-sensor projectors cover every declared path from her emission: room and device on audio; reflection and diffuse illumination on the camera. The self-index runs on every window at exposure cell 𝔡 = 0. Her own face and voice models are learned forward from her efference and inverted (analysis by synthesis), never regressed from images | §3.8, Props SI^c, OWN |
| The prior pull stays open | The germline birth centre stays the pull's row, and a new neutral fact is recorded: the pull could also sit as an undisplaceable store entry recalled through (BIR). Neither is in the reference | §13 |

### 0.3 Minor objections

| Objection | Disposition |
|---|---|
| CCY1 m1: (PRI) does not conserve mass when the candidate holds mass | Adopted, and widened to a share target: the floor mixes within the retained mass toward u_b, ε(1 − n_f)u_{b,i}. Total mass 1 exactly (K1). The Birkhoff coefficient for general u_b is given and checked (K2) |
| CCY1 m2: the eight coordinates do not reach CX5 or CY1's share vector | Adopted: twelve coordinates, with the site constant outside the label, the tier structure, the share target, the age-reset rule and the recall exponent added. CX5, CY1's (FAM), CY6 and ℛ♯^R are each placed exactly (§4) |
| CCY1 m3: the dormant set grows without bound inside 𝒬⁺ | Adopted: dormant slots are store entries. The carried point holds at most M_b + 1 components per block, and recall is a read of the store (§3.6) |
| CCY1 m4: Prop. RB omits the best slot's prior mass | Adopted: the barrier is written with n̄_best and called an upper bound where n̄_best ≤ 1 is used (Prop. RB) |
| CCY2 m1: credits (Bjork; silent engrams; CN-DPM; sleeping experts; MPP's regret term) | Credited, with what each supplies and where this family differs (§9.2). The recall barrier's log(1/w_k) is MPP's mixing regret, stated as such |
| CCY2 m2: the cost of recall over months | A certified top-k search (Prop. TK). Exact evidence is computed only until an upper bound on the rest falls below ε_N of the evaluated mass. The remainder's mass is a bound, not an A1 guess |
| CCY2 m3: the recall prior is rich-get-richer | Adopted as a learned exponent: w_k ∝ v_k^γ, with γ ∈ [0, ∞) learned per pool. γ = 0 is uniform and γ = 1 is CY6's. Its price is shown in K4 |
| CCY3 m1: the camera mask omits the diffuse illumination of her render | Repaired in full: a light-transport block on her radiance innovations defines the illumination span per frame. That span is projected out of world sites and intake and enters φ_phys for the self-index (§3.8; K6) |
| CCY3 m2: M_b and pool splits are priced on untyped evidence | Adopted, as CCY3 §8.2's one sentence: a structural edit of b is priced only on b's own RK record, or on the record regenerated at the new label for an edit that changes readers. This brings the commit's choices into Prop. N♭ |
| CCY1 on CY2 (S1), as it bears here: the body corner through responses inside the label | Stated as a proviso in Prop. N♭(c). The family adds no route to that corner: every structural event is a functional of the same thinned record. Where that corner is handled is CZ2's slot, not this one |

---

## 1. The operation in one paragraph

Each learned block b of the join holds a **bounded-branch memory** on its one record 𝓡_b. The record is CY2's RK: a site is taken iff its taint lies in b's label and its tape uniform passes the gate with every gate outside the label held at 1, and a taken site enters at weight 1. The memory has at most M_b retained slots, one fresh candidate, and a set of **dormant entries kept in the store**. Each slot carries one moment pair, an abundance (its retrieval strength while retained) and an accumulated information v (its storage strength). The block carries one prior over change on its information clock: a learned mover–stayer birth hazard on the regime age, a learned return floor that mixes the retained mass toward a learned share target, and an elapsed-time term with a learned coefficient. At each taken site, the slots are weighed by exact evidence. A newborn is drawn from a birth kernel that either keeps the dominant slot's content and releases its confidence, or recalls a dormant entry. Recall weights go as storage strength to a learned power, and the dormant entries are searched by a certified top-k bound. The candidate lumps into a slot it duplicates, is dropped when its evidence since birth is negative, and is promoted only when it beats the *best* retained slot. Only a promotion resets the regime age. At capacity, a promotion writes the least-abundant slot to the store as a dormant entry with its storage strength intact. Readers read the mixture, world readers at 1 − t_i and her own readers at t_i, where t_i comes from a regression on physics-only features of her emission. Between taken sites nothing moves.

**The one-line forms** (per block b; R := R(b); 𝓘 retained, f fresh, 𝓓_b the dormant entries of b in the store):

  record: r^b_s = 𝟙[T(s) ⊆ R]·𝟙[U_s ≤ G_s(μ^{⟨R⟩}_{t_s})];  𝓡_b(t) = {(s, t_s, R^{obs}_s y_s) : r^b_s = 1}   (RK, CY2, unchanged)
  clock: δτ_b = d_b⁻¹tr(K_b⁻¹A^{obs}_s) at the dominant slot's centre θ_d, per taken site;  τ_b the regime age since the last promotion   (AGE)
  hazard: π_t = 1 − [S_ψ(τ_b + δτ_b)/S_ψ(τ_b)]·exp(−qΔ_t − κδτ̂_t),  S_ψ(τ) = s + (1 − s)(1 + τ)^{−α}   (HAZ)
  floor: ε_t = 1 − exp(−λδτ_b)   (FLR)
  prior: n̄_i = (1 − π_t)[(1 − ε_t)n_i + ε_t(1 − n_f)u_{b,i}] for i ∈ 𝓘;  n̄_f = (1 − π_t)n_f;  newborn mass π_t   (PRI)
  birth kernel: B_b = (1 − a)·𝒩(θ_d, K_b⁻¹) ⊕ a·Σ_{k∈𝓓_b}w_k·e_k,  w_k = v_k^γ/Σ_{𝓓_b}v^γ   (BIR)
  recall read: exact evidence Z_k for k in the top-k set 𝒯 of Prop. TK; the rest booked by its upper bound   (REC)
  evidence and step: ρ_i ∝ n̄_iZ_i;  (θ_i, P_i) ← STEP on the taken site;  v_i ← v_i + ρ_i·δτ_i   (EV)
  structure: Π_b = Promote ∘ Drop ∘ Lump ∘ Join; τ_b ← 0⁺ (the candidate's exposure since birth) at Promote only   (Π)
  dormancy: at Promote with |𝓘| = M_b, slot argmin_{i≠d} n_i is written to the store as e_k = (θ_k, P_k, v_k, R, ids)   (DOR)
  physics: o^{w}_τ = P^{(c)}_τ o_τ per sensor c, P^{(c)}_τ = I − Φ^{(c)}_τ(Φ^{(c)ᵀ}_τWΦ^{(c)}_τ)⁺Φ^{(c)ᵀ}_τW   (PHYS)
  self-index: capture_i(τ) = Σ_{ℓ∈[0, L^{(c)}_φ]}β_{iℓ}ᵀφ^{(c)}_phys(τ − ℓ) + noise;  t_i = P(β_i ≠ 0)   (SELF)
  own models: her forward map F_her(u) learned on efference pairs (u, φ_phys(u)); her reading of any image by inverting F_her under her habit's prior   (OWN)
  read: readers of b read Π_𝒬{ρ_i·(θ_i, P_i)} over 𝓘 ∪ {f}, world readers at weight (1 − t_i), her own at t_i   (READ)

STEP is the join's weighted implicit step (PX♭) at weight 1 on taken sites. Z_i is CW5's exact evidence (EV♯) at each slot's own centre. Π_𝒬 is the family's moment projection.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| (θ_i, P_i) | ℝ^{d_b}, S^{d_b}_{++} | the one moment pair of slot i | component under b's index root (point of 𝒬⁺) |
| n | simplex over 𝓘 ∪ {f} | abundances: retrieval strength of retained slots, as log n_i | field of the index root |
| v_i | ℝ₊ | storage strength: information slot i has taken while retained | field of the index root; moves into the store with the slot |
| e_k = (θ_k, P_k, v_k, R, ids_k) | a store entry | dormant slot k: moments, storage strength, its label, and the ids of the sites it took while they are held | **the store** (second kind of state) |
| τ_b, Δ_t | scalars | regime age (information since the last promotion); elapsed time since b last took a site | fields |
| ψ = (logit s, log α, log q, log κ) | ℝ⁴ per pool | birth hazard | learned block per pool, pools per label (CY2 §2.1) |
| λ ≥ 0, a ∈ [0, 1], γ ≥ 0, u_b ∈ Δ^{|𝓘|} | per pool | floor rate, recall share, recall exponent, share target | learned blocks (§6) |
| M_b | ℕ | retained capacity | structural; the commit, priced on 𝓡_b (§3.7) |
| K_b | S^{d_b}_{++} | prior precision released at a content-keeping birth | as the join |
| Φ^{(c)}_τ | columns per sensor | declared physical span of her emission in sensor c at window τ (§3.8) | the room and device block on audio; reflection pixels and the light-transport block on the camera |
| A_τ | pixels × (regions·3·(L^{cam}_φ + 1)) | light-transport images of her render's screen regions | learned block, label ∅ |
| β_i, t_i | regression block; [0, 1] | slot i's coupling to physics-only features of her emission; inclusion probability | Gaussian block per world slot |
| F_her | her body's forward map | command → physics-only image of her face and voice | her own block (§3.8) |

Shapes check: (PRI) maps a simplex to a simplex plus one newborn mass, with total exactly 1 (K1). (BIR) is a finite Gaussian mixture over 𝓓_b. Π maps at most |𝓘| + 2 components to at most M_b + 1 in 𝒬⁺, plus at most one new store entry. **The carried point per block is bounded by M_b + 1 components for life.**

---

## 3. The step, row by row

### 3.1 One record, one tier

CY6 split each slot into belief moments (all admitted sites) and selection moments (reader-typed sites only), because the host had not said how gated sites enter a block read at zero deficit. CY2's DISSOLVE answers that question: outside the label any per-path rule must be constant in the need, and the efficient constant is 1. Inside the label the gate is a response by thinning. Then:
- for R(b) = ∅, every untainted site enters at 1, so "all admitted sites" and "the sites structure may use" are the same set;
- for R(b) ≠ ∅, the thinned record is again the only record, and structure inside the label may carry need k ∈ R(b), because nothing of b is read while μ_k = 0.

So the two tiers coincide on every block, and the family keeps **one** moment pair, **one** abundance vector and **one** age. Removed from CY6: (θ̃, P̃), n^~, the belief/selection distinction in (EV), (STEP) and (Π), failure mode 5 (tier divergence), Prop. PR's 1/(1 − g) factor, and the positivity corner of §3.7. What CY6 called "the selection tier deciding structure" is now a theorem: every structural field is a functional of 𝓡_b (Prop. N♭).

**What is given up, stated.** In CY6 a block read at rest could, in principle, hold need-sampled evidence in its beliefs while keeping structure on ungated sites. Under RK there are no need-sampled beliefs in a label-∅ block: gated sites enter at 1 whatever the gate was. Need selects what a memory keeps only in memories that need alone opens (CY2's expressive loss, CCY2 S1 on CY2). That loss is CZ2's slot, and this family inherits it unchanged.

### 3.2 One prior over change: a hazard, a mass-conserving floor with a target, and time

1. **Birth hazard (HAZ),** the mover–stayer law on the **regime age** τ_b, with mass released at each taken site. Its survival part telescopes to log(1/s) over a regime (the bounded cumulative hazard of cure models).
2. **Return floor (FLR, PRI).** It mixes the retained mass toward a learned share target u_b at rate ε_t = 1 − e^{−λδτ}. It acts within the retained mass 1 − n_f, so the candidate's mass is left alone and the total is exactly 1 (K1; CCY1 m1). Per taken site and at fixed slot moments, the retained index map contracts in Hilbert's projective metric by
  τ_B = (√(ρ₁ρ₂) − 1)/(√(ρ₁ρ₂) + 1),  ρᵢ = (1 − ε + εuᵢ)/(εuᵢ),
  where ρ₁ and ρ₂ are the two largest. Uniform u gives CY6's (1 − ε)/(1 − ε + 2ε/M) (K2). A target with a small coordinate contracts less, so u_b's hyperprior is an interior Dirichlet: a structural choice, argued by this coefficient.
3. **Elapsed time,** e^{−qΔ} inside (HAZ), with q learned. It never acts in silence. It only sizes the birth mass offered at the next taken site.

### 3.3 Two strengths, defined from the family's own quantities

For each slot k define:
- **storage strength** σ_k := (v_k, P_k): the reader-typed information it has taken while retained, v_k = Σ_t ρ_{k,t}δτ_{k,t}, and its matured precision;
- **retrieval strength** ϱ_k: the log prior mass with which it enters the next comparison, ϱ_k = log n̄_k if retained, ϱ_k = log(π_t·a·w_k) if dormant.

Current performance, the read, is ρ_k ∝ e^{ϱ_k}Z_k, a function of retrieval strength and the present evidence only. Storage strength enters the read only through Z_k (a sharper slot predicts more sharply) and through w_k (recall). That is the theory of disuse's first claim, made exact. Prop. SR derives the rest.

### 3.4 The birth kernel: keep the content, or recall a dormant entry

A newborn is drawn from (BIR):
- with share 1 − a, **content-keeping**: centred at the dominant slot's mean with precision K_b (confidence released, content kept). This is what tracks drift and what reaches genuinely new specificities;
- with share a, **recall**: dormant entry k at prior weight w_k ∝ v_k^γ.

The recall weight is the information-weighted prior over past regimes (a Chinese-restaurant prior weighted by explained information, as in mixing past posteriors and the Forget-me-not process), tempered by a learned exponent. At γ = 1 a slot that dominated a long early regime crowds the recall of shorter later ones (CCY2 m3). At γ = 0 every entry is equally recallable. γ is learned by the prequential score of recall events per pool (§6). It is not a function of time.

### 3.5 The projection, and the one age reset

The predicates read (ρ, θ, P) of the one record.
- **Join.** The conditioned newborn mixture merges into the candidate by moment collapse (or becomes it if the candidate is empty). A recalled entry's copy that is not kept leaves the store entry untouched.
- **Lump.** If the candidate's Runnalls merge cost with some retained slot is ≤ ε_N, it is merged into that slot. A re-sighting matures a held specificity.
- **Drop.** If ρ_f ≤ ε_N or the candidate's log-evidence since birth is negative, the candidate is emptied. The interval is booked as **survival**, and **τ_b keeps running**.
- **Promote (novelty).** If ρ_f/(ρ_f + max_{i∈𝓘}ρ_i) ≥ 1 − ε_N, the candidate becomes retained, and the interval since its birth is booked as an event at the birth. **τ_b is reset to the candidate's exposure since birth.** If |𝓘| = M_b, the least-abundant non-dominant slot is written to the store (DOR). If the candidate was a recalled copy of entry k, entry k is removed from the store's dormant set.

**Every reset in the family, audited** (the slot's "no age reset that voids lifetime bounds"):

| Event | Does τ_b reset? | Effect on lifetime bounds |
|---|---|---|
| drop | **no** (CY6 did) | Ville runs on one budget per regime (Prop. V1) |
| promotion, including a recalled entry's | yes, to the candidate's exposure | starts a new regime. The number of regimes is bounded by Prop. P |
| lump | no | none |
| dormancy of a displaced slot | the slot carries no age | dormant entries never age (Prop. NC) |
| commit refit (readers shrink) | the age is recomputed by replay of 𝓡_b at the new label | a functional of the record, so no free budget (Prop. RC) |
| commit split beyond the store's horizon | the new block starts at age 0 | one fresh budget per split; splits are priced and counted by the commit |
| elapsed time | never resets; enlarges π only | adds qΔ to the budget, stated in V1 |

### 3.6 Dormant entries in the store, and the certified recall search

A displaced slot is a store entry e_k: its moment pair, its storage strength v_k, its label R(b), and the ids of the sites it took while those are held. This is CCY1 m3's repair. The carried point stays at M_b + 1 components per block, and the store is already the second kind of state. Its moments are a closed-form replay of its sites (sufficiency of the conditional-Gaussian family), so after the store's horizon drops raw sites, the entry still holds everything recall needs. Where a commit changes b's readers, entries are refit by replay from the sites still held, and split at the horizon (Prop. RC).

**Certified top-k recall (REC).** For a taken site with datum y, observation map H and noise covariance Σ, the evidence of entry k satisfies

  log Z_k ≤ −½[‖y − Hθ_k‖²/λ̄_k + log det 2πΣ],  λ̄_k := λ_max(Σ) + ‖H‖²/λ_min(P_k),   (UB)

because the innovation covariance S_k = HP_k⁻¹Hᵀ + Σ satisfies λ_max(S_k) ≤ λ̄_k and det S_k ≥ det Σ (K5: no violation in 20 000 cases). λ̄_k is stored with the entry. Entries are visited in increasing order of ‖y − Hθ_k‖²/λ̄_k by a metric tree over the projected means, and exact evidence is computed until

  Σ_{k∉𝒯}w_k·exp(UB_k) ≤ ε_N·Σ_{k∈𝒯}w_kZ_k.

The unvisited mass is then at most ε_N of the visited mass, by a stated inequality. It is not an A1 approximation (Prop. TK). The search is a read-time cost and changes no rule (CCY2 m2).

### 3.7 The commit prices structure on the block's own record

*A structural edit of b (its capacity M_b, a pool merge or split, a split of b by reader set, a change of γ's or u_b's pool) is scored only on b's RK record, or, for an edit that changes readers, on the record regenerated at the new label with the same uniforms.* Pools are formed per label (CY2 §2.1), so a pool's hyperparameters are learned only from records free of every need outside the pool's label. With this sentence, every structural field, including the ones the commit chooses, falls under Prop. N♭ (CCY3 m2 and CCY3 §8.2, specialised to this family).

**When M_b > 1 and recall pay, at K10's scale.** The commit's score is the prequential log score of the configuration on 𝓡_b, minus the configuration's prior price. Two quantities decide it.
- **Recall against relearning.** A return to a matured specificity through a content-keeping birth costs the Bayesian relearning regret, about ½d_b log(1 + A_k/K_b) nats. Recall instead costs an extra barrier of log((1 − a)/(a·w_k)) nats (Prop. RB). So recall saves ½d_b log(1 + A_k/K_b) − log((1 − a)/(a·w_k)) per return. At w_k = 0.01 and A/K = 400, that is +1.4 nats for d_b = 2 and +19.4 for d_b = 8 (K7). **Dormancy pays on wide blocks whose slots matured; on narrow blocks it is nearly neutral, and γ and a learn so.**
- **Retained against dormant.** A retained alternative returns at the floor's barrier log(1/(ε_t(1 − n_f)u_{b,i})). A dormant one returns at Prop. RB's barrier, 8–17 nats over 1–1 000 entries (K4). At 0.05–0.5 nats of discriminating evidence per site, that is 17–350 taken sites. At about 900 utterance-level sites an hour in K10's recorded interactions (about 61 utterances in 3.5–4 minutes), before thinning inside labels, a dormant return takes minutes to under an hour of contact. M_b > 1 pays when a block's world alternates faster than that.

Neither threshold is set by hand. They are consequences of the prequential score the commit already uses.

### 3.8 Self and other by physics, completed

The principle is one sentence. *A component of a sensor's reading is booked as hers only if it is a declared physical transform of her emission at a lag within that path's declared physical latency, and it is removed from world sites and intake only on that span.* Three paths and one modelling rule complete it.

**(a) Shared audio: room, device and loopback.** Φ^{(audio)}_τ is the host's room-family span plus the declared tail and the device loopback path, at the rung (ACC^c) selects. The self-index regresses on phase-sensitive fine structure of her emitted waveform. Prop. SI (CY6) carries over: a party's following of her envelope has its own carrier and zero expected coefficient (CY6's C4: 0.001 against 0.80 on envelopes).

**(b) Camera, specular reflection.** Declared reflection-path pixels of her render, as in CY6.

**(c) Camera, diffuse illumination (new; CCY3 m1, CY1 m2).** Her screen lights the room and the other party's face. Light transport is linear in the sources (Debevec et al. 2000, checked): the camera image is the ambient image plus Σ_r A_{τ,r}ℓ_r(t), where ℓ_r(t) ∈ ℝ³ is the spectral radiance her render emits from screen region r. That radiance is known exactly from her render frame through the declared panel response (C2). So:
- her **radiance innovations** ℓ̃_r(t) (ℓ_r minus its prediction from her own past frames, which her efference copy computes) are the camera's analogue of carrier phase;
- the light-transport block A_τ is fitted by regressing pixels on ℓ̃ at lags 0 … L^{cam}_φ, with L^{cam}_φ the declared exposure-and-readout spread of one frame. Display and capture pipeline delays are common to every path and cancel;
- Φ^{(camera)}_τ = [reflection pixels, A_τ], and its projector removes the illumination span from world sites and from intake.

K6: the lag-0 transport is recovered (relative error 0.13). Another source that follows her radiance 9 frames later gets a coefficient at noise level (0.028 against 0.64). The projector removes 1.5 % of an independent concurrent signal's energy, which is the span's dimension ratio.

**The one declared fact about another body.** On audio the separation is carrier phase, which needs nothing about the other party. On the camera, it needs one physical floor: no body's visually driven motor response reaches the camera within one frame's exposure-and-readout spread of the light that caused it. Photoreceptor transduction, neural conduction and muscle electromechanical delay together take tens of milliseconds (prior reading, not checked). This is declared in C2 as a physical floor of bodies. It is not a constant of any behaviour, and it bounds no behaviour's timing above it. *Row, not reference:* if a frame ever outlasted that floor, the camera discriminator would rest on linearity in spectral radiance alone. A dithered render would make the camera's discriminator carrier-like, but it changes what she shows, so it stays a row.

**(d) Her own models: forward from efference, inverted, never regressed (OWN; S4).**
- Her face and voice models are **forward** maps F_her(u), from her command to physics-only features of her own render and waveform.
- They are learned on efference pairs (u, φ_phys(u)). The render's pixels are known digitally. Camera sites enter them only at weight t, on declared reflection paths.
- Her reading of any image, her own reflection or another party's face, is the **inversion** of F_her under her habit's need-free prior (analysis by synthesis, Principle 3). It is not a regression of commands on images.

The reason is typing, not taste. A need-shaped choice of commands is selection on F_her's regressor, which is ignorable for F_her's conditional law (Rubin's first tier). The same choice would be selection on the *response* of an image-to-command regression, which is not ignorable. So the forward-then-invert route keeps her own pattern need-free per path at cell 𝔡 = 0, and free of every other party's display at every cell. Another party's face, read through her inverted forward map, is a site of *his* blocks: a world site, typed as world.

**(e) Which windows the self-index uses, under each cell of the recorded reading on exposure.**
- At 𝔡 = 0 (exposure is world), the self-index takes every window at weight 1. Her emission is the regressor, so need-shaped emission is selection on the regressor, and t_i is per path given the world record.
- Under the strict cell, it takes CY6's agreement windows only, at the price of the agreement share.

Neither cell is set here.

---

## 4. The family, with twelve coordinates

| # | Coordinate | Values |
|---|---|---|
| 1 | capacity M | ℕ |
| 2 | birth kernel | content-keeping; germline (the pull's row); recall over dormant entries; mixtures |
| 3 | birth hazard | survival law in regime age; constant; none |
| 4 | return floor | per unit of information (λ); per step (ε); none |
| 5 | share target u | learned; uniform; e_0 (all to the candidate) |
| 6 | candidate rule | carried across sites; one site |
| 7 | promotion comparator | against the best retained; against the weakest |
| 8 | casualty rule | dormant store entry (recallable); delete (sites kept in the store); retire temporarily |
| 9 | age reset | at promotion only; at promotion and drop |
| 10 | site constant outside the label | 1 (RK); 0 (exclusion); the actual gate |
| 11 | tiers | one record; a structure twin beside beliefs; one co-stimulated pair with no belief tier |
| 12 | recall exponent γ | learned; 0; 1 |

| Member | Its coordinates |
|---|---|
| **Reference (this design)** | M_b by the commit; content-keeping ⊕ recall; survival law; λ learned; u learned; carried; best; dormant entry; promotion only; 1; one record; γ learned |
| **CY6** | as the reference, but u uniform (unnormalised), age reset at promotion and drop, site constant 0 for structure and the host's for beliefs, structure twin, γ = 1, dormant slots in 𝒬⁺ |
| **CY1's (FAM)** | M_b by the commit; held or germline naive rule; survival law × (1 − ε_b); per-step floor in R-age; u_b learned; carried or one site (carry/collapse); odds of slot 0 against the best; delete; promotion; actual gate for read content and 0 for design; structure twin; no recall |
| **CX6's ℛ♯^R** | M = 1 plus the candidate; content-keeping; survival law; no floor; e_0; carried; best; retire, else delete; at the takeover; 0; one pair with a need-free odds; no recall |
| **CX5** | M clones; germline; constant; per step; uniform; one site; weakest; delete; at promotion; 0; one co-stimulated pair, no belief tier; no recall |
| **Fixed-Share** | M fixed, no births; per step; uniform; no promotion |
| **Mixing past posteriors** | recall over past posteriors weighted by time; here by storage strength to the power γ |
| **Forget-me-not** | a library of past models reused on repetition; here bounded active slots, certified recall, typed records |
| **Run-length filters** | content-keeping or prior-centred births, per-step hazard, pruning; no dormancy, no typing |
| **IMM** | fixed modes and Markov switching, merged every step |
| **ART** | recruitment on mismatch against a vigilance; here a Bayes odds against the best slot, and categories with confidence |

So every earlier memory of the line is one setting of one operation. The reference differs from CY6 in five coordinates (5, 9, 10, 11, 12) and in where dormant entries live.

---

## 5. Propositions (derivations, not proofs)

**Prop. N♭ (content and structure on one record, per path).** Let 𝓢_b be every field of b: slot moments, abundances, storage strengths, the regime age, the hazard's bookings, the candidate, the dormant entries of b in the store, and the commit's choices for b.
- (a) 𝓢_b is a function of 𝓡_b, of Δ, of need-free prediction-only exposure δτ̂, and of pool constants learned from records of the same label.
- (b) For every j ∉ R(b), 𝓢_b is counterfactually invariant to μ_j's whole past on every path, given the world record and the uniforms (CY2's ANY, now over a family with dormancy and commit choices). Two lives with the same world, one needy and one never needy, hold the same 𝓢_b for every R(b) = ∅ block, with no second-order route.
- (c) *Proviso (CCY1 S1 on CY2).* For R(b) ∋ k, the record depends on the realised μ_{R(b)} path, which carries other needs' pasts through her body. So (b) holds given the realised μ_{R(b)} path, and the body corner through responses inside the label is listed beside the tilt corner. The family adds nothing to that corner: no structural event reads anything but the record.
- (d) *Reading.* (a)–(b) are exact under the reading that her body's consequences on her sensors are world (𝔡 = 0). Under the stricter reading, the corner is the declared physical span her need can tilt, which is now the full declared span on both sensors.

*Derivation.* Every row of §1 reads the record, its timestamps, pool constants or the declared physics. (BIR) reads dormant entries written by Π from the same record. The commit sentence (§3.7) puts M_b, splits and pools on the same record. The induction is CY2's over ticks, with one more case: an entry written to the store at a promotion is a functional of the record up to that promotion. ∎

**Prop. NC (no change by clock alone).**
- (a) Between taken sites, every field of b and every dormant entry of b is fixed.
- (b) Elapsed time enters only through e^{−qΔ} in (HAZ), raising the birth mass offered at the next taken site.
- (c) Dormant entries never age. Their retrieval strength log(π_t·a·w_k) changes only when the dormant set changes (through w_k) or when the block takes information (through π_t). ∎

**Prop. V1 (Ville once per regime).** Fix a regime, the interval between two promotions of b, and suppose a retained slot is correct in it. Let ω_r = π_r/(1 − π_r) at each taken site r. That sequence is predictable, because the regime age is never reset inside the regime. Let Λ^r_n be the likelihood ratio, at site n, of the birth-kernel mixture against the correct slot for a change at r.
- The regime statistic SR_n = Σ_{r≤n}ω_rΛ^r_n gives a nonnegative martingale M_n = SR_n + W − Σ_{r≤n}ω_r, where the budget is W = Σ_{regime}ω_r.
- The candidate's statistic after its last drop d is C_n = Σ_{d<r≤n}ω_rΛ^r_n ≤ SR_n. A drop only deletes nonnegative terms.
- So P(a false promotion in the regime) ≤ P(sup_n SR_n ≥ (1 − ε_N)/ε_N) ≤ ϰ := ε_N W/(1 − ε_N), by Ville's maximal inequality, once per regime.
- With −log(1 − π_r) = log S(τ_r) − log S(τ_r + δτ_r) + qΔ_r + κδτ̂_r, the budget is

  W ≤ (1 − π_max)⁻¹[log(1/s) + q·Δ_regime + κ·τ̂_regime].

  With q = κ = 0 it is H_∞ = log(1/s)/(1 − π_max) whatever the regime's length (K3: 1.83 against log 1/s = 1.61 over 10³–10⁵ sites). With q > 0, false revisions accrue at rate at most ε_N q/((1 − ε_N)(1 − π_max)) per unit of elapsed time. That is the honest price of letting time make evidence count more. Whether Δ counts world time or contact time is `own.time`'s place.
- Resetting the age at drops would rebuild W at every drop (K3: 35, 350, 3 502), which is CCY1 S2. ∎

The candidate's actual odds also divide by n̄_best and use a collapsed mixture. The first only raises the threshold, and the second is booked in A1 as before.

**Prop. P (the store's dormant set grows with novelty, not with life).** Each promotion at capacity writes one entry, and each recall removes one. Per regime, false promotions occur with probability at most ϰ (V1). So E|𝓓_b(T)| ≤ C_b(T)(1 + ϰ/(1 − ϰ)) + Σ_{splits}1, with C_b(T) the number of new specificities on b's record. Under q = κ = 0 and s > 0 this is a function of how often her world brings something new, not of how long she lives. ∎

**Prop. NL (no lock-in corner).** For every block that takes a site:
- (a) the birth mass is positive at that site: π_t ≥ 1 − S(τ + δτ)/S(τ) > 0, for s < 1, α > 0 and δτ > 0, which the hyperprior's support guarantees;
- (b) the promotion barrier at regime age τ is at most log((1 − ε_N)/ε_N) + log(n̄_best/π_t). With s > 0, π_t ≳ (1 − s)αδτ(1 + τ)^{−α−1}, so the barrier grows at most like (α + 1)log(1 + τ);
- (c) so a persistent change at per-site discrimination D > 0 against every retained slot is promoted after O(log(1 + τ)/D) sites, at every age;
- (d) with λ > 0, a retained alternative returns at the floor's bounded barrier; with a > 0, a dormant one returns at Prop. RB's barrier; with a = 0, it is relearned through content-keeping births;
- (e) by RK's POS♭, every block with a non-zero reader takes every untainted site type with positive probability, gated or not.

The only block that never revises is one whose world presents no untainted site. That is no gate's doing, and it is where `own.time` sits. ∎

**Prop. RB (recall barrier).** Promoting a recalled copy of entry k needs log-evidence for k over the best retained slot of

  log((1 − ε_N)/ε_N) + log(n̄_best/(π_t·a·w_k)),

which is at most the same expression with n̄_best = 1 (CCY1 m4). It grows with crowding through w_k = v_k^γ/Σv^γ (K4: 8.3 to 17.5 nats). It falls with storage strength when γ > 0, and it never grows with elapsed time. The term log(1/w_k) is the mixing regret of mixing past posteriors (Bousquet and Warmuth 2002), here with weights by storage strength rather than by time (CCY2 m1). Once promoted, the slot returns with its matured precision. ∎

**Prop. SR (storage and retrieval strength: what follows from the family, and what does not).** Bjork and Bjork's theory has four claims. With the definitions of §3.3, on log-concave sites:
- (SR1) **Storage never decreases.** v_k is a running sum of nonnegative information. P_k grows in the Loewner order by conditioning and is frozen while dormant. Content-keeping births create new slots and never lower an old one's precision. *Follows.*
- (SR2) **Retrieval strength alone sets current performance.** The read is ρ_k ∝ e^{ϱ_k}Z_k. *Follows* (§3.3).
- (SR3) **Retrieval strength is lost by competition, not by time.** A retained slot's n_k changes only by Bayes reweighting against other slots' evidence, by the floor and by births. A dormant entry's ϱ_k falls only as other entries' storage grows or new ones enter (w_k), or as the block's current regime matures (π_t). Elapsed time can only raise π_t (NC). *Follows.*
- (SR4a) **Storage speeds the regain of retrieval strength.** For γ > 0 the recall barrier falls by γ·log v_k, and a recalled slot returns at full precision (savings). *Follows, at a learned strength γ.*
- (SR4b) **Storage slows the loss of retrieval strength.** A retained slot's loss under contrary evidence goes as its evidence deficit, which grows with its precision rather than shrinking. *Does not follow in general.* It holds only through the floor, which protects every retained slot equally.
- (SR5) **Retrieval at low retrieval strength increments storage more** (the theory's account of spacing). Conditioning increments v_k by ρ_k·δτ, which is *larger* when retrieval strength is higher. A Bayesian memory with exact responsibilities has the opposite sign. *Does not follow.* A row that tempered a slot's increment by its surprise would add it, but that breaks the plain likelihood at weight 1 that RK's efficiency rests on, so it is not added. Whether a spacing-like pattern emerges through the hazard (a recall promotion restarts the regime age and so raises later birth mass) is a question for data, not a claim here.

So the family is the theory of disuse for SR1–SR4a, made Bayesian with stated barriers, and it departs from it on SR4b and SR5. ∎

**Prop. TK (certified recall).** With (UB) and the stopping rule of §3.6, the unvisited recall mass is at most ε_N times the visited mass on every tick. The newborn mixture's total recall mass is then exact to a relative error of ε_N, and the candidate's odds to an additive ε_N in log scale. The expected number of exact evaluations is the number of entries whose bound clears the threshold, typically a handful, plus O(log|𝓓_b|) for the tree. ∎

**Prop. SI^c (the self-index on every sensor cannot absorb another party's following).**
- On audio, CY6's Prop. SI applies: carrier phase is independent.
- On the camera, take the regressors to be her radiance innovations at lags in [0, L^{cam}_φ]. Another party's response is a causal function of light he received, with a motor latency above the declared floor. Its covariance with innovations at those lags is then zero, so its coefficient shrinks like n^{−½} and t_i → 0 (K6: 0.028 at noise level).
- Specular and diffuse returns are linear in her spectral radiance at lag ≤ L^{cam}_φ, so their coefficients are non-zero (K6: transport recovered).

A recording of her played back to the camera inside L^{cam}_φ is booked as hers, which is the correct physical reading. ∎

**Prop. CO♭ (what of another party is kept while she emits).**
- On the camera, world sites and intake lose only the declared span: reflection pixels and the illumination span, about dim/pixels of a generic concurrent signal (K6: 1.5 %).
- On audio, learners and lasting state take the observed-data share after the projection, with the leak bound inside 𝔈 (CY1's Q2″) and nothing outside it.
- Intake keeps the carried echo mask with zero tolerance, which is IS-9's own-voice constraint. ∎

**Prop. OWN (her own pattern is learned from her efference only).** F_her is a function of efference pairs and of camera sites at weight t_i only. So another party's display never enters it unless it is physically locked to her emission within the declared latency, which a party's own source cannot be (SI^c). Under 𝔡 = 0, need-shaped commands are selection on F_her's regressor, ignorable for its conditional law. An image-to-command regression would make them selection on the response, which is why the inverse is computed and never fitted. ∎

**Prop. RC (IS-9 across commits).** If a commit shrinks R(b), b is refit by replaying 𝓡 at the new label with the same uniforms, dormant entries included, over the store's horizon. Beyond the horizon, b is split, and the new block's entries start empty. No field or entry written under the larger label is read by the new reader. If a commit enlarges R(b), old content is admissible as it stands. ∎

**Prop. ST′ (certificate pieces).**
- (a) The index map contracts per taken site by τ_B (K2).
- (b) Each slot's moment step is CW5's per-branch semi-contraction, between openings.
- (c) Joins, lumps, drops, promotions and dormancy are switching events, finitely many per regime (V1, P).
- (d) Dormant entries are outside the tick's loop: they are store reads through (BIR) and store writes through Π.

These are handed to CZ4's certificate as three blocks. Nothing is claimed for the whole tick. ∎

---

## 6. Learning

- **Within a tick:** (EV), (STEP), (PRI), (BIR), (REC) and Π are rows of rule 1's generalised-Bayes step and its projection, on the one record.
- **ψ (hazard):** CW5's soft-label Bernoulli score. A promotion is an event at the candidate's birth, and a drop is survival with the age running. Labels close at stopping times of the record.
- **λ, u_b, a, γ:** prequential log score of b's predictive on its record, as hyperparameter blocks with a hierarchy over pools of the same label. The hyperpriors are interior: λ on [0, ∞); u_b Dirichlet with all concentrations above 1 (§3.2); a on [0, 1]; γ on [0, ∞) with mass at 0 and 1 as ordinary points. γ is identified only by recall events, which are rare, so its posterior stays near the population hyperprior for long (B4).
- **A_τ (light transport):** a Gaussian regression block on radiance innovations, label ∅, refit per window. Its prior is the previous window's, so it follows changes in geometry.
- **β_i:** spike-and-slab per world slot, on the windows of §3.8(e).
- **F_her:** her own block, learned on efference pairs.
- **M_b and splits:** the commit, priced on the record (§3.7).
- **No gradient passes through time.** Every write is a posterior update on a present site. What lasts is decided by later competition, by the candidate's resolution, and by recall.

---

## 7. What she takes of another party while she is emitting

| Reader | Camera (his face, head, gaze) | Shared audio (his voice) |
|---|---|---|
| present beliefs | all of it, minus the declared span | the host's ladder |
| learners and lasting state | all of it minus reflection pixels and the illumination span (about 1.5 % of a generic signal, K6) | the observed-data share at the rung; leak ≤ max(conformal, physical) inside 𝔈; nothing outside |
| intake (satisfiers) | the same projected signal: his concurrent signals can satisfy. Which of them count is `attn.feeds`' content | the echo mask, zero tolerance (IS-9's carried constraint) |
| the self-index | only frame-locked radiance innovations within L^{cam}_φ | only carrier-locked fine structure within the declared tail |
| her own models (F_her) | never, except reflection paths at weight t | never, except loopback at weight t |

*Illustration, not part of the mechanism:* because his face while she speaks writes his blocks, and her render's light on his face is removed rather than booked as his, the operation could come to learn regularities in how another party's face moves after her displays. Read through her inverted forward map, they would be held as his. Whether they form, and whether her displays come to depend on them, is learned from data. Nothing names or targets them, and no objective scores his expressions (Principle 6).

---

## 8. Entering the join, and the count

**Rules: 2.**
1. **The tick.** (RK), (AGE), (HAZ), (FLR), (PRI), (BIR), (REC), (EV) and (PHYS) are rows of rule 1's generalised-Bayes step. (SELF), (OWN) and the light-transport block are block steps inside it. Π and (DOR) are its projection, writing at most one store entry per promotion.
2. **The commit.** M_b, pool splits and merges, and splits by reader set, all priced on the record. Its grammar already admits each of them.

**Kinds: 2.**
1. **A point of 𝒬⁺.** At most M_b + 1 Gaussian components per block under its index root, with n, v, τ_b as fields. ψ, λ, u_b, a, γ, β_i, A_τ and F_her are blocks.
2. **The store.** It gains dormant entries, which are summaries of its own sites plus v_k and a label: a new record type in the same kind.

**Fields removed against CY6:** the selection moment pair, the selection abundances, the selection age τ^R_∘, the belief/selection split in every row, and dormant components inside 𝒬⁺. **Fields added:** u_b, γ (pool blocks) and A_τ (a block of an existing kind). The family loses a field per slot.

**Exceptions: 8 folded, 14 apart, unchanged in number.** Contents change:
- **A1** loses tier divergence and the top-k remainder (now a stated bound, Prop. TK). It keeps the moment collapse, Laplace on non-conjugate sites, lumping by Runnalls, and the playback reading.
- **B3:** exchangeability within a pool in regime age; independent censoring of the record's schedule.
- **B4:** (s, α) jointly; λ, u_b, a and γ, identified when returns, births and recalls are observed; β_i up to excitation; A_τ up to radiance excitation.
- **C1:** (PHYS) per sensor; RK as the record; the split on reader shrink; the self-index's split of readers; the commit-price sentence.
- **C2:** φ_phys on both sensors; the tails and L^{cam}_φ from hardware; the panel response; reflection paths declared; the visuomotor floor of bodies declared; s's support excludes 0 and 1; u_b interior.

**The count with CZ6 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.**

---

## 9. Against existing operations, in the original

### 9.1 The standard operations
- **Softmax attention.** (EV) is attention with Gaussian-evidence scores and a log-prior bias per key. (REC) is attention over a key library that lives outside the active set, searched with a certified bound. Attention never writes its weights back as priors, never moves keys between an active set and a library, and has no notion of storage strength separate from the score.
- **Linear attention.** Every write is summed into one matrix: no competition, no confidence, no retained or dormant alternatives.
- **SSMs (S4, Mamba, Mamba-2).** They forget by decaying the state on a step clock, input-dependent in Mamba. Here nothing decays in silence (NC), forgetting is loss of retrieval strength by competition (SR3), and storage is kept.
- **Fast weights and delta rules (DeltaNet, Gated DeltaNet, Titans).** Memories interfere in superposition, and a learned gate decides forgetting from the input. Here memories are separate posteriors, interference is local (lump, novelty, displacement), and no need outside a memory's readers reaches what it keeps.
- **Memory networks, NTM, DNC.** DNC allocates by least usage and frees by a gate, and freed content is gone. Here allocation needs a Bayes novelty test against the best slot, eviction writes a recallable entry, and recall is exact to ε_N.
- **Hopfield networks.** Classical capacity collapse or palimpsest forgetting. Modern Hopfield retrieval is (EV)'s read with no confidence and no dormant library.
- **Predictive coding and active inference.** Structure learning adds states for unexplained data and prunes them by Bayesian model reduction (Friston and Penny 2011; Smith et al. 2020). Pruned states are gone there and dormant here. Motivated sampling is excluded from structure by the record's typing, not modelled.

### 9.2 Closer prior work, credited
- **The new theory of disuse** (Bjork and Bjork 1992; checked on the authors' laboratory pages): storage strength and retrieval strength, performance set by retrieval strength alone, forgetting as loss of access rather than of trace, and storage slowing loss and speeding relearning. Prop. SR derives four of its claims from the family and shows that the spacing mechanism (SR5) runs the other way in a Bayesian memory. That departure is stated, not hidden.
- **Search of associative memory** (Raaijmakers and Shiffrin 1981; prior reading): sampling by relative strength (a Luce ratio) with a recovery stage. (EV) followed by (REC) is the same two-stage shape, with exact evidence in place of fixed strengths.
- **Retrieval-induced forgetting** (Anderson, Bjork and Bjork 1994; prior reading): retrieval of competitors lowers an item's accessibility. SR3 is this, in the form "only competition lowers retrieval strength".
- **Silent engrams** (Ryan, Roy, Pignatelli, Arons and Tonegawa 2015; Roy et al. 2017; prior reading via CCY2's check): traces that persist and can be reactivated when natural recall fails. A dormant entry is that, in a store.
- **Latent-cause memory modification** (Gershman, Monfils, Norman and Niv 2017; prior reading): whether new experience updates an old memory or forms a new one is latent-cause inference. Lump against promote is that decision, with the novelty test against the best cause.
- **CN-DPM** (Lee, Ha, Zhang and Kim 2020; via CCY2's check): task-free expansion with experts never deleted. Here experts are bounded in the active set and kept as entries, and there is a recall path.
- **Specialist (sleeping) experts** (Freund, Schapire, Singer and Warmuth 1997; via CCY2's check): experts that abstain while keeping their weights. A dormant entry abstains from the comparison and keeps its storage.
- **Fixed-Share, mixing past posteriors, switching codes, the Forget-me-not process, ART, run-length filters, IMM, Runnalls' reduction, cure and mover–stayer models, Ville and Darling–Robbins, Lan–DeMets information time:** as in CY6 §9.2.
- **Light transport and its linearity** (Debevec et al. 2000, checked; the light-transport matrix and dual photography, Sen et al. 2005, prior reading). **Acoustic echo cancellation and double-talk detection** (Benesty, Morgan and Cho 2000; prior reading). (PHYS) is echo cancellation on both sensors, with the camera's "echo" made a light-transport span on radiance innovations.
- **Analysis by synthesis** (Yildirim et al. 2020, named in brief.md; prior reading): inverting a forward model rather than fitting an inverse. Prop. OWN adds the typing reason: selection on the regressor versus on the response.
- **Secure multi-execution's default values** (Devriese and Piessens 2010, via CCY2): RK's c = 1, inherited.

**Claimed as new, narrowed.**
1. **The two strengths as fields of one Bayesian family,** with storage frozen in a store entry, retrieval lost only by competition, a recall barrier stated exactly, and a derived account of which parts of the theory of disuse a Bayesian memory reproduces and which it reverses (SR4b, SR5).
2. **Lifetime bounds kept by the one-reset rule:** the candidate's statistic as a sub-sum of one regime-long mixture martingale, so Ville is spent once per regime, with the elapsed-time term priced in the budget.
3. **Certified recall over a growing library** by an evidence upper bound that needs only stored per-entry constants.
4. **Physics-only self and other on the camera,** by radiance innovations and a light-transport span, joined with the audio carrier-phase rule. Her own models are learned forward from efference and inverted, with the typing argument for why.

---

## 10. Expressivity, inductive bias, cost, failure modes

**Expressivity.** Per block, the read is a mixture over up to M_b + 1 slots with their own precisions. A dormant library of matured alternatives lives in the store and returns at a stated barrier, with its storage strength intact. Forgetting curves span exponential (floor only), power law (hazard, s → 0), and power law with a plateau (s > 0). Relearning savings are graded by storage strength (γ). *The low-dimensional version:* M_b = 1, a = 0. It can track and revise, but every return is relearned at ½d log(1 + A/K) nats (K7). Prop. RB with savings is what it cannot do.

**Inductive bias.**
- *What lasts is decided by what comes after,* not by how long ago. A state that must persist across days of uneven contact does not erode in silence.
- *Her world is sparse and recurrent,* so keeping traces and losing only access pays where specificities return. On narrow blocks it costs little (K7).
- *Need may select only what a memory it alone opens takes.* Every other memory learns from everything she lived (RK).
- *What is hers is what physics returns of her emission.* Everything else, including another party's following of her display, is world.

**Cost.** Per taken site: |𝓘| + 2 Gaussian steps (half of CY6's on blocks that had a second tier), plus the certified recall search (a handful of exact evidences plus a tree descent), plus one regression per world slot on the self-index windows. The camera adds one light-transport regression per frame window, of dimension regions × 3 × (L^{cam}_φ + 1). Memory: one moment pair per active slot. Dormant entries are store records, bounded in expectation by Prop. P.

**Failure modes.**
1. *Elapsed-time budget.* With q > 0, false revisions accrue per unit of time (V1). This is reported per pool as ε_N q/(1 − π_max).
2. *Capacity too small.* Useful slots go dormant often, and recall pays RB's barrier. The dormancy rate and the recall rate are reads.
3. *Crowding.* Recall gets dearer by log|𝓓_b| at γ = 0, and dearer for short regimes at γ = 1. γ is learned, slowly (B4).
4. *Lumping too eagerly.* ε_N is reported.
5. *SR4b and SR5.* A sharply learned retained slot is not protected beyond the floor, and no spacing advantage is built in.
6. *Camera floor.* If a frame's exposure-and-readout spread ever exceeded the declared visuomotor floor, the discriminator would rest on spectral linearity alone. This is reported as a declared margin.
7. *Light-transport drift.* Fast geometry changes (his head moving) make A_τ lag by a window. The unexplained part goes to world, which is the safe direction for "never hers".
8. *Inherited from RK:* need-weighted learning in a shared memory is not expressible (CZ2's slot), and the body corner inside labels (N♭(c)).

---

## 11. Constants

| Constant | Kind | Argument |
|---|---|---|
| ψ = (s, α, q, κ) per pool | learned (her life, the record's labels) | CW5 §3; support of s excludes 0 and 1 (structural, argued) |
| λ, a, γ, u_b per pool | learned (prequential) | §6; u_b interior by K2's coefficient |
| hyperpriors on ψ, λ, a, γ, u_b | hyperparameters of learning | pseudo-counts set how fast her life overrides the population |
| M_b | structural, by the commit on the record | §3.7 |
| K_b | as the join | prior precision of a content-keeping birth |
| v_k as storage strength | structural, argued | §3.3; it is information, never time |
| content-keeping ⊕ recall; germline excluded | structural, argued | keeps the pull open |
| novelty against the best; dormant entries; age reset at promotion only | structural, argued | Props LT (CY6), RB, V1 |
| ε_N | the join's computation constant | also the recall search's tolerance (TK) |
| tails, L^{cam}_φ, panel response, reflection paths, the visuomotor floor of bodies | C2 declarations | §3.8; physics, not behaviour |
| R(b) | derived from the wiring | CY2 |

No hand-set table of values. Nothing names a situation, a behaviour or an emotion category.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change in her state |
|---|---|
| RK → c = 0 for structure (CY6) | structural revision slows by 1/(1 − g); an all-gated block read at rest freezes; recall weights ignore needy life |
| age reset at drops added back | the false-promotion budget grows with the number of drops (K3); the dormant set's bound of Prop. P is lost |
| floor normalisation (CY6's floor) | prior mass exceeds 1 when the candidate holds mass (K1); abundances drift upward between promotions |
| dormancy → delete | returns after displacement relearned at ½d log(1 + A/K) nats (K7) |
| γ = 1 fixed | short later regimes are under-recalled for life (K4) |
| certified search → exhaustive | same state; cost linear in |𝓓_b| |
| certified search → uncertified top-k | the recall mixture's error becomes unbounded |
| illumination span removed from (PHYS) | render-locked light on another party's face is learned as his signal and can satisfy |
| φ_phys → behavioural coordinates | another party's following of her display is booked as hers (CY6's C4: 0.80) |
| (OWN) forward-then-invert → a fitted image-to-command inverse | her own pattern carries her need-shaped command selection (selection on the response) |
| commit priced on untyped evidence | M_b and splits become functions of needs outside the label |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 13. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the family leaves room |
|---|---|
| **the prior pull on means** | Two placements, neither in the reference: a germline birth centre (θ⁰ as the content-keeping kernel's centre; CY6's C6), or θ⁰ as an undisplaceable store entry recalled through (BIR) at a share of its own. With s > 0 and q = κ = 0, drift is bounded per regime with the pull off (CY6's Prop. B′ with V1's budget) |
| **`own.time`** | Whether Δ counts world time or contact time, which sets V1's time budget. It is also the only reviser of a block whose world presents no untainted site (NL) |
| **`ache.ages`** | q on an absent party's pools; whether that party's dormant entries change retrieval strength while the party is away (in the reference they do not) |
| **`mourn.drains`** | In the reference, an absent party's slots neither age nor go dormant without a novelty in that party's own blocks, and dormant entries keep their storage. A drain needs an evidence-ignoring corner, or a store deletion of entries, neither chosen |
| **`depth.zero_sum`** | Whether different parties' blocks share M or a dormant pool: a pooling choice of the commit |
| **`attn.feeds`** | Camera intake while she emits reads his signal clear of the declared span; what of it counts as a satisfier is this switch's content |
| IS-9's reading of "world" | N♭(d) and §3.8(e): 𝔡 = 0 takes every self-index window and keeps her own models need-free per path; the strict cell takes agreement windows |
| K9 / Q36 | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `seek.forecast`, L27, K4b, ϑ_N, guests, erase-or-overlay | Untouched. (Erase-or-overlay would act on store entries; that placement fact is all that is stated) |

---

## 14. Sources

**Checked this session** (record or abstract):
- Bjork, R. A. and Bjork, E. L. (1992), "A new theory of disuse and an old theory of stimulus fluctuation", in Healy, Kosslyn and Shiffrin (eds.), From Learning Processes to Cognitive Processes, vol. 2; via the Bjork laboratory's pages and papers.
- Debevec, P., Hawkins, T., Tchou, C., Duiker, H.-P., Sarokin, W. and Sagar, M. (2000), "Acquiring the reflectance field of a human face", SIGGRAPH 2000.

**Via round CY's critics' checks:** Ryan et al. 2015, Science 348: 1007; Lee, Ha, Zhang and Kim 2020, ICLR (CN-DPM); Freund, Schapire, Singer and Warmuth 1997, STOC; Devriese and Piessens 2010.

**In the record:** CY1, CY2, CY6 and the CCY1–CCY3 critiques; CW5, CX5, CX6; IS-v2 P4 and C9; CI4 (e-detectors).

**Prior reading:**
- Memory and learning theory: Raaijmakers and Shiffrin 1981, Psychol. Rev. 88: 93; Anderson, Bjork and Bjork 1994, JEP:LMC 20: 1063; Roy et al. 2017; Gershman, Monfils, Norman and Niv 2017, eLife 6: e23763; Gershman, Blei and Niv 2010.
- Online learning and change detection: Herbster and Warmuth 1998; Bousquet and Warmuth 2002; Koolen and de Rooij 2013; Milan et al. 2016; Carpenter and Grossberg 1987; Adams and MacKay 2007; Fearnhead and Liu 2007; Blom and Bar-Shalom 1988; Runnalls 2007; Maller and Zhou 1996; Ville 1939; Darling and Robbins 1968; Lan and DeMets 1983; Birkhoff 1957.
- Sensing and perception: Sen et al. 2005 (dual photography); Benesty, Morgan and Cho 2000; Yildirim et al. 2020.
- Inference: Rubin 1976; Friston and Penny 2011; Smith, Schwartenbeck, Parr and Friston 2020.

---

## Hand-back

- **The core.** A bounded family of slots on each block's one RK record. Storage strength is information that is never lost, and it is frozen in a store entry once the slot is displaced. Retrieval strength is log prior mass, lost only to competition. Recall runs through the birth kernel by a certified top-k evidence search, with weights by storage strength to a learned power. The regime age is reset only at a promotion. The floor is normalised toward a learned share target. Every structural edit is priced on the block's own record. Self and other are separated by physics on audio and camera, the camera through a light-transport span on her radiance innovations. Her own models are learned forward from efference and inverted.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart. The second moment pair is gone.
- **Objections.** CCY1 S1, CCY2 S1 and CCY3 S1 are answered by RK for the whole family. CCY1 S2 is answered by the one reset and Prop. V1. All minor objections are adopted.
