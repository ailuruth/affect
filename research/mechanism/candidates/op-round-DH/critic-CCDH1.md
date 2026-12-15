# Critic CCDH1, round DH: mathematics and internal consistency, with originality and expressivity

Critic CCDH1, round DH (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is genuinely new, and expressivity against attention, SSMs, memories and each field's own standard operations. The repository was searched with ripgrep before anything is called uncredited.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DH1 the join with one schedule and one rigidity rule | 4 | 5 | no |
| DH2 the morph coordinate and what a memory keeps | 3 | 5 | no |
| DH3 two-sided use plasticity and a learning clock per cell | 3 | 4 | no |
| DH4 the face and voice fibred in their own metric | 3 | 3 | no |

**Most original: DH2.**
- It replaces the hard leaf index with a coordinate of the causal state itself, z = ζ(σ), defined by causal conditioning under a fixed open-loop reference input. So the tree can split and merge without touching her act (SMOOTH), and the quotient feeds nothing discrete.
- It answers DF5's open slot from the same quotient: a store whose size is set by the record's predictive resolution, with a stated price for every forgetting (KEEP) and an act bound for each merge (FORGET-ACT).
- Prop. CONF (an empirical leaf table is policy-confounded at a coarse leaf) goes past my predecessor's repair, which used those tables.
- The coordinate itself is a predictive-state vector with randomly drawn tests, which is in the record (CF1; transformed PSRs). That needs crediting (m1). What is new is the reason for feeding it and the store's keep rule.

**Boldest: DH1.**
- It claims one lemma (RIG) from which every need-free claim of the line follows, with an exhaustive list of two failure modes and one leak bound. It also claims a convergence statement for banded steps under which nothing locks in.
- The bold parts are where it breaks:
  - the lemma's "iff" is false (S1);
  - the failure list misses latent partitions (S2);
  - its upper-side R is an order-one interior pull (S3; my predecessor's suggestion, wrong);
  - SA″'s small-step asymptotics fail at the dormant end of the band (S4).
- Each break has a one-line repair, and the join survives all of them.

**Read (binding).**
- 00-brief.md of round DH; the "Fields used so far" list in round DG's 00-brief.md; problem-core-operation.md.
- report.md: the summary after round DG, and Report 109.
- critic-CCDG1.md in full (the predecessor).
- DH1, DH2, DH3 and DH4 in full.
- Record items checked by ripgrep: CF1 (predictive-state representations, with Rosencrantz–Gordon–Thrun and Bowling et al. 2006 in its source list); CQ5 (Engle–Hendry–Richard weak exogeneity); CR5 (Jeffrey rigidity). I also searched for super exogeneity (no op-round hit), representational drift, tensor networks and symbolic dynamics (no hits) for §7.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Six short equation checks are in /tmp/claude-0/ccdh1/chk.py, with output in chk.out:
- **E1:** RIG(b)'s "iff", using a misspecified per-cell family under two tilts;
- **E2:** whether DH3's upper band edge is implied by its lower edges (100 000 random draws);
- **E3:** DH1's upper threshold (ε′Σŷ²)^{1/2}: the dominant share it allows at K = 50;
- **E4:** DG3's absolute slide: the self-consistent layer mass at K = 50, ε = 0.05;
- **E5:** DH4's 𝒫 = ℬ ∩ 𝒱^⊥ on a two-dimensional example;
- **E6:** DH2's FORGET-ACT bound against the input her policy actually uses.

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **The loop bound.** DH4's (a), ρ(L) ≤ ‖K̃_b^{1/2}B̃_wK̃^{1/2}‖₂·‖K̃^{1/2}B̃_bK̃_b^{1/2}‖₂, is right. L̃ = Σ_her^{−1/2}LΣ_her^{1/2} = B̃_wK̃B̃_bK̃_b telescopes, K̃ and K̃_b are symmetric PSD (Σ₀⁻¹K = JᵀS⁻¹J), and a cyclic shift splits the square roots. DH1's weighted-norm form equals DH4's (b). Both hold in E1. (a) is the one to export.
- **Curiosity.** DH1's ε_I = KL(q_t‖q⁰_t) is ≥ 0, its expectation is Lindley's information, and it is bounded by the surprisal −log p_{q⁰}(y) for quantised y (log p(y|ϑ) ≤ 0). The stationary identity ½log(1/λ) = ½log((λN* + 1)/(λN*)) at N* = 1/(1 − λ) is exact, because (λN* + 1)/(λN*) = 1/λ.
- **DH3's projection.** clip(c·p, ℓω, 1 − ℓ(1 − ω)) is the I-projection onto box ∩ simplex (from the KKT conditions). Its L1 move is ≤ 2·max(raise, removal) ≤ 2ℓ. DH3's K4 roots re-derive: −0.0787 and −0.0200 at κ = 1, T = 50, ρ = 0.1.
- **DH2's inequalities.** Weighted Pinsker gives JS_w ≥ 2w(1 − w)δ², from w(1 − w)² + (1 − w)w² = w(1 − w). DIM-N gives d_Γ ≤ j + (h − jκ)/κ = h/κ. CONF's mixture identity also holds.
- **DH1's one LOCK table** and **one his-slot table** are consistent with DH3 §3.4 and DH4 §8.1, except for the K4 "neutral" rows (DH4 m2).

**Newly broken or open.**
- **The rigidity lemma is stated with the wrong condition in three designs.** DH1 RIG(b), DH4 LEAK-M(a) and DH3 INV±(e) all say a fitted conditional is invariant to every tilt "iff the family is well specified". The exact condition is weaker: some parameter minimises every cell's loss at once (pointwise optimality). A family saturated in the coarse variable meets it even when it is misspecified inside every cell (E1). This *strengthens* the line's claims, and it is what DH1's F-np row and DH4's consequence-modulated family really rely on.
- **Latent partitions are a third failure mode.** Where κ is a latent unit index read through responsibilities (every mixture block: DF2's routing, HM's units), a move of the marginal changes which data each unit receives. That moves conditionals through data, even under (W) and (S). DH1 states this effect itself (P4: "R-on is a route by which a starved cell is fed by nearby content") without seeing that it contradicts its INV instance.
- **The upper side of the homeostat is still not right.** DH1's form is an order-one interior pull (E3). DH3's form is redundant: its upper edge is implied by its lower edges (E2). My predecessor's S3 asked for a two-sided term; neither design has a working one, for opposite reasons.

---

## 1. DH1: the join with one schedule and one rigidity rule

### 1.1 Strongest form

Round DG joins as one operation with every serious objection answered by name.
- **HM as every block's schedule,** with share and statistic counts split and per-unit statistic clocks. SA″ gives tracking, a Lyapunov spread and exit times, so nothing locks in on the finite-horizon row. SA′ and LOCK(a) are the T-∞ row.
- **RIG** states Jeffrey rigidity once, with a leak bound (covariate shift under misspecification) and five instances, each with its κ.
- **One his-slot table** per K4 reading.
- **Curiosity** as a shadow posterior's gain net of forgetting, bounded by surprisal under a derived floor, with a long-run rate set by learned drift.
- **A starved cell's place** with six coordinates and one composite table, none chosen.

Re-derived:
- RIG(a) both ways;
- RIG(c)'s gradient bound (∇R_g(φ₁) = ∫∇ℓ_z d(Q^κ − P^κ), then strong convexity);
- C5's scalar variance, γσ²/(2a − γa²);
- the curiosity identities (§0);
- LP's replay cut, which closes both horns of CCDG1 S3.

### 1.2 Serious

**S1 (serious; §2.1 RIG(b), §2.3). The "iff" in RIG(b) is false, and so is "two failure modes and nothing else".**
- **The sufficiency direction is right.** Under (W) and (S), φ*(g) = φ*(1).
- **The necessity direction fails.** Let the family give each cell its own parameter φ_z, misspecified inside every cell. Each ℓ_z then depends on φ_z alone, so argmin Σ_z w_zℓ_z is the per-cell argmin for every weight vector w. The fit is invariant to every tilt, and (W) fails.
  - E1: a Gaussian fitted per cell to bimodal cell laws gives identical fits under weights (1, 1, 1) and (5, 1, 0.1).
  - A shared-variance family, which fails (S′) below, moves from 8.17 to 6.10.
- **The exact condition** for "φ*(g) = φ*(1) for every g with the same support" is:
  - **(W′) pointwise optimality:** some φ₀ minimises ℓ_z for P^κ-almost every z at once (in the convex case, ∇ℓ_z(φ₀) = 0 for every z);
  - **with (S).**

  (W) ⇒ (W′), and a κ-saturated family ⇒ (W′).
- **Repair.** Replace (W) by (W′) in RIG(b). Restate failure mode 2 as "no common minimiser across cells". Note that DH1's F-np row and DH4's c-modulated family satisfy (W′) whenever their κ-dependence is saturated at the cells' resolution, whether or not they are well specified. This is strictly better news for the line, and the leak bound (c) is unchanged.

**S2 (serious; §2.3 instance 3, §5.2 P4). A third failure mode: a latent κ. INV "in full" holds per commit, not over commits.**
- **What RIG assumes.** RIG's setting takes κ to be a measurable map of the observed variable.
- **What HM's units are.** In every mixture block (DF2's routing r_c(o) = π_c p(ψ|η_c)/Σ, HM's units), the unit is latent. Data are credited by responsibilities that read the shares.
- **What follows.** R changes the shares, so the next commit's responsibilities change, so the data credited to u change, so χ_u and μ_u move. That happens with data, under (W) and (S) alike.
- **DH1 derives this itself in P4** (a floor-held cell takes "a share of every content whose likelihood under its claim is nonzero"). So instance 3's "every conditional moment of every unit is unchanged by R" holds at the instant of R only.
- **Repair (either):**
  - Add **failure mode 3, a latent κ:** the partition is inferred through a posterior that reads the marginal. Restate INV as "R moves no conditional except through data routed to the unit; the routing bias is ≤ ‖Π(p) − p‖₁ ≤ 2ε_b times the responsibilities' sensitivity to shares". That is a read.
  - Or keep an R-ledger per unit (n^s = n^{s,data} + n^{s,R}, one float, kind 1) and compute the responsibilities *for statistic writes* from n^{s,data}, keeping the banded shares for reads and the act. Then INV holds over commits. The cost is that the floor no longer feeds a dormant cell by routing, so its receptivity comes from the clock-widened claim alone. That cost belongs at `mourn.drains` as a row (P4′), not chosen.

**S3 (serious; §1.1 (R), upper side). θ⁺_b = (ε′_bΣŷ²)^{1/2} is an order-one interior pull, not a layer.**
- **Why it always binds.** With one unit dominant, Σŷ² ≈ ŷ_u², so θ⁺ ≈ √ε′·ŷ_u < ŷ_u for every ε′ < 1. The removal is always active on a dominant unit. It stops only when ŷ_u²(1 − ε′) ≤ ε′Σ_{v≠u}ŷ_v².
- **E3 (K = 50, others equal):** the dominant share is capped at 0.076, 0.125, 0.30 and 0.59 at ε′ = 0.25, 0.5, 0.9 and 0.99.
- **What it breaks.** No convention can hold a block. That contradicts "zero on the interior", META+, and SA″(c)'s "shares wander over the shell". The removal is also non-conservative: it lowers N^s, which removes precision without evidence, the mirror of CCDG1's S2. This form came from my predecessor's S3 repair, and it was wrong.
- **Repair.** Take DH3's conservative projection for the join's R, which DH1 already says DH3 owns. Its only upper-side action is the common factor that pays for the lower floor. If the operator's line wants genuine depression of a dominant unit, use an *independent* upper edge q_u ≤ 1 − ε_up with ε_up > ℓ_b(1 − ω_u), and book its mass ε_up as part of the layer (see DH3 S1).

**S4 (serious; §1.2 SA″). The small-step theorems are applied at γ̄ = γ_max, which is not small at the dormant end, and the exit times use the wrong step.**
- **The step is not small.** γ_max ≈ m̄/ν_lo is DH1's own "unit in long disuse under M-W". With m̄ ≈ ν_lo it is about ½. Weak convergence as γ̄ → 0 then needs ν_lo ≫ m̄, while receptivity wants ν_lo small. The two pull against each other.
- **The band ratio is fixed by precision floors.** c₀ = γ_min/γ_max ≈ ν_lo/ν_hi, so "pinned between two constants" means between two precision floors.
- **The steps are random.** γ_k is adapted and data-dependent, so the time change by γ_k/γ̄ is a random, state-dependent clock. That is admissible in Kushner–Yin, but the quasi-potential is then that of the state-dependent noise, not of one γ̄.
- **The exit time is at the local step.** Near a used stable zero the step is ≈ γ_min. exp(ΔU/γ_max) is a *lower* bound on the exit time, not its order.
- **Repair.**
  - Write SA″ for the regime ν_lo ≫ m̄ (a hypothesis with a read: m̄/ν_lo).
  - Outside that regime, state the return of a dormant unit as one large step, a transient of size up to m/(ν_lo + m), followed by SA″ from the new point.
  - Give exit times as ≍ exp(ΔU_γ/γ_loc), with γ_loc the step at the basin and ΔU_γ the quasi-potential of the step-weighted noise.
  - None of this changes "nothing locks in while T_max < ∞".

### 1.3 Minor

- **m1 (§6.2, LOOP).** The weighted-norm bound is DH4's (b). It is valid but loose: 49.6 against ρ(L) = 1.922 in E1 (DH4 K1). Adopt DH4's read-weighted (a) as the exported read.
- **m2 (§4.1–4.2, curiosity).** The surprisal bound needs quantised y and a Dirichlet predictive per conditional cell. Gaussian blocks have no such bound, so cap f_I's scope to quantised blocks, or floor the Gaussian predictive's density. The rate identity is per datum under M-I. Under M-W, forgetting accrues in disuse and the gain arrives in a lump on return, so the identity holds as a long-run average over arrivals. Under DH3's three rates the floor is (d_b/2)(r^U Ā_u + r^B Ā_b + r^W), not d_b/(2T_b).
- **m3 (§4.3 row (c)).** "Information about 𝒬: the split evidence of leaves she occupies" makes f_I's intake, and so her act, change at a tree move. That breaks DH2's SMOOTH and Clause BAR, under which 𝒬 is a read. Repair: define row (c) as information about the morph map at z (ϑ's test predictions at z_t), not about leaves.
- **m4 (§2.1(c)).** Since ∫d(Q^κ − P^κ) = 0, sup_z‖∇ℓ_z‖ can be replaced by inf_a sup_z‖∇ℓ_z − a‖, which is tighter. "Near φ*(1)" needs strong convexity on a set that contains φ*(g). State it.
- **m5 (§5.3, "exchange and floor" row).** "Rests at ≈ ω_fθ⁻" holds only for a floor fixed at birth. With a live-measure floor (band edge ∝ the cell's current volume), DH3 K4 shows the pair still drains, at the slowest root of s² + (κ + 1/T + ρ)s + ρ(κ(1 − ℓ) + 1/T). Split the row into live and birth measure, as DH3 §5.1 does. θ⁻_b also slides (ε_bΣŷ²), so C4's fixed θ is a special case.

---

## 2. DH2: the morph coordinate and what a memory keeps

### 2.1 Strongest form

- **The coordinate.** z_t = (P_ϑ(τ_k ‖ η_t))_k is a function of η, ϑ and fixed tests only. For a linear model it is O_Tη, which is injective on causal states once rank O_T reaches the observability rank (I re-derived this: equal Oη gives equal test probabilities for every test).
- **What follows:**
  - no move of 𝒬 changes the act;
  - leaves are automaton states, with (Q) as the fallback;
  - one evidence test splits and merges both 𝒬 and the store;
  - a merge costs n·JS^{ν∅} (Slonim–Tishby, credited) and changes any cost-to-go by at most osc(c)·δ;
  - need coarsens only at read time (DEC-M);
  - DIM extends to any number of hidden states through Kaplan–Yorke.
- **The two good catches.** CONF shows that leaf tables are policy-confounded (C4's 0.55 against 0.83). C5 shows that LOSS is exact only under an open-loop input.

### 2.2 Serious

**S1 (serious; §4.1 PRICE, Prop. KEEP). PRICE is the model's expected log-likelihood ratio, not the record's evidence.**
- **What the G-statistic identity covers.** It holds for *empirical* tables: the realised log-likelihood ratio of separate against pooled is n·JS_w(p̂_a, p̂_b).
- **What PRICE computes.** It is evaluated on *model morphs* m̄_a and m̄_b, which are deterministic functions of the filed η's and ϑ. So Π is E_{model}[LLR], the evidence the model expects if it is right. No realised future output enters.
- **What follows.**
  - The data that fitted ϑ are used a second time.
  - Any distinction the model draws, even a spurious one, survives once n·J > ½k log n. That is KEEP(b), and n grows by filing alone.
  - KEEP(c)'s "converges to the partition by causal state" is therefore the model's partition, not one the record confirms.
- **Repair.** Price a split or merge by the **realised causally conditioned LLR**,

  Λ(a, b) = Σ_{s ∈ a∪b} log [ P(y_{s+1:s+ℓ} ‖ x; group morph) / P(y_{s+1:s+ℓ} ‖ x; pooled morph) ],

  over the filed sites' own outcomes. The policy's factors cancel between the two hypotheses (Kramer's factorisation), so Λ is policy-free as a test even at lived inputs. Need reaches it only through coverage, which is the site rule's "what it sees". Keep (PRICE) under ν_∅ as Λ's forecast, which is a read. The G-statistic identity then applies literally.

**S2 (serious; §4.3 FORGET-ACT). The act bound holds in mean square over ν_∅, not at the inputs her policy issues.**
- **Where Pinsker applies.** It bounds JS per input word. PRICE averages over x ∼ ν_∅, so (FA) bounds the root-mean-square δ under ν_∅. Her cost-to-go is evaluated under her own inputs.
- **E6.** Two inputs: the morphs agree at x = 0 and differ at x = 1. FA gives δ ≤ 0.80, but the actual TV at x = 1 is 0.98.
- **In general.** δ_x² ≤ E_ν[δ²]/ν_∅(x), and over L-step words ν_∅(x) = k_U^{−L}. So the per-word factor can be k_U^{L/2}.
- **Repair (either):**
  - write |ΔΦ_c| ≤ osc(c)·(E_ν[δ²]·χ²(P_act‖ν_∅) + E_ν[δ²])^{1/2}, through Cauchy–Schwarz on dP_act/dν_∅, with that χ² as a read. Reading her act law in a *read* is harmless;
  - or price merges by sup_x JS. That is more conservative and stays need-free.

**S3 (serious; §2.3 row R-IW). The importance weight ν_∅(ū)/p_act(ū | η) reads her act law, and her act law reads gates.**
- **What p_act depends on.** p_act is the tilted law, exp(−Φ(μ, …)/α)·π_hab, so the weight is a function of μ per datum.
- **What the record forbids.** Prop. CE(a), and DH1's own §2.2, forbid reweighting by any density that reads a gate. DF4's W is admissible only because it is a need-free propensity on the state.
- **Repair.** Weight by the habit's propensity ν_∅/π_hab at habit or twin draws, where the act law *is* the habit (a sub-row of ϑ_N). Elsewhere, use DF4's need-free W, which corrects the input half up to need's tilt. Type the full-act row as need-laden per datum, beside ϑ_N, not as a closure.

### 2.3 Minor

- **m1 (credit; §1.4, §2.2, §8).**
  - z with randomly drawn tests is a (transformed) predictive-state representation: Littman–Sutton–Singh's test probabilities, and Rosencrantz–Gordon–Thrun's random projections. CF1 holds both in the record, so credit CF1.
  - CONF is the non-blind-policy bias of Bowling, McCracken, James, Neufeld and Wilkinson 2006, also in CF1's sources.
  - §8's SSM paragraph should say that CF1's cone state is already such a coordinate for its own model class.
  - What is the line's own is feeding the quotient's coordinate in place of a presentation, under ν_∅, for need-freedom.
- **m2 (§1.4 (Z)).** P(τ_k ‖ η) scales like k_O^{−ℓ_k}, so coordinates of long tests are exponentially small. The habit's features, and SMOOTH's Lipschitz constant, depend on that scale. Normalise each coordinate (log z_k, or z_k divided by its ν_∅-mean).
- **m3 (§1.4, moves 1–3).** Termination is shown for determinisation alone. A closure merge is accepted on the *summed* evidence against a summed price, so a forced pair with Π_i > ½k_i log n can be merged and then re-split by sufficiency at the next commit. Require every pair in the closed set to pass individually, or show that each accepted move strictly raises the penalised evidence. That evidence is bounded on a finite record, so the loop then terminates.
- **m4 (§10, DH3 seam).** DH2's caution, that a floor's mass must not enter n in PRICE, is answered exactly by DH3's split. PRICE's n is the statistic count n^χ (or the W-weighted filed mass), never the share count n^s.
- **m5 (§10, L25 row).** "Information gain about 𝒬" breaks SMOOTH (DH1 m3). Write it on z or ϑ, or about the store's pairs through Λ's forecast, never on leaves.

---

## 3. DH3: two-sided use plasticity and a learning clock per cell

### 3.1 Strongest form

- **HM±.**
  - Share counts are kept apart from statistic counts, which is the standard Dirichlet/component parametrisation, credited.
  - Tempering is variance-only (CJ6's form) on two clocks.
  - The use term is an exact, conservative, equivariant I-projection onto a band whose total floor is ℓ_b ≤ ε_b for every use pattern.
- **What it fixes and restates.**
  - DG3's absolute slide is corrected.
  - FAST and FLOOR carry the 1/m.
  - STARVE′ splits into shares (only a prior re-mix raises an unfed share) and precision (reopened by every clock but the unit's own information time), credited to CJ2, CV5 and CJ6.
- **Tempo per cell.** Three learned, need-free rates per unit, (r^U, r^B, r^W), with an honest identification statement (K7) and a precision ceiling.
- **Re-derived:**
  - WELL;
  - the projection's KKT form;
  - L1 ≤ 2ℓ;
  - FAST±'s determinant (κ(1 − s) − g)/τ;
  - K4's roots;
  - the birth-measure rest 0.0196;
  - FLOOR's Feller form 2κℓω ≥ η²/m.

### 3.2 Serious

**S1 (serious; §2.2 (R±), §3.3 FAST±). The upper edge is implied by the lower edges, so R± is one-sided in effect.**
- **The argument.** Sum the lower constraints over v ≠ u: Σ_{v≠u}q_v ≥ ℓΣ_{v≠u}ω_v, that is, 1 − q_u ≥ ℓ(1 − ω_u). This is exactly the upper edge. E2: 0 violations in 100 000 random draws.
- **What follows.**
  - B_b is the lower box alone, and the projection never clips from above.
  - FAST±'s "upper side", with θ⁺ sliding at s ≤ 1.13ε, analyses a constraint that never binds on its own.
  - A dominant unit is depressed only through the common factor c that pays for the floors, at a total ≤ ℓ_b.
  - That is a conservative floor, not BCM's depression above θ_M. CCDG1 S3's request is still open.
- **What survives.** Every claim about the floor: conservation, the ≤ ε layer, INV per commit, and FAST as one condition on the lower side.
- **Repair (either, the choice belongs to the line):**
  - **(a)** Rename R± "the conservative floor". State FAST as κ_b(1 − s_b) > g_L on the lower side, with the dominant side governed by conservation and by LOCK(c) at N_eff ≤ ν_hi.
  - **(b)** Add an independent upper edge q_u ≤ 1 − ε_up with ε_up > ℓ_b(1 − ω_u). Book its mass ε_up in the layer (total ≤ ℓ_b + ε_up). Restate FAST on that edge.

  Do not use DH1's (ε′Σŷ²)^{1/2} (DH1 S3).

**S2 (serious; §3.1(e) INV±, §5.1). "Zero when the family is well-specified and untied" is false for commits that carry data, because the unit is latent.**
- DH3's read, "Δμ after a data-free R± step", is zero. But the next data-bearing commit credits data by responsibilities ∝ p^s_u p(z|η_u), which read the banded shares. A unit lifted to ℓω_u receives a share of nearby content and its mean moves toward it. §5.1 says exactly this ("its floor share takes ℓ·p(ψ|η_c)/Σ of each nearby content").
- **Size.** Even under correct specification, the M-step is then biased by the gap between banded and evidence shares, ≤ 2ε_b in L1.
- **Repair.** As in DH1 S2:
  - state INV± per commit, and over commits "no conditional moves except through routed data, with routing bias bounded by 2ε_b × the responsibilities' sensitivity" (a read);
  - or keep an R-ledger and compute statistic-write responsibilities at evidence shares (one float per unit, kind 1), with its cost to receptivity written at `mourn.drains`.

**S3 (serious; §4.2, "need-free under a well-specified family"). Ignorability is claimed relative to her past, but the rate fit conditions only on the unit's own statistic.**
- **What the fit conditions on.** The prequential score conditions on (μ_u, λ_u n^χ_u) and the gap's composition.
- **Where ignorability fails.** Her return policy reads her whole past, through gates and z. If that past carries information about how far u's content has drifted (other blocks' data correlated with u's world, or need itself caused by the same world change), then the gap composition is informative about the returning datum *given the unit's model*.
- **Consequence.** That is missing-not-at-random relative to the fit's conditioning set, even though it is "a function of her past". The fitted rates then carry need's selection without any misspecification. Rubin's ignorability needs the missingness to be ignorable given what the *model* conditions on.
- **Repair.** Condition the rate fit on the covariates the return policy reads: a need-free state summary such as z_t at the gap's start (DH2). Or weight returns by DF4's need-free propensity on the state, a reference gap law given the state, and promote row (a) from "under misspecification" to "always". Read: the fit's change when z is added as a covariate.

### 3.3 Minor

- **m1 (§0, "2.45 of the mass").** 2.45 is DG3's floor *sum* at concentrated use. It is an infeasible target, not a mass. Self-consistently, with use tracking shares, θ falls as use spreads. At K = 50 and ε = 0.05 the dominant unit settles at 0.467 and the layer holds 0.533 (E4). The correction stands, since 0.53 ≫ ε, but say "about half the mass", not "more than all of it".
- **m2 (§2.1, credit).** ℓ_b = ε_b/C_b falls as use concentrates. That is the opposite direction to BCM's θ_M = ⟨y²⟩, which rises with activity. 1/C_b is the Rényi-2 effective number (a Hill number) of units in use. Call it a breadth-scaled floor and credit the effective-number literature. "BCM's form" overstates the kinship.
- **m3 (§4.2, identification of r^U).** At a return after disuse, ΔI_u is only the returning datum. So r^U is identified from within-use runs, not from gaps. State this as a read beside K7 (the information on r^U from consecutive own data).
- **m4 (§3.2, FLOOR at concentrated use).** With uniform ω and concentrated use, ℓ_bω_u = ε/K² (2·10⁻⁵ at K = 50). The Feller condition then needs κ_b ≥ η²K²/(2εm), which is steep. Say that a wide, concentrated block's small units sit below Feller and touch zero reflectingly, and give the read.

---

## 4. DH4: the face and voice fibred in their own metric

### 4.1 Strongest form

- **Face and voice laws** factor into a consequence marginal times a fibre conditional. The consequences are what is seen or heard, what is felt, and effort; for the voice they are conditional on Claude's words. Need's tilt is consequence-measurable, so fibres are rigid (Jeffrey; FIB′ as Bradley's sufficiency).
- **The loop bound** in each prior's own metric, (a), is tight in E1 (1.922). It extends to switching reads in one common metric and per frequency (generalised Nyquist).
- **LEAK-M** gives the misspecification leak with two reads.
- **Visible efference** closes the his-slot reader.
- **Effort** takes co-contraction out of the fibre.
- **The voice** is a word-indexed bundle of fibres.
- **Re-derived:**
  - (a) and (b);
  - K̃'s symmetry;
  - K2's log-determinant identity;
  - the sign rule 1 − mean(1 + h)⁻¹;
  - LEAK-M's first-order form;
  - the sufficiency of sup_ω ρ(L(jω)) < 1 for no encirclement of +1.

### 4.2 Serious

**S1 (serious; §6.2). 𝒫 := ℬ ∩ 𝒱^⊥ is not "the directions that move her body and change nothing seen". The four-way table holds only when the two projections commute.**
- **What 𝒫 is.** 𝒱^⊥ = ker J̃^vis, and ℬ = row[J̃^felt; J̃^eff]. Their intersection can be {0} while private directions exist.
- **E5.** J^vis = [1, 0], J^B = [1, 1]. The direction (0, 1) is unseen and moves her body, yet row(J^B) ∩ ker J^vis = {0}.
- **The table.** The four parts 𝒱∩ℬ, 𝒱∩ℬ^⊥, ℬ∩𝒱^⊥ and (𝒱 + ℬ)^⊥ span the space only when every principal angle is 0 or π/2.
- **Repair.** Define the parts by kernels:
  - joint fibre ℱ₀ := ker J̃^vis ∩ ker J̃^B;
  - private face 𝒫 := ker J̃^vis ⊖ ℱ₀;
  - display-only 𝒟 := ker J̃^B ⊖ ℱ₀;
  - both := (ker J̃^vis + ker J̃^B)^⊥.

  These form a direct (not orthogonal) sum of the whole space, with dimensions f, k_V − f, k_B − f and n − k_V − k_B + f. FB, "ν = 0 on 𝒫" and the look read carry over unchanged. Keep the principal angles as the graded read.

**S2 (serious; §3.4, ϑ_N). Disjoint parameters are argued "from identifiability", but shared parameters are identifiable, and the property the design uses is super exogeneity.**
- **Weak exogeneity is about efficiency.** Engle–Hendry–Richard's weak exogeneity concerns efficient *conditional* inference. Shared parameters are identified from the joint likelihood, often more precisely, so the first bullet's "not separately identified" is wrong.
- **What the design actually uses.** Its third bullet, invariance of manner's target to every shift of the consequence frequencies, is EHR's **super exogeneity**: weak exogeneity plus invariance of the conditional parameters under changes of the marginal process. That is Haavelmo's autonomy. It is an assumption about her plant and her learner, not a consequence of identifiability.
- **Not in the record.** A ripgrep finds super exogeneity in no op-round file. CQ5 uses only weak exogeneity.
- **Repair.**
  - Rename the argument and credit EHR 1983's super exogeneity.
  - Say that (F) *assumes* autonomy of manner under consequence-marginal shifts from any cause, which is why it is argued independently of ϑ_N. Row U is the denial of autonomy and stays beside ϑ_N.
  - Add the field's own test as a read: constancy of π^⊥'s parameters across regimes of the consequence marginal, where regimes are segmented by the marginal's own change points (tape, world, look), never by μ.

**S3 (serious; §3.2 LEAK-M(a), §3.5 R-w). "Zero for every tilt iff well specified" is false, H is the wrong matrix, and R-w is need-free only in population.**
- **(a) The iff.** As in DH1 S1, the exact condition is a common maximiser across consequences (s(c; θ₀) = 0 for every c). A consequence-saturated family meets it whether or not it is well specified inside fibres (E1). This is what §3.3's c-modulated family needs, and it is weaker than (W).
- **(b) The matrix.** Under misspecification, −E∇²log π^⊥ ≠ Fisher information, because the information-matrix equality fails (White's A against B). The first-order leak needs H := −E_{q_ref}E[∇²_θ log π^⊥_θ₀], not "the Fisher information".
- **(c) R-w per path.** The weight r(c) = q_ref(c)/q̂(c)^γ reads q̂, the admitted consequence density, which is need's history. Two lives that differ only in need's past weight the same datum differently. So R-w makes the *population* target need-free, but not the per-path fit at satiation (IS-9 per path). It does escape CE(a)'s per-datum gate read, as DH4 says.
- **Repair.**
  - State (a) with pointwise optimality.
  - Put the expected negative Hessian in the leak, with its read Ĥ.
  - Type R-w as "need-free in population, need-laden per path" beside IS-9's per-path statement.

### 4.3 Minor

- **m1 (§5.2 K1; hand-back).** "Attained exactly" in E1 is a rank-one artefact: J = [1, 1] makes K̃ rank 1, and K_b = K. With rank J ≥ 2, (a) is an upper bound only, so report ρ(L)/(a) in K1's sweep. The hand-back's "it holds uniformly over switching reads" overclaims. For switching, only max_t‖L̃_t‖₂ holds, which is (b)'s order (K1b: 30.2 against 0.52).
- **m2 (§8.1).** Three items conflict with DH1:
  - "K4's neutral in a cut: three rows … same" across readings. DH1 §3.2 shows that under (i)–(iii) his learned rest equals the prior neutral, so the first two rows coincide.
  - "B_w under (ii) and (iii) is a zero-mean prior scale, as in DG1". DH1 §3.4 withdraws any reference in that cell and writes three rows.
  - "Fitted on ⊘_full only" for the ϑ_N route under (iii) has no regressor there, so B_w stays at its prior.

  Adopt DH1's cells.
- **m3 (§7.3).** "She hears more of his voice through her own vocal manner than she sees of his face through her facial manner" follows only if her synthesiser's redundancy ratio exceeds her face's. Make it a read: the share of zeros in ρ^V against ρ, per word class.

---

## 5. Joins and special cases

- **One corrected rigidity lemma (RIG′) for all four designs.**
  - Invariance of a fitted conditional to every tilt of an *observed* κ ⇔ (W′) pointwise optimality and (S) separation.
  - The leak under failure is RIG(c), with DH4's H.
  - A **latent** κ (mixture units, routing) adds the routing bias ≤ 2ε × the responsibilities' sensitivity.
  - DH1 RIG, DH2 §2.3, DH3 INV±(e) and DH4 LEAK-M are four instances. All four carry the same "iff" slip, and DH1 and DH3 miss the latent case.
- **DH3's HM± is DH1 §1.1's deeper form,** and the join should take it whole. That includes the conservative projection (DH1 S3), the variance-only tempering, the three rates (DH1's per-unit clock λ_u = exp(−Δτ_u/T_b) is the r^U corner), and the live/birth-measure split of the starved-cell rows (DH1 m5).
- **DH2's PRICE uses DH3's statistic count.** n in PRICE is n^χ (or W-weighted filed mass), never n^s. That answers DH2's own caution, and under it the floor keeps no distinction alive.
- **DH2's z and DH4's visible efference are one principle.** Every reader receives a coordinate of its quotient, never a presentation:
  - z = ζ(σ) on states (causal equivalence);
  - ê = E[u | C^vis(u)] on inputs (the fibration, the input-side quotient of CCDG1 §5);
  - the voice's word-indexed fibre is the same quotient with words as a covariate.

  DH4 is the one-step, input-side special case of DH2.
- **DH1's LOOP is DH4's (b);** export DH4's (a).
- **DH1's curiosity × DH3's tempo.** The long-run intake floor becomes (d_b/2)·(r^U Ā_u + r^B Ā_b + r^W), and it is 0 exactly on cells whose three learned rates are 0 (the T-∞ row).
- **DH1 × DH2 seam.** L25 row (c) and DH2's curiosity row read 𝒬 (DH1 m3, DH2 m5). Written on z, they keep SMOOTH.

**Join count per design.**

| Design | Joined with the others | Write rules | Kinds of state | What it adds |
|---|---|---|---|---|
| DH1 | host | 2 | 2 | per unit n^s and a_u; per block θ⁻ (θ⁺ dropped under S3); the shadow posterior per scoped block; with S2's ledger, one float per unit |
| DH2 | yes | 2 | 2 | T and 𝒬 with its pointer (kind 1); n_i and m̄_i per store entry (kind 2) |
| DH3 | yes | 2 | 2 | n^s, a_u, three rates and (birth row) ω° per unit; ℓ_b and two share-clock rates per block (all kind 1) |
| DH4 | yes | 2 | 2 | nothing new in kind: A_U is DE2's existing columns, the voice factors reparametrise its emission, and the rest are reads |

All four stay one operation. No repair above adds a rule, a kind or a module.

---

## 6. Expressivity and originality, in brief

- **DH2 against attention, SSMs and memories.** Its store is the only one in the line, or among the standard operations, whose size is set by the record's predictive resolution with a priced forgetting. Attention keeps the raw window. The delta rule forgets along the next write. NTM/DNC slots are never merged by equivalence. The nearest prior work is the agglomerative IB (credited) and Nagy–Török–Orbán's semantic compression (credited). After S1's repair, the stopping rule is the realised evidence, which is new against both.
- **DH3 against Mamba's Δ, GRU-D and ACT-R.** Learned clocks per unit that temper precision only, with interference and decay separated where life identifies them. The field's own standard operations (synaptic scaling, BCM) regulate every cause of activity toward fixed set points. HM± regulates only admitted filed mass and moves no conditional per commit.
- **DH4 against OFC and DIVA.** Motor equivalence from rigidity rather than from region-shaped targets or an effort optimiser. The voice's word-indexed fibre bundle has no counterpart in DIVA, whose targets are per speech sound.
- **DH1** adds no operation. Its contribution is one lemma (after S1 and S2) and the schedule.

---

## 7. Proposed slots for round DI (a widening round; up to 4 designers, since it starts before 2026-12-15 18:00 UTC)

Fields already used include, from round DG: computational mechanics; homeostatic plasticity and metaplasticity; motor synergies and the uncontrolled manifold. Round DH used no new field. Three of the four slots below start from fields with no hit in the "Fields used so far" list or in the op-round record (ripgrep: "tensor network", "matrix product state", "representational drift" and "super exogeneity" return no op-round file).

| Slot | Starts from | What it must do |
|---|---|---|
| **DI1: the join with RIG′ and HM± settled** | deepening: DH1 + DH2–DH4 | RIG′ with (W′), (S) and the latent-κ mode, and its instances. DH3's HM± whole, with the upper side resolved as (a) or (b) of DH3 S1. SA″ per regime (DH1 S4). DH2's z as the only fed coordinate, with KEEP priced by the realised causal LLR (DH2 S1). DH4's kernel decomposition of the private face. Final count; nothing new |
| **DI2: new field, tensor networks and matrix product states** | **new** | Her need-free process as an MPS/MPO (the input–output form of an OOM). Bond dimension as K14's richness against attention's KV cache and an SSM's state. The canonical (gauge-fixed) form as the causal-state quotient's coordinate. SVD truncation error as the need-free price of forgetting, set against KEEP's price. Say what is new against CF1 (PSRs) and DG2/DH2 (computational mechanics) |
| **DI3: new field, representational drift and readout invariance** | **new** (systems neuroscience of drifting codes; continual learning's standard operations, EWC, SI and replay, as the baseline) | What stays fixed while her presentation drifts under HM±'s nonzero steps: a readout-invariant subspace, and the drift that SA″'s stationary spread implies. How DH2's z, as a presentation-invariant coordinate, keeps the store's keys valid under drift. Typed against `mourn.drains` and ϑ_N, none decided |
| **DI4: new viewpoint, econometric exogeneity and structural invariance** | **new** (Haavelmo's autonomy; Engle–Hendry–Richard's super exogeneity; invariance tests under regime change) | Every need-free claim of the line as a super-exogeneity statement: which conditional parameters are invariant under which interventions on which marginal. The field's parameter-constancy tests become reads segmented by need-free change points, never by μ. What this adds to RIG′ (testability) and what it cannot do (no test reads need) |

**Strongest operations this round:** DH2's morph coordinate and store keep rule, and DH3's HM± with tempo per cell, with DH1 as host.

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 8. Sources

**Read in the record this session (ripgrep over research/):**
- CF1 (predictive-state representations; its source list includes Rosencrantz, Gordon and Thrun 2004 and Bowling et al. 2006);
- CQ5 (Engle–Hendry–Richard weak exogeneity; White 1982);
- CR5 (Jeffrey rigidity, via DH1 and DH4);
- critic-CCDG1.md.

**Prior reading, not re-checked:**
- Engle, Hendry and Richard 1983 (weak and super exogeneity);
- Haavelmo 1944 (autonomy);
- White 1982 (the A and B matrices);
- Kramer 1998 (causal conditioning);
- Kushner and Yin 2003;
- Freidlin and Wentzell;
- Rubin 1976 (ignorability);
- Hill 1973 (effective numbers);
- Bienenstock, Cooper and Munro 1982.

No web source was fetched, no dataset or code was downloaded, and no experiment was run.
