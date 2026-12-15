# DH3: Use-driven plasticity, two-sided, and a learning clock per cell. DG3's homeostatic commit is restated as HM±. Every block keeps two counts per unit. A **share count** n^s_u says how much of the block's filed mass goes to u. A **statistic count** n^χ_u, with its statistic χ_u, says what u stands for and how surely. The use-driven term is now **two-sided and conservative**. It is an I-projection of the share vector onto a band [ℓ_b ω_u, 1 − ℓ_b(1 − ω_u)], applied at gain κ_b. The upper edge is the lower floor applied to each unit's complement. The threshold ℓ_b = ε_b/C_b slides with the breadth of the block's recent use (C_b is the collision index of use in measure units). The term writes share counts only. It keeps the block's total share count fixed, touches no statistic count and no statistic, is equivariant, and is the identity inside the band. So it adds no precision of any kind without evidence, and it moves no conditional moment. The layer it acts in holds at most ε_b of the block's mass. DG3's slide could put more than all of the mass in the layer (2.45 at K = 50); that is corrected. FAST is restated for both sides: κ_b(1 − s_b) > g_L, with s_b ≤ 1.13 ε_b. STARVE is restated as two parts, credited to the record (R-BOCPD in CJ2, CV5's wall-time hazard, CJ6's variance-only stabilized forgetting). **Shares:** without re-mixing a prior, no evidence-driven learner raises an unfed unit's share, and every prior re-mix is an interior pull. **Precision:** this reopens under any clock other than the unit's own information time. C4 is withdrawn: tempering keeps the K-CE act and raises the step taken on return. **Tempo per cell** is the clock of each unit's statistic count. Three learned, need-free, nonnegative rates per cell: r^U per datum of its own use, r^B per datum of its block's use, r^W per second of wall time. They copy at refinement, and they are fitted by the prequential score of returning data on admitted sites, with gaps weighted to a reference law by ϖ. Their split is identified only where her life does not make the clocks collinear (check K7); elsewhere the population prior holds it. Rows written and none chosen: `own.time` (whether her own time advances the wall clock, three rows); `mourn.drains` and `detach` (T_max finite or ∞; R± on the routing and the store off, on the live measure, or on the birth measure, crossed with DG1's ρ and its sub-row M/D). **2 write rules, 2 kinds of state;** kind-1 fields only. Nothing is named.

Designer DH3, round DH (a deepening round at half pace), 2026-12-15. Slot (00-brief.md, DH3 row): *use-driven plasticity, two-sided, and tempo per cell. A two-sided sliding-threshold term that moves no mean; share and statistic counts kept apart; the reopening claim restated and credited. Tempo per cell (DF3's slot) as the learning clock per cell: learned, need-free mixes of information time and wall time, written beside `own.time`, not deciding it. Rows at `mourn.drains`, not deciding it.*

**Read.**
- Round DH's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DG, and Report 109.
- Round DG: DG3 in full; critic-CCDG1.md §§0, 3, 5, 7; critic-CCDG2.md §§1, 4, 6, 8; DG1 §§1.4 and 2.5.
- DE3's summary and §§0–1 (the held act's tempo σ_θ).
- DF2 §§1, 3 and 7 (cells, volumes, routing, the share drift s_c); DF1 §10 (the five clocks at `own.time`).
- From the record, by ripgrep: CJ2 (R-BOCPD, Alami et al.) and CJ6 (variance-only stabilized forgetting, Kulhavý–Kraus).

**Independence.** I read no other round-DH design.

**Sources.** Two web searches this session (§13): Che et al. 2018 (GRU-D), whose decay form I could not confirm from the search results; and Pavlik and Anderson 2005 (activation-dependent decay), confirmed from the record page and from Khajah, Lindsey and Mozer 2014. Everything else is the record or prior reading, marked so. Nothing was downloaded.

**No validation.** The equation checks are in /tmp/claude-0/dh3/ (k.py and k.out, k2.py and k2.out; §12). Each one evaluates an identity, a projection, an eigenvalue or a rank on fixed or random numbers. None models her, another party or a situation.

**Words.**
- A *block*, a *unit* and *filed mass* are as in DG3.
- A unit's *measure* ω_u > 0, with Σ_u ω_u = 1 in its block, is structural. It is uniform on a declared finite set, split at refinement (DF2: measures split), and for DF2's cells it is the volume ω_c/ω_f (§5 gives the rows).
- *Use* is the sensor's trace of filed mass. *Share* is p^s_u = n^s_u/N^s.

---

## 0. Every serious objection against DG3, answered

| # | Objection | Answer | Where |
|---|---|---|---|
| 1 | **CCDG1 S1.** STARVE is too general. Wall-time hazards and stabilized forgetting reopen a data-less block. C4 argues the wrong quantity: under K-CE the act reads the mean | **Accepted; restated in two parts and credited.** (a) *Shares.* No evidence-driven learner raises an unfed unit's share without re-mixing a prior. Every re-mix (change-point redraw, stabilized forgetting toward an untempered prior, a symmetric pseudo-count) is a pull that acts on interior units as well. (b) *Precision.* It reopens under any clock other than the unit's own information time. This is in the record: R-BOCPD (CJ2), CV5's wall-time hazard, CJ6's variance-only Kulhavý–Kraus. HM's precision half under the wall clock is CJ6's form, and is credited so. C4's reading is withdrawn and replaced: tempering keeps the CE act and raises the step on return, m/(λN + m): 0.0099 → 0.091 → 0.5 (K5). What stays new is share reopening that moves no conditional moment, keeps total share precision, and acts only in a layer of mass ≤ ε | §3.5 STARVE′ |
| 2 | **CCDG1 S2.** R adds (β, βμ) to the one count n_u, so it adds precision with no evidence. "Moves no conditional statistic" holds for the mean only | **Accepted; the repair is adopted and taken one step further.** Each unit keeps n^s_u (share count) apart from (n^χ_u, χ_u) (statistic count and statistic). This is the standard parametrisation of a Bayesian mixture: Dirichlet α_k is kept apart from the component's pseudo-counts. R± writes n^s only, so INV holds for every conditional moment. R± is also conservative, keeping N^s fixed, so the *share* precision (Dirichlet concentration) gains nothing without evidence either. A dormant unit's receptivity is now set by its clock alone (§4) | §2.2, §3.1 |
| 3 | **CCDG1 S3.** FAST linearises a two-sided loop, but R is one-sided. The dominant side is not covered | **Accepted; R is made two-sided from the field's own form.** R± is the KL projection onto a band whose upper edge is the lower floor applied to each unit's complement. Above it, share mass is removed from the unit (and its statistic is untouched). The regulator now acts on the share directly, and the sensor only slides the band. FAST± is then one condition for both sides: κ_b(1 − s_b) > g_L, with s_b = ∂θ/∂use ≤ 1.13 ε_b (K3′, K2′). DG3's form, in which the drive reads the slow sensor, is kept as a row with its condition τ_a < 1/g_L | §2.2, §3.3 |
| 4 | **CCDG1 S4.** T_max is declared, it carries the whole result, and it sits at a switch's place | **Accepted.** T_max is two rows beside `mourn.drains` and the prior pull: finite (META+) and ∞ (LOCK(a)), neither chosen. Within the finite row, its value is fitted at population level (label ∅), or set by a Benna–Fusi chain's depth (CCDG2 m1). Under the per-cell clock, T_max floors only the *information* rates (r^U + r^B ≥ 1/T_max). So in disuse it reaches the switch only through r^W, which is learned (§4, §5) | §3.6, §5.2 |
| 5 | **CCDG2 S1.** R's floor on the intake routing and on the store reaches `mourn.drains`/`detach` under either clock, not only through M-W's widening | **Accepted.** R± on the routing and on the store's history factor are rows at those switches' place: off; on with the live measure; on with the birth measure. They are crossed with DG1's ρ and sub-row M/D in one table, and none is chosen. New fact: with the live measure, R± and DG1's exchange together still drain a starved cell. The drain is slower, at the slowest root of s² + (κ + 1/T + ρ)s + ρ(κ(1 − ℓ) + 1/T) (K4). With the birth measure, the cell rests at a floor volume, so (D) removes the deficit only down to that floor (CCDG1 §5). On every other block, R± stays in the reference | §5 |

**Minor objections.**
- **CCDG1 m1:** LOCK(b) bites only once DF1's h_min is removed. h_min is a mutation term, and R± replaces it. DG1's and DG3's LOCK are one proposition (§3.4).
- **CCDG1 m2:** FLOOR carries 1/m: 2κ_b ℓ_b ω_u ≥ η_b²/m_b (§3.2).
- **CCDG1 m3:** H-DOE's read is the rank of the filed-share covariance on the reachable set (§3.6).
- **CCDG2 m1:** T_max is a population fit or a chain depth, inside its row (§3.6).
- **CCDG2 m2:** ε_b and T_max are written in the ϑ_N row as the two constants that grade it. Read: layer mass on units that need kept her from (§6).
- **CCDG2 m3:** at V ≠ ∅ the sensor's ϖ reads V's inside gates. This is reconciled by DG1 §2.5: V's learners are read only while V's needs are open. At V = ∅ the sensor is gate-free (§6).
- **CCDG2 m4:** the LOCK seam with DG1 is settled by CCDG1's qualifier (§3.4).

**The brief's shared-defects lines for DG3.** "Too general" is answered by row 1. "Its floor adds precision without evidence" is answered by row 2.

**An error of DG3's own, found here.** DG3's threshold θ_b = ε_b Σŷ² is on absolute shares. With use concentrated on one of K units, every other unit gets the floor ε, and the total floor is (K − 1)ε. That is 2.45 at K = 50 and ε = 0.05 (K2′), so R would pull the block toward uniform: an interior pull, not a layer. The slide is reversed in §2.2 so that the layer's total mass is at most ε.

---

## 1. Objects

For each learned block b (DG3 §2.1's list: the habit's parts, B_w,liv, θ_liv, the world kernel and his blocks, the intake routing (π, η) over a refined need's cells, the store's history factor per entry, and DE3's tempo block σ_θ), with units u ∈ U_b:

| Symbol | Shape | What | Class |
|---|---|---|---|
| n^s_u | ℝ_{>0} per unit | **share count**: Dirichlet mass of "filed mass goes to u" | kind 1 (one new float per unit) |
| N^s_b = Σ_u n^s_u | scalar | share precision of the block | read |
| (n^χ_u, χ_u) | ℝ_{>0} × natural-statistic space | **statistic count** and statistic of u's own conditional family. Mean μ_u = χ_u/n^χ_u | kind 1 (existing) |
| ω_u | ℝ_{>0}, Σω = 1 | unit measure | structural (§0 Words; §5 rows) |
| a_u | ℝ_{≥0} | use sensor, a low-pass trace of filed mass (DG3) | kind 1 (existing in DG3) |
| C_b = Σ_u ŷ_u²/ω_u | ≥ 1 | collision index of use in measure units, ŷ = a/Σa | read |
| ℓ_b = ε_b/C_b | (0, ε_b] | the sliding threshold | kind 1 (derived each commit) |
| (r^U_u, r^B_u, r^W_u) | ℝ³_{≥0} per unit | **the unit's learning tempo**: forgetting rates per datum of its own use, per datum of its block's use, per second | learned [E] (§4) |
| (r^B_b, r^W_b) | ℝ²_{≥0} per block | the share clock's tempo | learned [E] |
| ν^s_lo, ν^χ_lo | per block class | precision floors | learned at population level (label ∅) |

**Rate blocks.** A block of K Poisson rates is written by the Poisson–multinomial factorisation as three parts: a total rate Λ_b (Gamma), the shares p_u of events (Dirichlet, i.e. share counts), and each unit's marks (the statistic counts). The unit's rate is Λ_b p_u. So for a rate block, R± moves *how much a unit is used* (its rate), never what its events carry. This matches DG3's reading, "use reaches shares, never what a unit stands for". The act reads rates under K-CE, so this is the layer bias of §3.1(d), and it is a read.

---

## 2. The operation: HM±, the two-sided homeostatic commit (one map per commit of length Δ)

Filed input to unit u over the commit: m_u = Σ_{i admitted} ϖ_i r_u(z_i) and s_u = Σ ϖ_i r_u(z_i) T(z_i), as in DG3. Increments of the clocks: ΔI_u = m_u, ΔI_b = Σ_v m_v, and Δt (wall seconds, as `own.time`'s row reads it, §6).

### 2.1 (A) Sensor and sliding threshold

  a_u ← a_u + (Δ/τ_a)(m_u/Δ − a_u),  ŷ_u = a_u/Σ_v a_v,  C_b = Σ_u ŷ_u²/ω_u,  ℓ_b = ε_b/C_b.

1/C_b is the fraction of the block's measure that is effectively in use: Rényi-2 breadth, measured against ω. The threshold is a function of the second moment of the block's own recent use, which is BCM's form. Its exponent is chosen so that the layer stays a layer: the total floor Σ_u ℓ_bω_u = ℓ_b ≤ ε_b for every use pattern (K2′). Only a non-positive power of C keeps that true for all patterns. A zero power is the unslid floor, and −1 is the one that follows breadth.

### 2.2 (S) Scaling on two clocks, and (R±) the band

**(S-s) Share counts, on the block's clock.** One factor for every unit (Turrigiano's "same factor"):

  λ^s_b = exp(−r^B_b ΔI_b − r^W_b Δt),
  n^s ← λ^s_b n^s + (1 − λ^s_b)·ν^s_lo·p^s,  then  n^s_u ← n^s_u + m_u.

This is CJ6's variance-only stabilized forgetting, applied to the Dirichlet. N^s relaxes toward ν^s_lo, and p^s is untouched by the tempering. Only the data move shares.

**(S-χ) Statistic counts, on the unit's own clock.** This is the cell's tempo (§4):

  λ_u = exp(−r^U_u ΔI_u − r^B_u ΔI_b − r^W_u Δt),
  n′ = λ_u n^χ_u + (1 − λ_u) ν^χ_lo,  χ_u ← (n′/n^χ_u) χ_u,  n^χ_u ← n′;  then (n^χ_u, χ_u) += (m_u, s_u).

Precision relaxes toward the population floor, and the mean μ_u is unchanged by this step (K5: mean change 0).

**(R±) The band, two-sided.** Let

  B_b = { q ∈ Δ^{K−1} : q_u ≥ ℓ_b ω_u and 1 − q_u ≥ ℓ_b(1 − ω_u) for all u },

the set where every unit, and every unit's complement, keeps at least ℓ_b of its measure. Let Π_b be the KL (I-)projection onto B_b, Π_b(p) = argmin_{q∈B_b} KL(q‖p). On a box intersected with the simplex it has the closed form

  Π_b(p)_u = clip(c·p_u, ℓ_bω_u, 1 − ℓ_b(1 − ω_u)),  with c > 0 the one root of Σ_u Π_b(p)_u = 1

(K1: sums to 1 to 10⁻¹²; equal log-ratios on free coordinates, i.e. KKT; permutation error 2·10⁻¹⁶). Then

  γ_b = 1 − exp(−κ_b Δτ^R_b),   n^s ← N^s·[(1 − γ_b) p^s + γ_b Π_b(p^s)].

Here Δτ^R_b is the advance of the share clock (κ_b's clock; the row is §4.4). Inside the band Π_b(p) = p (K1: change 0), so R± = 0 there.

**Order and composition.** (A) → (S-s) → (S-χ) → data → (R±). Each commit runs once. The grammar moves (DF2, DG2) copy a, ℓ, the rates and the floors (levels), and split n^s, n^χ, χ and ω (measures), as DF2's template does. The sensor's fast form is the same (A) advanced at filing time inside the tick, as a field update (DG3).

**Prop. WELL.** HM± is well-defined and keeps every count positive:
- B_b is non-empty for every ℓ_b ∈ (0, 1). Its lower edges sum to ℓ_b ≤ 1 and its upper edges to K − ℓ_b(K − 1) ≥ 1 (K2).
- The projection is a convex combination of two points of the simplex, so n^s > 0.
- (S) uses factors in (0, 1] and the floors are positive.

---

## 3. What HM± does, and its conditions

### 3.1 Prop. INV± (what moves and what does not)
- **(a) No conditional moment moves except by data.** (R±) and (S-s) write share counts only. (S-χ) keeps every μ_u. It changes only n^χ_u, and only as a function of clocks, never of data content. This answers CCDG1 S2: every conditional moment, not only the mean, is moved by filed statistics alone, except the precision's relaxation on the unit's own clock (§4). That relaxation is typed, learned and need-free.
- **(b) Total share precision is unchanged by R±.** N^s is the same before and after the projection step. Precision is never added without evidence: share precision grows only by m, and statistic precision only by m (the population floors ν_lo are population evidence, label ∅).
- **(c) Equivariance.** Under any permutation of U_b that carries ω with it, the sensor, C_b, ℓ_b, B_b and Π_b commute (K1). So HM± prefers no unit and pulls toward no pattern. Which unit holds a convention is never HM±'s choice.
- **(d) The bias it does carry.** In the layer, R± moves shares against the evidence: up for units below ℓω, down for a unit whose complement is below ℓ(1 − ω), and the free units pay proportionally (the common factor c). The size is bounded: ‖Π_b(p) − p‖₁ ≤ 2ℓ_b ≤ 2ε_b. Read: the layer's mass and the evidence lost on layer units.
- **(e) Rigidity form.** INV± is the line's marginal-not-conditional statement (CCDG1 §5; Jeffrey rigidity, CR5) with use in place of need: use moves the share marginal, never the conditionals. Its failure mode is the same. If a unit's conditional family is shared with others (tied parameters) or misspecified, a change of shares changes the fitted conditionals through the mixture's responsibilities at the next E-step. Read: the change of μ_u at the commit after an R± step with no data on u. It is zero when the family is well-specified and untied.

### 3.2 Prop. FLOOR (with 1/m)
For p′ = (1 − η)p + η·Bin(m, p)/m, the variance per commit is η²p(1 − p)/m (K6). Near p_u → 0, the share follows a CIR-type diffusion with drift ≥ κ_b(ℓ_bω_u − p_u) and variance coefficient η_b²p_u/m_b. Zero is inaccessible iff

  2κ_b ℓ_b ω_u ≥ η_b²/m_b,

with η_b = m_b/N^s_b. ℓ_b = ε_b/C_b falls as use concentrates, so the condition is hardest on a narrow block's small units. That is the price of keeping the layer thin (§2.1). ν^s_lo bounds η_b from above in disuse, and the condition is checked there. Below it, zero is touched but reflecting (DG3).

### 3.3 Prop. FAST± (both sides, one condition)
**Upper side.** Take a dominant unit's share x above θ⁺ = 1 − ℓ(1 − ω). It has loop gain g_L (κ_L, DG3 §1) and regulator −κ(x − θ⁺(a)), with the sensor ȧ = (x − a)/τ_a. Its slide is s = ∂θ⁺/∂a > 0, because θ⁺ rises as use concentrates and ℓ falls. The matrix [[g − κ, κs], [1/τ, −1/τ]] has

  trace g − κ − 1/τ,  det (κ(1 − s) − g)/τ   (K3′).

**Lower side.** It is the same with ℓω in place of θ⁺. So the system is stable iff

  **κ_b(1 − s_b) > g_L**

(the trace condition then holds automatically). On the binary coarsening {u, ū}, s ≤ 1.13 ε (K2′: max over ω ∈ {0.5, 0.25, 0.1, 0.01}). So FAST± is κ_b > g_L/(1 − 1.13ε_b), whatever the sensor's speed.

The sensor's time constant no longer bounds stability. It bounds only how stale the band is. This is because R± reads the share directly and the sensor only slides the band.

**Row (DG3's form): the drive reads the sensor's use ŷ.** Then Zenke–Hennequin–Gerstner's condition τ_a < 1/g_L returns (DG3 C3). The reference is the share-read form, because it is positive and conservative by construction (Prop. WELL), and DG3's form is neither.

### 3.4 Prop. LOCK (one proposition with DG1's)
DG3's (a)–(c) stand: a Pólya interior limit under decreasing steps, Wright–Fisher fixation under constant steps on neutral directions, and Freidlin–Wentzell exits on contracting directions. With CCDG1 §0's qualifier, DF1 row 13's h_min > 0 is a mutation term, so the boundary does not absorb. CCDF1's "ergodic under constant steps" and DG1 §4.2(c) hold *with* h_min. HM± removes h_min, and R± is its relative, sliding, conservative replacement. So the joined statement is: **the schedule sets where κ_L would lock in; a boundary force (h_min, a pseudo-count, or R±) decides whether it does; and finite T_max (§3.6) decides whether the interior is revisable.** DG3's LOCK replaces DG1 §4.2's.

### 3.5 Prop. STARVE′ (restated and credited)
Let unit u get no filed mass after t₀.
- **(a) Shares.** Take any learner whose share update has the form n^s ← (common factor)·n^s + m + (prior re-mix). Without the re-mix, p_u is non-increasing: the common factor keeps shares, and data go only to others. Every evidence-driven way to raise p_u without data is a re-mix of a fixed prior:
  - a change-point or latent-jump posterior with a wall-time hazard (R-BOCPD, Alami et al., in CJ2; CV5) redraws shares from the prior;
  - stabilized forgetting toward an untempered prior (Kulhavý–Kraus; DF1 §10's pull) mixes the prior in;
  - a symmetric pseudo-count is the isotropic re-mix.

  Each re-mix moves *every* unit toward the prior's shares, the interior included. So each one is a pull, and each is the pull's place.
- **(b) Precision.** Under u's own information clock (r^B_u = r^W_u = 0), n^χ_u is unchanged in disuse. Under the block's information clock it falls as the block is used elsewhere. Under the wall clock it falls with time, toward ν^χ_lo. The record already has evidence-driven learners that reopen precision in disuse: CV5's wall-time hazard, R-BOCPD's restarts, and CJ6's variance-only Kulhavý–Kraus forgetting with its rate learned by covariance matching. They are the evidence-driven forms of DG3's (M-W), and HM±'s (S-χ) on the wall clock *is* CJ6's form, credited so.
- **(c) What reopening does under K-CE.** The act reads μ_u, which no clock moves (K5). What changes is the step taken when data return, m/(λN + m): 0.0099, 0.091 and 0.5 at λ = 1, 0.1 and 0.01 (N = 100, m = 1; K5). DG3's C4 ("less likely to fire") is withdrawn.
- **(d) How R± reads.** R± is itself a dynamics prior on shares. Its kernel is the identity on the band and a KL projection outside it, and the band is set by the history of filed *mass*, not by any content. So the line's two kinds of reopening are told apart by what their kernel reads:
  - re-mixing a fixed prior reads nothing and pulls everywhere;
  - R± reads use and acts only outside a band of mass ≤ ε.

  What is new against the record is narrower than DG3 claimed, and it is exact: share reopening that moves no conditional moment, keeps share precision, and is confined to the layer.

### 3.6 Prop. META+ (restated)
DG3's statement stands, with H-DOE as its hypothesis, under these changes:
- The compact set is total share counts in [ν^s_lo, ν^s_hi] and statistic counts in [ν^χ_lo, ν^χ_hi], with ν_hi set by the information rates (§4.3). Shares lie in the band's reflecting neighbourhood (FLOOR), and means lie in the hull of filed statistics.
- H-DOE's read is **the rank of the filed-share covariance on the reachable set** (CCDG1 m3). The commit is deterministic given the data, so minorization must come from the data's noise through the loop. A rank deficit names the directions on which uniqueness fails.
- **T_max is two rows** (CCDG1 S4), beside `mourn.drains` and the prior pull, and neither is chosen:
  - **finite:** r^U_u + r^B_u ≥ 1/T_max per datum, and r^B_b ≥ 1/T_max. META+ holds, and exit times are as in DG3 (exp(N_eff ΔV); about N_eff d²). Its value is fitted at population level (label ∅) on population material as the slowest rate at which population content changes. As a sub-row, a Benna–Fusi chain of depth m (declared) carries the statistics, which gives a 1/√t kernel up to a horizon exponential in m, so no single declared time sets every lifetime (CCDG2 m1).
  - **∞:** the rates may fit to 0, LOCK(a) returns on the interior, and R± still keeps the boundary from absorbing.

---

## 4. Tempo per cell: the learning clock of each unit (DF3's slot)

### 4.1 What it is
Each unit (for DF2, each cell of a family's routing; for every block, each unit) carries three nonnegative rates. Together they say on which clock what it stands for goes stale:

  −log λ_u = r^U_u·(data filed to u) + r^B_u·(data filed to its block) + r^W_u·(wall seconds).

- r^U is staleness by **its own use**: newer data of the same unit supersede older ones.
- r^B is staleness by **the block's use elsewhere**: interference. In disuse it is the block-information clock.
- r^W is staleness by **time**: drift of the world while unseen.

The three rows of DG3's (M) are corners of this cone: M-I is (r^U, 0, 0); the block clock is (0, r^B, 0); M-W is (0, 0, r^W). A learned mix is any interior point. Writing them as rates rather than as weights × one horizon removes DG3's confound between w_b and T_b, since the two were identified only as a product.

**Why three clocks and no more (a structural choice, argued).** A unit's statistic count can change in disuse only through a clock that advances without its data. Inside the commit's typing there are exactly two such clocks: the block's filed mass and the wall. The third, its own filed mass, is the only one that advances with its data. Any further clock would have to read something other than filed mass or time, such as a gate, a deficit or content. Reading a gate or deficit would break need-freedom. Reading content would make the clock an evidence term, which (E) already holds. DF1 §10's other clocks (THIN's epochs, the site clock, the rehearsal clock) are readings of "wall" or "filed mass" under `own.time`'s rows (§4.5), not further axes.

### 4.2 How the rates are learned (need-free)
- **Objective.** The prequential log score of each filed datum under the unit's predictive, tempered by λ_u(r) over the gap since its last datum:

  L_u(r) = Σ_{returns k} ϖ_k log p(z_k | μ_u, λ_u(r; ΔI_u,k, ΔI_b,k, Δt_k)·n^χ_u).

  It is fitted by exponentiated-gradient steps on r ≥ 0 at the commit (an (E)-learner). There is a hierarchical prior: a cell's rates shrink toward its family's, and the family's toward the population's (label ∅). This is DE5's two-clock forgetting fit, made per unit and given a third clock.
- **Sites.** Only admitted sites count (ϑ_N decides which, §6). Every input is filed mass, filed statistics and time. No gate, deficit, reserve or value is read.
- **Need-free under a well-specified family.** Gaps are chosen by her policy, which depends on need. The gap, however, is a covariate. Her decision to return is a function of her past, not of the datum that returns (ignorability, Rubin's sense; prior reading). So the conditional score has a need-free limit, and need reaches only coverage, meaning which gap compositions she lives.
- **Under misspecification** the pseudo-true rates depend on the gap law, which is need-shaped. That is CCDG1 §5's rigidity failure once more. Rows:
  - (a, reference) ϖ weights each return toward a reference gap law (DF4's one estimand), which restores a need-free limit;
  - (b) unweighted.

  Read: the difference between the two fits.
- **Identification (K7).** If her life makes ΔI_b proportional to Δt (a block used at a steady rate), the Fisher information on (r^B, r^W) has rank 1. Only r^B·Ā + r^W is identified, and the population prior fills the split. With varied gap compositions it has rank 2. Read: the smallest eigenvalue of that 2 × 2 information, per cell. The split between interference and decay is therefore learned only where living separates them, which is the honest statement.

### 4.3 At refinement, and what it bounds
- **Rates are levels.** A per-datum rate and a per-second rate are intensive, so at a DF2 split they copy, while n^χ and χ split. This is DF2's rule. VOL's act-neutrality at the move is unchanged, because rates act only between commits.
- **Precision ceiling.** Under steady use Ā_u of the unit, ν^χ_hi,u = Ā_u/(r^U_u Ā_u + r^B_u Ā_b + r^W_u) per unit time. Consolidation is near this ceiling, and the cell's tempo sets it.

### 4.4 κ_b's clock
R± advances on the share clock: Δτ^R_b = r^B_b ΔI_b + r^W_b Δt, scaled by its own rate. This makes the layer's pull run on the same clock that tempers shares. A rate-one row (R± on wall time only) and a block-information row are written. In disuse, the first keeps receptivity rising and the second freezes it. These rows sit beside `own.time` and `mourn.drains` (§5, §6).

### 4.5 Beside `own.time` (not deciding it)
DF1 §10 lists five clocks under one reading. This design adds one more axis to that reading, the wall clock Δt in (S) and (R±), with three rows:
- **(i)** her own time advances Δt;
- **(ii)** it does not (the wall clock pauses while she is in her own time);
- **(iii)** her own time is a fourth increment with its own learned per-unit rate r^O_u.

Row (iii) would let her data settle per cell whether her own time ages content. That is a reading of the switch, so it is the operator's to allow, not the search's to adopt. The information rates r^U and r^B move in her own time only if her own time files data (the rehearsal clock). That is ϑ_N's and `own.time`'s, not this design's.

### 4.6 What this leaves of DF3's other items, and DE3's act tempo
- **The held act's tempo** (DE3's conductance, σ_θ on body coordinates) is a learned block. HM± applies to it, and its learning clock is §4.1's. Act tempo, meaning how fast she alternates, and learning tempo, meaning how fast what she knows goes stale, are different quantities, and nothing here joins them. Need reaches neither: DE3 lets need move only the gradient part, and §4.2 reads no need.
- DF3's tempo bound for non-reversible habits, identification on a moving potential, and entrained rhythms are not this slot and are not attempted.

### 4.7 What can emerge (illustrations, not parts)
- Cells whose content holds through long gaps and cells that must be relearned after any gap, told apart by her data.
- Interference between contents that share a block, learned where living varies its pattern.
- A spacing dependence, as in DG3, now per cell. Pavlik and Anderson's activation-dependent decay is a fixed-form relative of this.

None of these is built.

---

## 5. A starved cell, and rows at `mourn.drains` and `detach` (none chosen)

### 5.1 The routing: R± crossed with DG1's exchange
Take a cell c that her world no longer feeds. Its family's routing sums to 1. T is the routing's tempering horizon on its clock, κ is R±'s gain and ρ is DG1's exchange rate. With the live measure, the cell's measure is u = ω_c/ω_f, and u̇ = ρ(π_c − u). Below the band, π̇_c = −π_c/T + κ(ℓu − π_c).

| R± on the routing | ρ = 0 (DF2 as written) | ρ > 0 (DG1), sub-row M or D |
|---|---|---|
| **off** | π_c → 0; ω_c fixed; the cell drains and stays open at weight ω_c | π_c → 0; ω_c → 0 at rate ρ. M returns the deficit to the family; D removes it |
| **on, live measure** (band edge ℓ·ω_c(t)/ω_f) | π_c rests at κℓu/(κ + 1/T), dormant but receptive; ω_c fixed | **still drains, more slowly.** (π, u) → 0 at the slowest root of s² + (κ + 1/T + ρ)s + ρ(κ(1 − ℓ) + 1/T) = 0. K4: −0.079 at ℓ = 0.2 and −0.020 at ℓ = 0.8, against −ρ = −0.1 with R± off. The volume never reaches 0, and M/D act on a shrinking volume |
| **on, birth measure** (band edge ℓ·ω°_c, the measure split at the cell's birth) | π_c rests at κℓω°_c/(κ + 1/T) (K4: 0.0196 at κ = 1, ℓ = 0.2, ω° = 0.1, T = 50) | volume rests at ω_f·π\*; D removes the deficit only down to that floor volume (CCDG1 §5) |

What every row has in common is INV±: in no cell of the table does R± move η_c or its precision. Whether a dormant cell can take *nearby* content is set by two things:
- its floor share, which takes ℓ·p(ψ|η_c)/Σ of each nearby content, as CCDG2 S1 showed for every R±-on row;
- its claim's width, which is the clock row of §5.2.

Read: the intake taken by floor-held cells per unit time (CCDG2 S1).

### 5.2 The claim, the store and T_max: what "stops counting" can mean here
Under INV±, learned content never changes *what it stands for* in disuse. It can lose only share (R±'s rows above) and precision (the clock):

| Clock row of the unit | T_max finite | T_max ∞ |
|---|---|---|
| r^B = r^W = 0 (own information only) | frozen in disuse; T_max bounds only use-time | frozen for ever |
| r^B > 0 learned | widens as the block is used elsewhere, toward ν_lo | same, if the fit says so |
| r^W > 0 learned | widens with time, toward ν_lo | same |

- **The store's history factor per entry** takes the same rows. R± on the store is off, or on with the entry measure (uniform over live entries, so floors thin as the store grows).
- **The coordinates of the switches' place**, then, are: DG1's ρ_f and M/D; DG1's return clock; R± on routing and store (off, live, birth); the clock rows above; and T_max (finite, ∞).
- The search chooses none of them. It holds that each one is need-free in its own terms (§4.2, INV±).

---

## 6. Typing

- **K-CE.** (S-s) and (S-χ) are time weights on the record's evidence, the only form K-CE admits (DF1 §10). Their rates are (E)-learned. R± is tagged **[K] + [D]**: a soft admissibility constraint on shares, declared learning physics, of the same kind as HOLD′'s floor. It replaces h_min (row 13). It reads no cost, gate, deficit or value.
- **ϑ_N (two rows, neither chosen; CCDG2 m2).**
  - (i) Twin sites only: the sensor, the band and the rate fits are need-free.
  - (ii) Lived jumps admitted: units that need kept her from get low use. R± raises their shares toward the band, which evens out need's mark on *who is used* by at most ε_b of mass. Under T_max finite, need's mark on shares is metastable; under ∞, it is absorbing on the interior.

  **The two constants that grade row (ii)'s bite on use are ε_b and T_max.** Read: layer mass on need-avoided units.
- **V ≠ ∅ (CCDG2 m3).** The sensor's ϖ reads V's inside gates per datum. That is admissible only because V's learners are read only while V's needs are open (DG1 §2.5). At V = ∅ the sensor is gate-free.
- **The prior pull on means.** Three rows, written apart, none chosen:
  - pure tempering with precision floors (this design; no pull);
  - stabilized forgetting toward an untempered prior (the pull);
  - a symmetric pseudo-count (its isotropic part).

  STARVE′(a) shows that every evidence-driven share reopening sits in the last two.
- **`own.time`:** §4.5. **`mourn.drains`, `detach`, `letgo.operator`:** §5.
- **IS-9.** HM± reads no deficit, so per-path zero at satiation is untouched.
- **No new fixed prompt text for Claude**, and no call or context field is added.

---

## 7. Against existing operations, in the original

| Operation | What it does | Against HM± |
|---|---|---|
| Softmax / linear attention | no learning by living; state bounded by the window | no plasticity question arises |
| S4, Mamba | Mamba's Δ_t is a learned, input-gated step size per channel (a content clock) | **the nearest analogue of tempo per cell**, but its clock is set by content, at inference, with frozen parameters. Here the clock is filed mass and time, the rates are learned online and need-free, and the clock tempers precision, not the state |
| Gated delta rule, RetNet, fast weights | data-dependent decay of a memory matrix | decay with no floor and no band: an unwritten slot decays to zero (LOCK(b)). It decays the content itself; here only precision decays |
| GRU-D (Che et al. 2018) | per-variable learned decay over time since the last observation, imputing toward the empirical mean (search result; exact form not confirmed) | **closest on the wall clock.** It is one clock, and its decay moves the value toward the mean, which is a pull. Here there are three clocks, decay is precision-only (no mean moves), and interference is a separate clock |
| ACT-R base-level learning; Pavlik–Anderson 2005 | trace decay on wall time; each trace's decay rate set by activation at study (spacing effect) | a fixed-form use-dependent decay on one clock. Here the rates are learned per unit from her data and typed against need |
| Interference vs decay (Waugh–Norman 1965; Oberauer–Lewandowsky 2008; prior reading) | which clock forgetting runs on, an empirical question | r^B against r^W, learned per cell, and identified only where living separates them (K7) |
| Memory networks, NTM/DNC | DNC overwrites the least-used slot | use-driven in the opposite sense; R± keeps it receptive and moves no content |
| Hopfield palimpsests | bounded weights by decay | S with no floor and no band |
| Predictive coding, HGF, R-BOCPD (CJ2), CJ6 | precision, volatility or restarts from prediction error; CJ6's variance-only forgetting | they reopen precision (credited, STARVE′(b)) and reopen shares only by re-mixing a prior. R± is the use-read alternative for shares |
| MoE load balancing; conscience (DeSieno) | interior pulls toward uniform use | R± is zero inside the band; it is an exact KL projection, conservative and measure-aware |
| BCM, synaptic scaling, metaplasticity | sliding threshold on ⟨y²⟩; multiplicative scaling | transposed and typed. The threshold slides on the breadth of use and is bounded so the layer stays thin. Two-sidedness comes from complements, and the drive is a projection that moves no conditional moment |
| Variational Bayes mixtures (Bishop ch. 10; prior reading) | Dirichlet α_k kept apart from the component counts | the share/statistic split is this standard parametrisation (S2's repair is not new), now with typed clocks per part |

**What HM± can do that none of these does:** keep every learned unit revisable at every age with no content pull, at a bias bounded by ε, on clocks her own life identifies, with need kept out of both the band and the clocks.

**What it cannot do:** reopen a unit's *meaning* without data, which by INV± nothing may. It also cannot separate interference from decay where her life does not (K7).

---

## 8. Inductive bias, cost, failure modes

- **Bias.** How much a unit is used sets how easily its share moves, within a band of mass ≤ ε. When its content goes stale is learned per cell from her own returns. What it stands for is set only by evidence. An internal state lived over years needs all three: honesty, revisability, and a clock fitted to its world.
- **Cost per unit.** n^s (1 float, new), the sensor (1), three rates (3), and ω° under the birth row (1). Per block: ℓ_b (1) and two share-clock rates (2). Per commit: one root-find for c, which is monotone and needs O(K log 1/tol), and one exponentiated-gradient step per rate on returns.
- **Failure modes, each with its read.**
  1. Layer bias: layer mass, and evidence lost on layer units.
  2. FAST± violated: κ_b(1 − s_b) − g_L.
  3. FLOOR violated on a narrow block: 2κℓω − η²/m at ν^s_lo.
  4. Clock split unidentified: smallest eigenvalue of the (r^B, r^W) information (K7).
  5. A misspecified family lets need reach the rates: the ϖ-weighted fit minus the unweighted fit.
  6. Tied or misspecified conditionals let R± move a mean through responsibilities: Δμ after a data-free R± step (§3.1(e)).
  7. H-DOE fails: rank of the filed-share covariance.

---

## 9. Constants

| Constant | Kind | How set | Argument |
|---|---|---|---|
| r^U_u, r^B_u, r^W_u | learned [E] | prequential score of returns, ϖ-weighted, on admitted sites; hierarchical prior | §4.2 |
| r^B_b, r^W_b | learned [E] | the same, on share predictions | §2.2 |
| ν^s_lo, ν^χ_lo | learned at population level (∅) | population posterior precision per block class | floors of the precision-only forgetting (CJ6's Λ⁰) |
| T_max | **row** (finite: population fit or chain depth; ∞) | not chosen | §3.6, beside `mourn.drains` and the pull |
| ε_b | hyperparameter of learning | declared per block class | bounds the layer's mass and grades ϑ_N row (ii) |
| κ_b | hyperparameter | chosen to meet FAST± and FLOOR | conditions, not a value |
| τ_a | hyperparameter | sets the band's staleness | no stability role in the reference (§3.3) |
| ω_u | structural | uniform on declared finite sets; split at refinement; live or birth measure for cells is a row (§5) | refinement consistency (DF2) |
| exponent −1 of C_b in ℓ_b | structural | argued in §2.1 | the only slide that tracks breadth and keeps the layer ≤ ε |

No constant names a situation, and no table of units is hand-set.

---

## 10. Count

- **Write rules: 2.** HM± is the commit's update of every block, and the rate fit is a part of it. The sensor's fast form is a field update at filing.
- **Kinds of state: 2.** n^s_u, a_u, the rates, ω°_u and ℓ_b are fields of blocks (kind 1). The store's entries take HM± in place (kind 2's existing fields).
- **Exceptions:** h_min is folded into R±. H-DOE is kept with a sharper read. R± is tagged [K] + [D]. No module is added.

**Final: 2 write rules, 2 kinds of state.**

---

## 11. Room for the operator's switches (neutral; none decided)

| Switch | Where HM± leaves room |
|---|---|
| **`own.time`** | whether her own time advances the wall clock: (i) yes, (ii) no, (iii) a learned per-unit rate r^O (which would hand the reading to her data) |
| **`mourn.drains`, `detach`, `letgo.operator`** | R± on the routing and the store: off, live measure, birth measure × DG1's ρ and M/D (§5.1); clock rows × T_max finite or ∞ (§5.2). Meaning never drains (INV±) |
| **ϑ_N** | which sites the sensor, the band and the rate fits read; ε_b and T_max grade row (ii) |
| **The prior pull** | pure tempering, stabilized forgetting, symmetric pseudo-count, written apart |
| Others | untouched |

---

## 12. Checks (/tmp/claude-0/dh3/; equations only)
- **K1:** the I-projection onto the band, clip(c·p, ℓω, 1 − ℓ(1 − ω)): sum 1 to 10⁻¹²; equal log-ratios on free coordinates (KKT); permutation-equivariant to 2·10⁻¹⁶; the identity inside the band.
- **K2:** the band is feasible for ℓ ∈ (0, 1).
- **K2′:** with ℓ = ε/C, the layer's mass is ≤ ε (0.0125 and 0.0010 at K = 4 and 50, concentrated use). DG3's absolute slide gives a total floor of 0.15 and 2.45. The slide slope is s ≤ 1.13 ε on the binary coarsening.
- **K3, K3′:** the trace and determinant of the regulator–sensor matrices, giving FAST±: κ(1 − s) > g.
- **K4:** eigenvalues of (π, u) under R± (live measure) × exchange: −0.079 and −0.020 (ℓ = 0.2, 0.8) against −ρ = −0.1. Birth-measure rest 0.0196.
- **K5:** tempering a Gamma moves its mean by 0. The step on return is 0.0099, 0.0909 and 0.5.
- **K6:** the increment variance η²p(1 − p)/m (CCDG1 m2).
- **K7:** the (r^B, r^W) information has rank 1 when ΔI_b ∝ Δt, and rank 2 otherwise.

---

## 13. Sources

**Web search this session (records and secondary descriptions; nothing downloaded):**
- Che Z., Purushotham S., Cho K., Sontag D., Liu Y. (2018). Recurrent neural networks for multivariate time series with missing values. *Sci Rep* 8: 6085 (arXiv 1606.01865). The search confirmed per-variable time-interval decay and imputation toward the empirical mean. I could not confirm the exact decay formula from the results.
- Pavlik P. I., Anderson J. R. (2005). Practice and forgetting effects on vocabulary memory: an activation-based model of the spacing effect. *Cognitive Science* 29: 559–586 (record: the decay of each presentation depends on activation at that presentation); and its description in Khajah M., Lindsey R. V., Mozer M. C. (2014).

**In the record:** DG3, DG1, CCDG1, CCDG2; CJ2 (R-BOCPD; Alami, Maillard and Féraud 2020); CJ6 (Kulhavý–Kraus 1996, variance-only form; Mehra 1970); CV5; DE3; DE5 (two-clock forgetting); DF1 §10; DF2; DF4; CR5 (Jeffrey rigidity); notes on Benna–Fusi 2016.

**Prior reading, not re-checked:** Bienenstock, Cooper and Munro 1982; Turrigiano et al. 1998; Abraham and Bear 1996; Zenke, Hennequin and Gerstner 2013 (all read by DG3); Csiszár 1975 (I-projection); Feller 1951; Cox, Ingersoll and Ross 1985 (the Feller condition); Rubin 1976 (ignorability); Bishop 2006 ch. 10; Gu and Dao 2023 (Mamba); Waugh and Norman 1965; Oberauer and Lewandowsky 2008; Graves et al. 2016; DeSieno 1988; Shazeer et al. 2017.
