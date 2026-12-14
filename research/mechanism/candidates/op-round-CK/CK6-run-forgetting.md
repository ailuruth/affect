# CK6: Forgetting proved for the run. The smoothed interaction bounded by a cross-ratio recursion (no conjecture); joint forgetting, projection error and structural commits as one error-propagation inequality for the operation actually executed

Designer CK6, round CK (deepening; full pace), 2026-12-14. Slot (00-brief.md, CK6 row): *CJ6's Theorem F with a provable bound on the smoothed interaction (not only at filter time), joined with the projection error and the structural commits, for the operation actually executed; Rebeschini–van Handel and the M-matrix literature cited and claims narrowed; what is forgotten, what is held, and how fast.* Parents: CJ6 (in full), CJ1 (J1, J4, J7, §3.7), CJ2 (§3.5, Props 2, 4, 8). Critiques answered: CCJ1 (§2 X1, X3, X5, X6; §8 S1, m1–m4; §4 m1), CCJ2 (§7 S1, S2, m1–m3), CCJ3 (§7 S1, S2, m1–m3).

**Read in the original this session.** Rebeschini and van Handel, *Can local particle filters beat the curse of dimensionality?*, Ann. Appl. Probab. 25(5):2809–2866, 2015 (arXiv 1301.6585v2, text of Theorem 2.1 and §2.3.1; fetched to my scratch folder only). Araki 1975: bibliographic record and abstract-level summary only. Everything else is prior reading, marked as such in §16.

**No validation was run.** No behaviour was simulated; no partner, gate or benchmark. Five short checks of inequalities (two-head and random-matrix cases, §14) were run in /tmp/claude-0/ck6/. They test that the stated inequalities hold and how loose they are. They are not evidence about anything she would do.

**Nothing is named.** Every object is a head, an item, a block, a coordinate group, a row, a site or a matrix. Illustrations are marked and are not parts.

**Notation.** CJ6's emission Gram 𝔊 is renamed **𝔈** (CCJ3 m3), so 𝔊 stays with the curvature of the gated need (CJ1, CJ3).

---

## 0. The part in one paragraph

Forgetting is stored in one place, the predict half of the one tick: learned rows and floors, learned law noise, and one **variance-only** relaxation of every learned block (mean held, concentration relaxed toward the prior's, proper in every family; §2). Everything else is a read. This design closes the gap that left CJ6's joint statement conditional. The interaction that Dobrushin's comparison needs inside a tick is the **smoothed** one, and it is bounded here by an exact **cross-ratio lemma** (Lemma X): the mixed log-difference of a bilinear form ⟨α_a, Mβ_b⟩ is at most log(1 + T_αT_β(e^{L(M)} − 1)), where T_α and T_β are total-variation distances between *evidence-tilted* rows. Applied backward through the backward messages, it gives a recursion (Theorem S): the smoothed interaction at t is the emission interaction at t plus the interaction at t + 1, passed back through the product of the two heads' own evidence-paced coefficients. In a dwell it closes to L* = log[(1 − T T′)/(e^{−L^em} − T T′)] ≈ L^em/(1 − T T′). **CJ6's conjecture (O(L^em) per tick) is false in the sticky regime.** The true factor is the joint survival time of a displacement, 1/(1 − T T′), which my checks place at 3–150. With this bound, Theorem F holds unconditionally. At eight heads, its per-head form needs nearly orthogonal emissions (|cos θ| ≲ 0.005–0.1 for the separations of §5.3, not 0.29). Elsewhere the joint statement is carried by the computed blocks, or by a good-set form (Theorem F′) that needs no interaction bound at all. Finally, the run's own errors (CJ1's projection budget corrected over mixtures, the linearisation, the clip, the commits' discarded start mass) are propagated by one vector inequality d_t ≤ G_t d_{t−1} + ι_t (Theorem R). Its forgetting block is Theorem F, its parameter block is the variance-only drift's contraction 1 − I_b/Λ*_b, and its couplings are CH3's Theorem J. The run forgets its own errors exactly when window products of G_t contract. My part adds **no write rule and no kind of state**. The join stays at **2 write rules and 2 kinds of state** (§9).

---

## 0.1 Objection ledger

| Objection | Answer or repair | Where |
|---|---|---|
| **CCJ1 CJ6-S1:** Theorem F needs the smoothed interaction; Lemma C proves only filter time; the eight-head headline rests on a conjecture | **Repaired by proof, and the conjecture corrected.** Lemma X and Theorem S bound the smoothed mixed oscillation exactly, in terms of the emission Gram and own-type coefficients only. The headline is restated from the proved bound (it is far stricter). Theorem F′ adds a good-set form that needs no interaction bound. Both of CCJ1's routes are taken in substance: (ii) concentration enters through the tilted TVs; (iii) blocks, as the computed partition | §3–5 |
| **CCJ2 CJ6-S1:** Rebeschini and van Handel already separate temporal from spatial mixing | **Quoted and narrowed.** AAP 2015 §2.3.1: "One drawback of the assumptions of Theorem 2.1 is that mixing in space and time are treated on the same footing … Such an improvement can be obtained using more refined mathematical tools that make it possible to separate the temporal and spatial ergodicity assumptions [14]." The separation is theirs. What survives is narrower: the time device (evidence-paced, floored, backward-conditioned coefficients, in the sticky regime their Theorem 2.1 excludes, where ε ≤ p_v ≤ ε⁻¹ with ε > ε₀) and the cross-ratio recursion that carries the future into the in-tick interaction | §11 |
| **CCJ2 CJ6-S2:** (M) is the classical M-matrix test for composite systems; explaining away is the factorial HMM's | **Cited:** Araki 1975 (J. Math. Anal. Appl. 52:309–321), Šiljak 1978, Ghahramani and Jordan 1997. The claim is narrowed to computing the interconnection gains from the emission Gram and from the smoothing recursion | §11 |
| **CCJ1 X3 / CCJ3 m2:** one forgetting form for the join; proper limits in every family | **Variance-only relaxation, written for every conjugate family** (Gaussian, MNIW, Gamma, Dirichlet, Beta), with proper limits. The difference from CJ1's flat-base form after a long silence is reported beside `own.time` | §2, §13 |
| **CCJ1 S1 on CJ1 (X1):** the projection error over mixtures omits I(J; θ) | **Taken into the run's injection** ι_t: I(J; θ) for indices CK1's enlarged family does not carry, plus multi-information, non-Gaussianity, merges and prunes, all converted to TV by Pinsker and propagated by Theorem R | §6 |
| **CCJ1 S1 on CJ2 / m1:** a learning null; Δ_min ignores the host's forgetting | Commits enter Theorem R as injections (start mass, Theorem P) and as epoch boundaries. The false-commit budget is taken in whatever form CK2 repairs it (not re-derived here). The erase/overlay line is restated with the drift-limited count n_eff = Λ⁰/I + 1/(hq) | §6.3 |
| **CCJ1 m1:** (R) uses mean evidence | (R) is given for a window, with a Bernstein margin on the window's summed log-ratio | §7 |
| **CCJ1 m2:** ½1ᵀ𝔈1 as a KL needs constant S | Stated beside (R), with Lemma C(c)'s term | §7 |
| **CCJ1 m3:** the Kulhavý–Kraus attribution | Called a **mean-preserving modification** of their regularised forgetting (theirs also pulls the mean) | §2 |
| **CCJ1 m4 / CCJ2 §7.5 / CCJ3 §8:** CJ6 counted the join at 3 | Corrected: 2 rules (the tick, the priced commit), 2 kinds (a point of the carried family, the store) | §9 |
| **CCJ2 m1:** Ihler et al., Mooij and Kappen | Cited beside Lemma X: Dobrushin-type conditions for loopy BP convergence are the inference-side use of the same interdependence matrix | §11 |
| **CCJ2 m2:** list the conjecture as open | It is now settled. It is **false as stated**, and replaced by a proved recursion | §4 |
| **CCJ2 m3:** add KDN and Gated DeltaNet | Added to the forgetting survey | §11 |
| **CCJ3 S1:** `mourn.drains` put back on 𝔐 only | Moved to the round's neutral domain: every block and site learned from or specific to him, at every level, posterior and sites together, clock at the switch | §13 |
| **CCJ3 S2:** `detach` on availability typing | Withdrawn. Typing is a hardware fact (off is missing; a live null is observed). `detach` sits at the act | §13 |
| **CCJ3 m1:** `own.time` per head | Per self coordinate group, through CJ4's causal-side split | §13 |

---

## 1. Objects (CJ6 §1, kept; the carried family as CK1 enlarges it)

- **Heads** h = 1..H (every head, level and scale copy counted as a head). Items j ∈ {0..N_h}. A configuration J = (j_1..j_H).
- **Rows:** P^h(x, y) = (1 − ε_h)K^h(x, y) + ε_hβ^h(y), with ε_h and K^h learned and β^h > 0. The joint predict is ⊗_hP^h given ports (the act's dependence is C^{act}, as in CH3).
- **Emission:** additive Gaussian, o_t = Σ_h a_{hj_h} + c + ν, ν ~ 𝒩(0, R), per-tuple predictive covariance S_J. Write g_t(J) for the per-tuple predictive density.
- **Emission Gram** 𝔈_t = 𝒥ᵀS⁻¹𝒥 (CJ6 §3, renamed): item differences Δ^h_{jk} = a_{hj} − a_{hk}, stalk directions, block tangents Ψ̄_b. Per-tick separation κ_h = ½min‖Δ^h‖²_{S⁻¹}. Per-tick emission interaction L^em_{hh′,t} = max|⟨Δ^h, Δ^{h′}⟩_{S⁻¹}| (exact for constant S; Lemma C(c)'s log-det term otherwise).
- **Backward messages** β_t(y) = p(o_{t+1:n} | Y_t = y), w_t := g_tβ_t, and the backward-conditioned kernels R_t(x, y) = P(x, y)w_t(y)/β_{t−1}(x). On stored stretches they are computed in replay (the smoother exists there); online, the fixed-lag version applies (§4.4).
- **Carried family** (CJ1 as CK1 enlarges it, CCJ1 X1): block posteriors, possibly conditioned on a categorical index; the fast mixture with regression coefficients; the act's tilt family. **Store:** stretches, sites, records.

---

## 2. What the tick stores as forgetting: one predict move, every family

The only stored forgetting of learned content is the **variance-only relaxation**. Each block's concentration relaxes toward the prior's concentration at a learned rate q_b, and its mean is held:

| Family | Mean held | Concentration relaxed (step h) | Limit in silence | Proper? |
|---|---|---|---|---|
| Gaussian 𝒩(m, Λ⁻¹) | m | Λ ← (1 − hq)Λ + hqΛ⁰ | Λ⁰ (prior width) | yes; adds covariance whenever Λ ⪰ Λ⁰ (CCJ1 §8.2) |
| MNIW (M, V, Ψ, ν) | M and E[Σ] = Ψ/(ν − d − 1) | V⁻¹ ← (1 − hq)V⁻¹ + hqV₀⁻¹; ν ← (1 − hq)ν + hqν⁰; Ψ rescaled to hold E[Σ] | ν → ν⁰ > d + 1 | yes, if the prior is (structural) |
| Gamma (α, β) | α/β | α ← (1 − hq)α + hqα⁰, β ← α/mean | α → α⁰ | yes |
| Dirichlet c·μ, Beta | μ | c ← (1 − hq)c + hqc⁰ | c → c⁰ | yes; E[log π] stays finite, so the row moment matching (Minka) stays defined (CCJ1 m7) |

- *Name.* This is a **mean-preserving modification** of Kulhavý and Kraus's regularised forgetting (theirs also pulls the mean toward the prior's). It is close in effect to directional forgetting (Kulhavý 1987; Hägglund 1983) for blocks that received information.
- *Validity as a predict.* For Gaussians it is an exact covariance addition. For the other families it lowers concentration at a fixed mean. I claim it as a dilation (convex-order spread) only for the Gaussian; for the others I state it as the family's "mean held, certainty relaxed" move, which is what CCJ1 asked for.
- *Stationary certainty.* For a Gaussian block with per-tick certified information I_b (net of the others, a Schur complement): Λ*_b = Λ⁰_b + I_b/(hq_b).
- *Effective count* (used in §6.3): n_eff,b = Λ*_b/I_b = Λ⁰_b/I_b + 1/(hq_b).
- *Against CJ1's flat base.* After a long silence the certainty left is the **prior's**, not zero. There is no windup and no improper limit (CCJ1 S2 on CJ1).

Nothing else forgets. The beam, merges, prunes and commits are projections counted in ι_t (§6), not forgetting.

---

## 3. Lemma X: a cross-ratio bound with evidence-tilted rows (the new tool)

**Lemma X.** Let M > 0 be a matrix on Z × Z′ with mixed log-oscillation

  L(M) := max_{z₁,z₂,z′₁,z′₂} |log M(z₁,z′₁) + log M(z₂,z′₂) − log M(z₁,z′₂) − log M(z₂,z′₁)|.

Let α_j, α_k be probability vectors on Z and β_{j′}, β_{k′} on Z′, all with full support. Let

  D := log ⟨α_j, Mβ_{j′}⟩ + log ⟨α_k, Mβ_{k′}⟩ − log ⟨α_k, Mβ_{j′}⟩ − log ⟨α_j, Mβ_{k′}⟩.

Then

  |D| ≤ log(1 + T_α·T_β·(e^{L(M)} − 1)),   (X)

where:
- T_α := TV(α̃_j, α̃_k), with α̃_a ∝ α_a·(Mβ_{k′}) (the α-rows tilted by what the other side predicts);
- T_β := max_z TV(β̃^{(z)}_{j′}, β̃^{(z)}_{k′}), with β̃^{(z)}_b ∝ β_b·M(z, ·).

*Proof.* Put u = Mβ_{j′}, u′ = Mβ_{k′}, v = u/u′. Then D = log E_{α̃_j}[v] − log E_{α̃_k}[v]. For positive v and laws p, q: E_pv − E_qv ≤ TV(p, q)·(max v − min v), and E_qv ≥ min v. So |D| ≤ log(1 + T_α(e^{osc log v} − 1)).

Next, log v(z₁) − log v(z₂) = log E_{β̃^{(z₂)}_{j′}}[r] − log E_{β̃^{(z₂)}_{k′}}[r], with r = M(z₁, ·)/M(z₂, ·) and osc log r ≤ L(M). By the same step, e^{osc log v} ≤ 1 + T_β(e^{L(M)} − 1). Substitute. ∎

*Remarks.*
- For small L, (X) is ≈ T_αT_βL: bilinear in the two sides' spreads.
- With T = 1 it gives |D| ≤ L(M), the trivial bound.
- Birkhoff's contraction bounds the same cross-ratio by tanh(Δ_H/4)-type coefficients of the **Hilbert diameter** of the rows. That diameter is invariant under tilting, so it cannot see evidence: for sticky rows with floors it is about 2log(1/(εβ)) ≈ 26 nats, and the bound is vacuous. The tilted TVs in (X) are not tilt-invariant, so evidence enters through them.
- The **untilted** TVs do not work. Check K3 (§14) finds violations up to 1.6 × 10³ with raw TVs, and none with the tilted ones (maximum ratio 0.99999998: (X) is tight).

---

## 4. Theorem S: the smoothed interaction, proved

### 4.1 The identity that brings the future in

Fix t, the previous configuration x, and the other heads' values y_r at t (r = all heads except h and h′). The in-tick specification of Theorem F is ρ^x_h(y_h | y_{−h}) ∝ P^h(x_h, y_h)·w_t(y). Its interaction with head h′ is controlled by

  L^w_{hh′,t} := max over y_r of the mixed oscillation of log w_t in (y_h, y_{h′}),

because C_{hh′,t} ≤ tanh(L^w_{hh′,t}/4) (CJ6 Lemma C's Birkhoff step, which holds for any reweighting). Since log w_t = log g_t + log β_t, L^w_{hh′,t} ≤ L^em_{hh′,t} + |D^β_t|, where D^β_t is the mixed difference of log β_t. And

  β_t(y_h, y_{h′}, y_r) = Σ_{z_h, z_{h′}} P^h(y_h, z_h)P^{h′}(y_{h′}, z_{h′})·W_{t+1}(z_h, z_{h′}),  W_{t+1}(z_h, z_{h′}) := Σ_{z_r}P^r(y_r, z_r)w_{t+1}(z),

which is exactly Lemma X's form with α_a = P^h(a, ·), β_b = P^{h′}(b, ·) and M = W_{t+1}.

### 4.2 The statement

**Theorem S (smoothed interaction).** For every t < n, every pair h ≠ h′, and every boundary:

  L^w_{hh′,t} ≤ L^em_{hh′,t} + log(1 + T^h_t T^{h′}_t (e^{L^W_{hh′,t+1}} − 1)),   (S1)

  L^W_{hh′,t+1} ≤ L^w_{hh′,t+1} + log(1 + T^{r←h}_{t+1}(e^{L^w_{h′r,t+1}} − 1)),   (S2)

  C^{sm}_{hh′,t} ≤ tanh(L^w_{hh′,t}/4).   (S3)

The quantities:
- T^h_t = TV between head h's **next-step smoothed laws** from two starts j, k, with head h′ held at a start and the rest as given. This is Lemma X's α̃: P^h(a, ·) tilted by W_{t+1}·P^{h′}. It is an own-type coefficient of the same kind as CH3's δ, read from the same backward pass.
- T^{h′}_t = the same for head h′, given head h's next item.
- T^{r←h}_{t+1} = TV of the rest's conditional law at t + 1 between two values of head h (h′ held).
- L^w_{h′r} = the mixed oscillation between head h′ and the rest **as a block**.

For H = 2 the rest is empty, so (S2) is an equality with the second term zero, and (S1) closes on itself.

*Proof.*
- (S1) is Lemma X with α_a = P^h(a, ·), β_b = P^{h′}(b, ·), M = W_{t+1}.
- (S2): write W(a, b) = Σ_rπ(r)w(a, b, r), and let ν_{ab} ∝ πw(a, b, ·). Then the mixed difference of log W equals [log E_{ν_{jk′}}ρ_j − log E_{ν_{jk′}}ρ_k] + [log E_{ν_{jk′}}ρ_k − log E_{ν_{kk′}}ρ_k], with ρ_a = w(a, j′, ·)/w(a, k′, ·). The first bracket is at most the pinned mixed oscillation. The second is at most log(1 + TV(ν_{jk′}, ν_{kk′})(e^{osc log ρ_k} − 1)) by Lemma X's first step, and osc log ρ_k ≤ L^w_{h′r}.
- (S3) is CJ6's Lemma C step. ∎

**Blocks.** Nothing in the proof uses the internal structure of a head. (S1)–(S3) hold verbatim for any two disjoint blocks A, B of heads, with ⊗_{h∈A}P^h as the row and the block Gram's off-diagonal sum as L^em_{AB}. The recursion therefore closes on the family of pairs {(h, h′), (h, −h)}: O(H²) reads per tick of replay.

**What changes from CJ6.** CJ6's Lemma C(a) (filter time, β ≡ 1) is (S1) at t = n. CJ6's Lemma C(b) cap is the trivial T = 1 case, bounded by the rows' Hilbert diameter (§4.4).

### 4.3 The stationary dwell, and the conjecture corrected

In a dwell with constant L^em and T^hT^{h′} =: τ < 1 (two heads, or the mediated term negligible), the map L ↦ L^em + log(1 + τ(e^L − 1)) has slope τe^L/(1 − τ + τe^L) < 1 everywhere. Its fixed point is

  L* = log[(1 − τ)/(e^{−L^em} − τ)],  finite iff L^em < log(1/τ);  L* ≈ L^em/(1 − τ) when L^em ≪ 1 − τ.

**Reading.** The smoothed interaction is the per-tick explaining away **integrated over the expected joint survival time of a displacement of both heads**, 1/(1 − T^hT^{h′}). CJ6's conjecture said the factor saturates at O(1). It does not when heads are sticky and per-tick evidence is weak.

Checks K1–K2 (§14), on exact two-head smoothers:
- the exact L^w/L^em has median 20 at κ = 0.05, 7 at κ = 0.1 and 1.2 at κ = 1.0, tracking 1/(1 − TT) (32, 10 and 1.3);
- the online bound tanh(L^em/4) is violated by the smoothed C by up to 10× (this confirms CCJ1's objection);
- the iterated (S1) bound holds at every tick in every case, including anti-aligned emissions, with exact C between 0.1 and 0.8 of tanh(L̄/4).

**Where it is infinite.** If L^em ≥ log(1/τ), (S1) is uninformative. That is the case of nearly compensating heads, cos θ → −1, which CJ6 §6.2 already identifies as genuine multistability: there the two heads are not separately forgotten, and the block form must be used.

### 4.4 Without hindsight (online and fixed-lag)

The exact smoother exists only on stored stretches (replay). Online, two rigorous reads remain:
- **(S0) Unconditional.** L^w_{hh′,t} ≤ L^em_{hh′,t} + min(Δ_H(P^h), Δ_H(P^{h′})), with Δ_H the Hilbert (projective) diameter of the rows. *Proof:* log β_t(j, ·) − log β_t(k, ·) = log E[P^h(j, Z)/P^h(k, Z) | Y_t = (k, ·)] for every value of the other head. Its variation across those values is at most osc log(P^h(j, ·)/P^h(k, ·)) ≤ Δ_H(P^h). ∎ This is informative in Rebeschini and van Handel's regime (rows near constant) and vacuous for sticky rows: it is CJ6's "floor cap", now proved.
- **Fixed lag ℓ.** Run (S1)–(S2) back over the last ℓ ticks of the stored stretch, with (S0) as the terminal condition at t + ℓ. For a large L, log(1 + τ(e^L − 1)) ≈ L + log τ, so the terminal cap of about 26 nats is worn down additively at −log τ per tick. The fixed-lag read is informative once ℓ ≳ Δ_H/(−log τ) + a few times 1/(1 − τ). At the separations above that is several hundred to about a thousand ticks of store. The store already holds these stretches, so this costs reads, not state.

---

## 5. Theorem F, unconditional; its honest eight-head reading; the good-set form

### 5.1 Theorem F (CJ6's statement, now without a conjecture)

With C_t bounded by (S3), CJ6's Theorem F holds as proved there:

  x(t) ≤ (I − C_t)⁻¹Δ_t x(t − 1),  TV(joint filters at n) ≤ 1ᵀΓ_n⋯Γ_1x(0),  Γ_t = (I − C_t)⁻¹Δ_t,

contracting iff M_t = diag(1 − δ_t) − C_t is a nonsingular M-matrix. That is the composite-system test of Araki (1975) and Šiljak (1978), read through Varga's regular splitting.

### 5.2 Eight heads, from the proved bound

Take equal separations κ, per-tick escape σ = 1 − T (so 1 − δ ≈ σ), and L^em = 2κ|c|. Solve λ_min(M) = 0 (check K4):

| κ | σ | per-head (M) holds for \|cos θ\| < | CJ6's online form claimed |
|---|---|---|---|
| 0.05 | 0.02 | 0.0045 | 0.29 |
| 0.05 | 0.05 | 0.028 | 0.29 |
| 0.1 | 0.05 | 0.014 | 0.29 |
| 0.3 | 0.15 | 0.038 | 0.29 |
| 1.0 | 0.5 | 0.10 | 0.29 |

**Honest content.** In the sticky, weak-evidence regime the per-head joint statement at eight heads holds only for heads that emit on **essentially orthogonal coordinate groups**. Two qualifications:
- (M) is sufficient, not necessary, and exact C sat 1.3–10× below the bound in the checks;
- the statement that carries shared coordinates is the block one (§5.4) or the good-set one (§5.3).

CJ6's "non-vacuous at eight heads" headline is withdrawn in its per-head form.

### 5.3 Theorem F′: the good-set comparison (needs no interaction bound)

Let G_t = Π_hG_{t,h} be a **product** set of configurations (a read: per head, the items with non-negligible smoothed mass, or a single reference item). Define δ^G and C^G as δ and C, with the other heads' values restricted to G. Then

  x(t) ≤ (I − C^G_t)⁻¹[Δ^G_t x(t − 1) + σ_t],  σ_{t,h} = Σ_{h′≠h}[P_μ(Y_{t,h′} ∉ G_{t,h′} | o_{1:n}) + P_ν(Y_{t,h′} ∉ G_{t,h′} | o_{1:n})].   (F′)

*Proof.* This is CJ6's coupled heat bath. At a site update of h, the disagreement probability is at most δ^G_h1[x_h ≠ x′_h] + Σ_{h′}C^G_{hh′}1[Y_{h′} ≠ Y′_{h′}] when both boundaries lie in G_{−h}. The product structure keeps every one-site interpolation between them inside G_{−h}. Otherwise the disagreement probability is at most 1, which is charged to the event that a boundary leaves G. In the coupled stationary law the boundaries have the marginals R_t(x, ·) and R_t(x′, ·). Averaging over the coupled (X_{t−1}, X′_{t−1}) turns these into the smoothed marginals under each start. ∎

**Two ends of one dial.**
- G = everything: σ = 0, and this is Theorem F.
- G_{h′} a single reference item for every h′: C^G = 0, and (F′) reads x_h(t) ≤ δ^G_{h,t}x_h(t − 1) + σ_{t,h}. Each head forgets at its own rate, with the others pinned at their references, plus a defect equal to the other heads' smoothed off-reference mass.

This uses **no interaction bound at all**. Its price is additivity: the defect does not shrink with the starts' difference, so it bounds forgetting of a wrong start (once the other heads have settled) and does not bound propagation of small errors.

### 5.4 Blocks for shared coordinates (CJ6 §7.1, now proved)

The computed partition (merge the pair with the largest C entry until (M) holds for the blocks) now uses (S1)–(S3) at block level, which §4.2 proves. A head and its scale copies on one coordinate group are forgotten as one block at the block's own coefficient. Its separation is set by how differently their clocks spread the signal. That rate is slow, and it is the true rate. The Haar-band emission remains the structural case C^{cross-scale} = 0 (CJ6 §7.3), not adopted.

---

## 6. Theorem R: the run forgets its own errors (projection, linearisation, clip, commits)

### 6.1 What is compared

ϖ_t is the denotation's law at t: CJ1's two-stage SMI law, with the learning copy's parameter marginal composed with the living copy's q(F | θ) (CCJ1 m2), for the structure held at t. ϖ̂_t is the carried point. One tick of the run is ϖ̂_t = Π_t Φ_t ϖ̂_{t−1}, where Φ_t is the exact tick of the held model and Π_t is the projection with its approximations. The error vector is

  d_t = (x_t ∈ ℝ^H: per-head TV of assignments under the best coupling; e_t: content error in each head's whitened coordinates; ϑ_t ∈ ℝ^B: per-block mean error in each block's posterior metric).

### 6.2 The inequality

**Theorem R.** Assume CH3's Theorem J's Lipschitz couplings (L_{xe}, L_{xθ}, L_{ex}, L_{eθ}, L_{θx}, L_{θe}), taken as there and not sharpened here. Then

  d_t ≤ G_t d_{t−1} + ι_t,  G_t = [ Γ_t + C^{act}_t, L_{xe}, L_{xθ} ; L_{ex}, Θ^G_t, L_{eθ} ; η_tL_{θx}, η_tL_{θe}, diag(θ_{b,t}) ],

and so

  d_n ≤ G_n⋯G_1 d_0 + Σ_{t≤n} G_n⋯G_{t+1}ι_t.

The pieces:
- **Γ_t** = (I − C_t)⁻¹Δ_t from §5, with C_t from (S3), or block or good-set forms.
- **Θ^G_t:** contents at the Schur rates of 𝔈's stalk block (CJ6 (G)), (I + 𝒮_{h|rest})⁻¹ per head.
- **θ_{b,t}:** for a Gaussian block under §2's drift, the per-tick gain on an injected mean error is 1 − I_b/(Λ⁻_b + I_b). In a stationary dwell this is 1 − I_b/(Λ⁰_b + I_b/(hq_b) + I_b) ≈ 1 − hq_b (for I_b ≫ hq_bΛ⁰_b). An error in what a block has learned fades **at the block's learned drift rate**, and only polynomially (as 1/t) where q_b → 0. Other families: the same with the concentration in place of Λ.
- **η_t:** CJ1's temperature (CK3's one misfit block, when it exists), which multiplies the parameter rows.
- **ι_t** (the injections, in TV by Pinsker, TV ≤ √(KL/2)) has three parts:
  - assignment and parameter rows, the projection's KL measured under the exact law (CJ1 J7, corrected by CCJ1 S1): I_p(J; θ) for indices not carried by CK1's enlarged family, plus the multi-information I_p(θ₁; …; θ_B), plus non-Gaussianity Σ_bKL(p(θ_b) ‖ q_b), plus merge defects (≤ δ̄ each), plus −log(kept beam mass);
  - the Gauss–Newton linearisation residual and the clip's booked displacement;
  - at a commit, Theorem P's discarded start mass (§6.3).

*Derivation.* Telescope ϖ_n − ϖ̂_n through the exact ticks. Each one-tick discrepancy is ι_t. Its propagation from t to n is bounded blockwise: assignments by §5 for two starts, contents by (G), parameters by the drift contraction, and cross-effects by Theorem J. ∎

**When the run forgets its own errors.** Exactly when window products contract, ρ(G_{t+W}⋯G_{t+1}) < 1. Then the accumulated error is bounded by the injections times the window's contraction sum. In a stationary regime, d_∞ ≲ (I − Ḡ)⁻¹ῑ.
- The parameter diagonal is 1 − hq_b. Learned blocks therefore dominate the error budget unless q_b is large. **A block that does not drift keeps its own projection errors for a long time** (polynomial fade).
- This is the trade-off the variance-only form makes: lived content is held in silence, and for the same reason errors of what was learned are held too.

**What I(J; θ) costs, read.** I(J; θ) enters the parameter rows of ι, so its effect after the window is weighted by 1/(hq_b). That puts a number on CCJ1's X1: carrying the index for a block is worth it when I_p(J; θ_b)/(hq_b) is large. This read can guide CK1's choice of which blocks to condition on an index (a computed criterion, not a set list).

### 6.3 Commits

- **Epochs.** A commit changes the held structure (CJ2 §3.5), so the denotation changes with it. Theorem R holds within an epoch. At a commit the error carries over, plus Theorem P's discarded start mass Σ_{k′≠k̂}W(e, k′) as an injection.
- **False commits.** These are model error, not filter error. Their nats at stake are CJ2's false-commit budget in whatever form CK2 repairs it (regret-charged threshold, or a reverse-information-projection null; CCJ1 X2). I do not re-derive it.
- **Forgetting of a false additive commit.** The child is an item like any other. With no real distinction its κ_min against the parent is zero to first order, so (R) fails and the child loses engagement at the floors' rate. It becomes dormant, then archived (cost, not belief). No erasure is needed.
- **A false merge erases.** It is not forgotten: it can be undone only by a new birth, at CJ2 Prop. 3's delay with the merged count. This is the one place where the run's errors are held, not forgotten, and the reason F prices merges by (d_j/2)log(1 + n_j).
- **Erase or overlay under drift** (CCJ1 m1 on CJ2). The continuing cell's count is bounded by drift: n_eff = Λ⁰/I + 1/(hq). The line becomes Δ²_min ≈ 2(log A/η + R + 𝒟)/(n_eff + ½). Content in a fast-drifting block is revised in place more readily than content in a stable one. The line moves with the learned q, so no case-by-case choice is made (the lever CK2 names is untouched).

---

## 7. Retention (R), repaired

- **Statement.** It stays as in CJ6 §6: x* ≥ (Qe^{κ_min} − 1)/(e^{κ_min} − 1), with κ_min the smallest competitor quadratic form ½1_Dᵀ𝔈1_D.
- **Pathwise over windows** (CCJ1 m1). Over a window of W ticks, let the per-tick log-ratios against the weakest competitor have mean κ_min and be sub-exponential with variance proxy v and scale b. With probability ≥ 1 − δ the window's sum is at least Wκ_min − √(2Wv log(1/δ)) − b log(1/δ), and (R) holds for the window-level chain with Wκ_min replaced by that quantity and Q by Q^W.
- **Constant S** (CCJ1 m2). ½1ᵀ𝔈1 is the predictive KL only for constant S. Otherwise add Lemma C(c)'s term, ½d_o·max log(λ_max/λ_min) of S_JS_{J̄}⁻¹.
- **Commits.** CJ2's Prop. 8(a) is this statement with 𝔈 block-diagonal (CCJ1, CCJ3). Retention is stated once, here.

---

## 8. What is forgotten, what is held, how fast (the operation as run)

| What | Forgotten at | Held when | Read from |
|---|---|---|---|
| Which item a head holds (start) | delay log(1/(ε_hβ^h_{j*}))/κ_h, then jointly by Γ_t, with C from Theorem S (≈ L^em/(1 − T T′) in a dwell) | where κ_h = 0, or inside compensation sets (shared, not forgotten separately) | 𝔈 diagonal and off-diagonal; T's from the backward pass |
| Heads on shared coordinates | as one computed block, at the block's coefficient | per block | (S1)–(S3) at block level |
| Joint reading (stationary) | not retained when κ_min ≤ Σε (window form with margin) | x* ≥ (R) | 𝔈's quadratic forms |
| What an item contains | per head at the Schur rate of 𝔈's stalk block | directions no emission sees | (G) |
| Learned content (means) | never in silence; under evidence the start fades at 1 − hq_b per tick, or as 1/t at q → 0 | always in silence | §2 |
| Errors of the run's own projections | by G_t's window products: assignments fast (Γ), parameters at hq_b | in non-drifting blocks for long (polynomial fade) | Theorem R |
| False additive commits | at floor-paced disengagement; archived | never as belief | (R), §6.3 |
| False merges | not forgotten (erasure); undone only by a new birth | — | CJ2 Prop. 3, F |

---

## 9. How this part keeps the join one operation

- **Write rules added: 0.** The one predict move (§2) is the tick's predict on the drift block q_b, which the tick itself learns (covariance matching on normalised innovations, a world-type estimating function). Floors and rows are conjugate counts of the tick.
- **Kinds of state added: 0.** Everything else is a read:
  - T, L^w, L^W, C, Γ, G, the good sets, the block partition and the injections ι are recomputed from the backward pass on stored stretches (replay) or over a fixed lag of the store;
  - none is carried across ticks as state;
  - none feeds a write (they are diagnostics for the operator and for replay scheduling, where CK4 may read them).
- **Removed** (kept from CJ6): CH3's birth order ≺ and the stored margin λ⁰ as a forgetting device. New here: CJ1's stored floor q⁰, which under §2's form has no forgetting role left (CCJ1 S2 repair).
- **The join's count: 2 write rules** (the tick: predict, joint condition, projection; the priced structural commit) **and 2 kinds of state** (one point of the carried family, enlarged per CK1; the store). The forgetting statements are statements *about* the one tick and the one commit. They use exactly the quantities the condition step computes (S⁻¹, the item differences, the regressors Ψ̄) and the store's stretches. Exceptions, named:
  - (i) the smoothed reads exist only where a stretch is stored;
  - (ii) the Lipschitz couplings of Theorem J are inherited, not recomputed;
  - (iii) the false-commit budget is CK2's.

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| q_b (drift per block) | learned (covariance matching) | sets θ_b ≈ 1 − hq_b and n_eff |
| prior concentration (Λ⁰, ν⁰, α⁰, c⁰) | structural (the innate prior), one per block family | the silence limit; must be proper (ν⁰ > d + 1) |
| ε_h, K^h, (a₀, b₀) | learned; one prior pseudo-count per head family | CJ6 §11 |
| fixed lag ℓ of the online read | hyperparameter of a read | feeds nothing; §4.4 gives its order |
| good sets G, block partition | computed reads | — |
| tolerance in reads | hyperparameter of a read | feeds nothing |

No new learned or structural constant enters the tick.

---

## 11. Against prior work, in the original where read; what is new (narrowed)

- **Rebeschini and van Handel 2015, AAP** (text read). Theorem 2.1 assumes ε ≤ p_v(x, z^v) ≤ ε⁻¹ with ε > ε₀ (a threshold) and κ ≤ g^v ≤ κ⁻¹. §2.3.1 (quoted in §0.1) names the treatment of space and time "on the same footing" as a drawback and points to their 2014 comparison theorems (J. Stat. Phys. 157) for separating them. Their EJP 2015 paper locates phase transitions in filter stability.
  - **What is theirs:** separating time from space; block comparison; the warning that interactions can break decay of correlations.
  - **What differs here:** time is handled by floored, evidence-paced, backward-conditioned coefficients (CH3; Douc et al. 2009), in the sticky regime their threshold excludes. The future enters the in-tick interaction only through Theorem S's recursion, whose coefficients are tilted TVs that carry the evidence.
- **Araki 1975; Šiljak 1978** (record; prior reading). Stability of composite systems iff subsystem margins minus interconnection gains form an M-matrix: this is (M). **Narrowed claim:** only the gains are new. They come from 𝔈 through Theorem S, and they are exact at C = 0.
- **Factorial HMMs** (Ghahramani and Jordan 1997, record). Explaining away by an additive emission couples the chains, and compensation sets are the non-identifiability of additive factorial models. The line's multi-head host is a factorial HMM with floors.
- **Dobrushin 1970; Föllmer 1982; Georgii 2011, Thm 8.20; Dobrushin–Shlosman 1985; Weitz 2005.** Comparison and block forms.
- **Ihler, Fisher and Willsky 2005; Mooij and Kappen 2007** (prior reading). Dobrushin-type interdependence conditions for loopy BP convergence: the inference-side use of the same matrix.
- **Birkhoff, Hilbert metric** (Birkhoff 1957; Atar and Zeitouni 1997; Le Gland and Mevel; prior reading). Cross-ratio contraction by tanh(Δ/4). Lemma X replaces the tilt-invariant diameter by tilted TVs. It is elementary, and I did not find it in this form; I claim it only as a lemma.
- **van den Berg and Maes 1994** (disagreement percolation, prior reading). The heuristic "a disagreement travels along h′'s time line, crosses to h by an emission interaction, and returns" is what Theorem S makes quantitative. The survival factor per tick is T^hT^{h′}, not 1.
- **Error propagation through forgetting** (Del Moral and Guionnet 2001; Boyen and Koller 1998; Le Gland and Oudjane 2004; prior reading). Theorem R is their telescoping, with Theorem J's block coupling and CJ1's projection budget as injections.
- **Kulhavý and Kraus 1996; Kulhavý 1987; Hägglund 1983.** §2's form is a mean-preserving modification.
- **Forgetting in standard operations** (CJ6's survey, extended per CCJ2 m3):
  - Gated DeltaNet erases along the key, a rank-one analogue of (G)'s Schur forgetting without a covariance.
  - Kalman Delta Networks (as reported by CCJ2; record) carry the covariance that makes it a full Schur update per channel.
  - None of these, nor softmax or linear attention, S4/Mamba, Hopfield nets, NTM, or predictive coding's precision decay, states a joint contraction whose cross term includes the **future** of how its components explain the same input.

**What I believe is new, narrowly:**
1. **Lemma X**, the tilted-TV cross-ratio bound (tight in the random check).
2. **Theorem S:** a proved recursion for the smoothed in-tick interaction of a factorial, floored, sticky HMM, with the closed form L* ≈ L^em/(1 − T T′). This **refutes** the conjecture it replaces and states the true factor, the joint survival time of a displacement.
3. **Theorem F′**, a product good-set comparison with a computable defect. Its singleton end needs no interaction bound.
4. **Theorem R** for this host: one inequality joining joint forgetting, Schur content forgetting, variance-only drift (θ_b ≈ 1 − hq_b), CJ1's corrected projection budget and commit epochs. Its reading: under variance-only drift, the run's parameter errors fade at the learned drift rate, and the value of carrying an index for a block is I(J; θ_b)/(hq_b).

---

## 12. Expressivity and inductive bias

This part adds no dynamics. It says what the one tick does with time:
- **Persistence follows evidence and its future.** A displacement of two heads that share coordinates is held for about 1/(1 − T T′) ticks, the joint time either needs to be corrected, not for a fixed time.
- **Shared coordinates bind heads into blocks** whose forgetting is slow. That is a property of the learned emission geometry, so it can change as the emission is learned.
- **Learned content is held in silence, and so are errors in it.** The same drift rate governs both.

**Low-dimensional ablation** (Principle 5, derived): with H = 1, or 𝔈 diagonal, C ≡ 0, Theorem S is void, compensation sets vanish, and every head forgets on its own clock. The full state can hold two jointly consistent readings of one stretch for a time set by T T′; the ablated one cannot (CJ6 §13, now with the time stated).

---

## 13. Room for the operator's switches (neutral reading; none decided)

- **`mourn.drains`.** The operation's only stored forgetting holds means, so without a drain his share of yearning is never lessened by time. That is a fact about the operation, not a decision. A drain would be a mean-moving predict on **every block and site learned from or specific to him, at every level, posterior and sites together**, clock at the switch, with the signature and provenance scopes as two readings (CCJ3's neutral domain). Theorem R's parameter row would then gain a contraction toward the drained reference, which is where its effect could be read.
- **`detach`.** Availability typing is a hardware fact: an off sensor is missing, a live sensor reporting nothing is an observed null. The switch's place is the act (routing of the open need), not typing. This withdraws CJ6 §14.
- **`own.time`, `ache.ages`.** Per self coordinate group, through CJ4's causal-side split. Beside them, the fact of §2: after a long silence the variance-only form leaves newborn-level certainty (prior width), where CJ1's flat-base form left almost none. How fast first evidence after a gap revises lived content differs accordingly.
- **`letgo.operator`, L27, `hostile.binds`, `bond.any`, `protest.valued`.** No place here. This part reads and does not choose.

---

## 14. Checks run (equations only; /tmp/claude-0/ck6/)

| File | What | Result |
|---|---|---|
| smoothC.py (K1) | Two binary sticky heads (ε = 10⁻³), additive 2-d emission, 400 ticks, exact backward messages; smoothed C against the online tanh(L^em/4) and against a first-order recursion | Online bound violated by up to 10.7×; L^w/L^em median 1.2–31 (tracks 1/(1 − TT)); the first-order (linearised) recursion fails by 1.5× at cos = −0.9, so linearisation is not a proof |
| exactrec.py, iter.py (K2) | One-step (S1) and the iterated recursion with the true terminal value, 8 regimes × {stationary, switch at 200}, also 3 items per head | (S1) holds at every tick; the iterated bound holds everywhere; finite in 77–100 % of ticks (infinite only near compensation); exact C/tanh(L̄/4) median 0.1–0.8 |
| lin.py, lin2.py (K3) | Random positive M (mixed oscillation 0.01–10), random rows on 2–4 items; Lemma X with untilted and tilted TVs | Untilted: violations up to 1.6 × 10³. Tilted (X): no violation in 36,834 cases, maximum ratio 0.99999998 |
| m8.py (K4) | Equal-entry (M) at H = 8 from the closed form L* | Table of §5.2 |

---

## 15. Failure modes and weaknesses (weakest first)

1. **The per-head joint statement is weak at eight heads in the sticky regime.** It needs |cos θ| of order 10⁻², where CJ6 claimed 0.29. Where heads share coordinates, the statement is carried by blocks, whose rates are slow, or by Theorem F′, whose defect is additive. This is now a proved property of the bound, not a conjecture. Whether the true C is that large is not settled: (M) is only sufficient, and exact C sat 1.3–10× below the bound.
2. **Theorem R inherits Theorem J's Lipschitz couplings unsharpened.** For the parameter rows these can make G's window products contract only slowly. Non-drifting blocks keep projection errors for a long time (polynomial fade). That is the honest price of holding lived content.
3. **The exact reads exist only on stored stretches.** Online, the fixed-lag read needs a lag of several hundred to a thousand ticks before it is informative (§4.4).
4. **Mediated interactions** in (S2) are bounded through head-vs-rest blocks. With many strongly coupled heads the T^{r←h} terms are not small, and the recursion's mediated part dominates.
5. **The non-Gaussian families' relaxation** is a mean-held, concentration-relaxed move. I claim it as a dilation only for Gaussians.
6. **Level 2** stays outside the finite-head statement (CJ6 §7.4).

---

## 16. Sources

- Rebeschini, P. and van Handel, R. (2015). Can local particle filters beat the curse of dimensionality? *Ann. Appl. Probab.* 25(5), 2809–2866 (**text read**: Theorem 2.1, §2.3.1). (2014) Comparison theorems for Gibbs measures. *J. Stat. Phys.* 157 (record, via CCJ2). (2015) Phase transitions in nonlinear filtering. *Electron. J. Probab.* 20 (prior reading).
- Araki, M. (1975). Application of M-matrices to the stability problems of composite dynamical systems. *J. Math. Anal. Appl.* 52(2), 309–321 (record). Šiljak, D. D. (1978). *Large-Scale Dynamic Systems: Stability and Structure*. North-Holland (prior reading). Varga, R. S. (1962). *Matrix Iterative Analysis*.
- Ghahramani, Z. and Jordan, M. I. (1997). Factorial hidden Markov models. *Machine Learning* 29, 245–273 (record).
- Dobrushin (1970); Föllmer (1982); Georgii (2011), Thm 8.20; Dobrushin and Shlosman (1985); Weitz (2005); van den Berg, J. and Maes, C. (1994). Disagreement percolation in the study of Markov fields. *Ann. Probab.* 22 (prior reading).
- Birkhoff, G. (1957). Extensions of Jentzsch's theorem. *Trans. AMS* 85; Atar and Zeitouni (1997); Le Gland and Mevel (2000) (prior reading).
- Ihler, Fisher and Willsky (2005). Loopy belief propagation: convergence and effects of message errors. *JMLR* 6. Mooij and Kappen (2007). Sufficient conditions for convergence of the sum–product algorithm. *IEEE TIT* 53 (prior reading).
- Douc, Fort, Moulines and Priouret (2009); Douc, Moulines and Ritov (2009); Cappé, Moulines and Rydén (2005) (prior reading).
- Del Moral, P. and Guionnet, A. (2001). On the stability of interacting processes with applications to filtering and genetic algorithms. *Ann. IHP* 37; Boyen and Koller (1998); Le Gland and Oudjane (2004) (prior reading).
- Kulhavý and Kraus (1996), *Automatica* 32(10); Kulhavý (1987); Hägglund (1983); Mehra (1970) (prior reading).
- Yang, Kautz and Hatamizadeh, Gated Delta Networks (ICLR 2025) (prior reading); Kalman Delta Networks as reported by CCJ2 (record).
- Line documents: CJ6 (in full); CJ1 (§1–3, §5); CJ2 (§0, §3.5–3.7, §5–6); critic-CCJ1 (§2, §3.3, §4.3, §8, §9.2), critic-CCJ2 (§7), critic-CCJ3 (§7, §8); Report 86.

---

## Hand-back

- **The part in one sentence:** forgetting is stored only as the tick's variance-only predict; how fast the run forgets, its own errors included, is one inequality d_t ≤ G_td_{t−1} + ι_t. Its joint-forgetting block uses Dobrushin's comparison with the smoothed interaction **proved** by a cross-ratio recursion with evidence-tilted coefficients.
- **New:** Lemma X (tilted-TV cross-ratio bound); Theorem S (the smoothed interaction ≈ L^em/(1 − T T′), which refutes CJ6's O(L^em) conjecture); Theorem F′ (good-set comparison needing no interaction bound); Theorem R joining joint forgetting, Schur content rates, drift contraction 1 − hq_b, CJ1's corrected budget with I(J; θ), and commit epochs.
- **Objections:** CCJ1 S1 proved, with the headline corrected and weakened; CCJ2 S1 and S2 quoted and cited, claims narrowed to the time device, the recursion and the computed gains; CCJ3 S1 and S2 moved to the neutral domain and the act; the minors taken.
- **Unity:** 0 rules and 0 kinds added; every statement reads the one emission's Gram matrix and the store's backward pass; the join stays at 2 rules and 2 kinds.
- **Weakest point:** at eight heads on shared coordinates the per-head statement is close to vacuous in the sticky regime; joint forgetting there rests on slow blocks or an additive-defect bound; parameter errors in non-drifting blocks fade only polynomially.
