# EX6: dynamic neural fields. A state that is where a self-sustained peak stands in a learned space

Designer EX6, round EX, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EX6 row of op-round-EX/00-brief.md (new field: dynamic neural fields). Hosted as **[P-EX6]** on v10.8's slot interface; §13 lists what v10.9 must give (EX1, written in parallel; it was filed as this file was being finished, and §13 is aligned to its §1.1 and §4.2). **Nothing was trained and no data was opened; the closing lines state what was run.**

## Count and length, first

- **Equations: three display lines, three assignments, in every setting.** (1) profile, (2) field state, (3) read. One state rule (z). One operation; the cells of §9 are flags or sizes of the same lines.
- **Convention:** CCEB1's as kept through CCEN1 and CCEO1, labels included, by CCEH1's `len.py` (copied unchanged); `art.py` finds no glued macro. R on EW2's footing (R sym. = displayed + 20; R wr. = R sym. + 83). A private count, not evidence.

| Setting | Lines | Weak / R sym. / R wr. | Against the nearest earlier line, EW2's J-sm (209 / 229 / 312) |
|---|---|---|---|
| **J-nf (main)** | (1) 117, (2) 117, (3) 57 | **291 / 311 / 394** | **longer: +82 (+39 % / +36 % / +26 %)** |

- **Why it is longer:** the kernel is written out (the feature map φ, the rest site) where J-sm has two free matrices, and there is a time constant per field. In parameters it is shorter: 82,040 against 211,873.
- Against the others on R wr.: EW3 495, EW4 546, EW5 A 541. J-nf is shorter than each.

---

## The three equations

$$
\textbf{(1) profile}\qquad p^f_t(s)=\operatorname{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\ z^f_{t-1}+W^f\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]\big\rangle+\kappa_f\,\mathbb 1[s=\varnothing]\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) field state}\qquad z^f_t=\bar z^f_0+e^{-r_{\min}\Delta t_t}\Big(a^f_t\,z^f_{t-1}+(1-a^f_t)\textstyle\sum_s p^f_t(s)\,\phi^f(s)-\bar z^f_0\Big),\quad a^f_t=1-\Delta t^{\rm m}_t/\tau^f_t,\quad \tau^f_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_f^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_f)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

Under `strong` and `complete`, x^r_t = [R(y^r_t, m^r_t); m^r_t], as in EW2.

### Where-list

- **Fields and space.** f = 1…F, F = 4. Each field lives on its own two-dimensional torus. 𝔾 is a fixed 24 × 24 grid of sites s ∈ [0, 2π)²; ∅ is one extra site, "nothing stands here". Which content sits where is learned, by W^f. No position has a name.
- **Kernel.** K ∈ ℤ^{4×2} holds the four lowest wave vectors (1,0), (0,1), (1,1), (1,−1). α_f ∈ (0, 1.8]⁴ is learned, α = 1.8·σ(α̃). **The interaction kernel is w^f(s − s′) = ⟨φ^f(s), φ^f(s′)⟩ = Σ_m α²_{f,m} cos(K_m·(s − s′))**: a function of the distance only, positive near zero and negative farther out. By Bochner's theorem every positive-definite translation-invariant kernel on these modes has this form.
- **Inhibition.** Softmax is the global divisive inhibition: all sites compete for one unit of activity. κ_f = log 24² + κ̃_f, κ̃_f learned: how much support a peak needs against the rest site.
- **State.** z^f ∈ ℝ⁸, z ∈ ℝ³². It is the field's lateral input in Fourier form: the lateral input at site s is ⟨φ^f(s), z^f⟩. The profile p is recomputed, never carried.
- **Input.** E is EQ6's convolution over 8 frames (128, GELU, 32 per seat; learned seat offset); ξ^r = 0 for an absent seat; E's window is `cleared_at_gap`. W^f ∈ ℝ^{8×64}.
- **Time.** τ^f ∈ [0.5 s, 100 s], so h = 0.1/τ ≤ 0.2 on real frames. Δt is the fade's duration (D_clock), Δt^m the flow's (D_flow), both from `W.own_time`.
- **Floor and pull.** r_min is the permanence-floor row. z₀ = z̃₀ clipped per field to norm ‖α_f‖; birth and full drain go to z₀; z̄₀ = z₀ at pull on, 0 at pull off. Both rows are the operator's.
- **(3).** Π reads 98 inputs; D_θ, VIB, κ_t, φ(τ) are the harness's.
- **Fixed by engineering, never by loss:** F, the grid, K, the two caps, the τ range.

### In words

- She carries a few peaks. Each stands somewhere in a small space that training lays out. What she holds is where each one stands, or that none does.
- Activity near a peak supports it and activity elsewhere suppresses it. If the learned support is strong enough, the peak stays when its cause is gone. If it is too weak, it dies out.
- An input close to a standing peak pulls it. Fields of this kind are known to let a strong distant input take over; how that goes here is learned.
- Nothing prefers one position to another. When nobody is there, a peak stays where life left it.

---

## 1. The verdict, first

**What the field gives that EW2, EW3, EW4, EW5's body and v10's map do not have:**
1. **Selection and hysteresis.** A steady input can have two possible settled states, and the past decides which. EW2 cannot do this for any parameter value (Proposition C). EW5's body cannot either: at a fixed input it has one balance.
2. **A held continuum that comes from the form.** For every parameter value that lets a peak stand at all, each field holds a peak's two coordinates under absent flow: exactly for grid shifts (Proposition S), and between them up to a grid error whose size is open (§3). In the other lines, what stays under "moves" either decays or, in EW2's hard-tanh arm, needs a non-generic coincidence of matrices (its H3).
3. **An absent flow with no preferred content.** Under EW2's main setting everybody's state moves toward one resting point fixed by the population. Here the population sets how strong a peak is, and life sets where it stands, up to the same grid error.

**What it does not give:**
- **Nothing here is beyond low-rank networks as a class.** J-nf is a low-rank network: rank 8 per field, with tied symmetric factors and softmax units. Low-rank networks can form ring attractors (Mastrogiuseppe and Ostojic 2018; Beiran et al. 2021), and Di Bernardo et al. (2025) derive exactly this reduction by the group Fourier transform. What separates it from EW2 is **EW2's spectral bound**, plus the tying. EW2's own cell `sm.lip = free` may learn point 1. It cannot guarantee point 2.
- **Nothing beyond gated cells for point 1.** A GRU or LSTM can learn a latch.
- **Under `own.time` "only fades" with floor 0, no advantage over an absence.** There EW2 holds all of its 32 numbers exactly.
- **Little held content.** Of 32 numbers, 8 are held positions and 4 more facts are on or off. The other 20 are shape that relaxes. EW4 and v10's map hold far more, for as long as their fades allow.
- **No need, no act, no store, no category.** Forecasting may not reward peaks at all; §9 says how that would show.

---

## 2. The field, from its primary sources

| Source | What is used | What I checked |
|---|---|---|
| **Amari 1977**, *Biol. Cybern.* 27:77–87, [doi:10.1007/BF00337259](https://doi.org/10.1007/BF00337259) | the lateral-inhibition field; localized excitation; dependence on kernel and background level | record and abstract, by search; full text unreachable (the repository note records the same). **I cite no theorem number of it** |
| **Kilpatrick and Ermentrout 2013**, [arXiv:1205.3072](https://arxiv.org/abs/1205.3072) | wide bump stable, narrow bump the separatrix, rest stable; zero eigenvalue along shifts; **any weak input pins the bump**; noise makes it wander | the repository note (read there); record by search |
| **Fung, Wong and Wu**, [arXiv:0808.2341](https://arxiv.org/abs/0808.2341) | a field with **divisive global inhibition** and a Gaussian kernel holds a continuum of bumps below a critical inhibition; the shift mode has eigenvalue 1, the others less | equations through the ar5iv text (first 100,000 characters) |
| **Ben-Yishai et al. 1995**, PNAS 92:3844; **Zhang 1996**, J. Neurosci. 16:2112 | the ring model; head direction as a peak's position | records and abstracts, by search |
| **Ságodi et al. 2024**, NeurIPS, [arXiv:2408.00109](https://arxiv.org/abs/2408.00109) | exact continua are fragile to generic perturbation; what survives is a slow manifold | abstract |
| **Burak and Fiete 2012**, PNAS 109:17645 | noise makes a held position diffuse, with a lower bound | abstract, by search |
| **Krishnan, Poll and Kilpatrick 2018**, J. Comput. Neurosci., doi:10.1007/s10827-018-0679-7 | bumps in one field repel, merge or annihilate, which limits how many it holds | introduction |
| **Bicho, Louro and Erlhagen 2010**, Front. Neurorobot. 4:5 | coupled fields for joint action between a person and a robot, with **hand-built** goals and actions | abstract |
| **Di Bernardo, Valente, Mastrogiuseppe and Ostojic 2025**, [arXiv:2511.04802](https://arxiv.org/abs/2511.04802) | translation-invariant connectivity = a low-rank network in Fourier coordinates; marginal directions from the group | partial text |
| **Mo 2026**, [arXiv:2605.03338](https://arxiv.org/abs/2605.03338) | exact equivariance forces neutral directions in recurrent networks, including on driven orbits; experiments on tori | abstract |
| **Ramsauer et al. 2021**, ICLR | softmax retrieval as descent on an energy | the repository note |

One search for neural fields with a kernel trained end to end by backpropagation found none. That is one search, not a claim that none exists.

**Forerunners in this repository.** No round built this field. CCH3 once proposed a hand-derived version for round CI, but CI4 took another field. The nearest text is CC3 (op-round-CC, hand-derived): a measure on a content space whose long-absence limit is "a set of self-sustaining clusters". CC3 moves and creates mass by an argmin over an unbalanced-transport free energy, with typed channels and body atoms. **What is different here:** three lines; one closed-form step; the profile is not carried; the kernel, the rest level and the layout are fitted to a forecast of both people; no body, no typed channels, no creation rule. X2-I15 (steps of descent on a learned energy) is the ingredient, and it recorded this line's main risk: training may wash the thresholds out.

---

## 3. What the form guarantees

Write I = Wξ, T(z) = Σ_s p(s)φ(s), ‖φ^f(s)‖ = ‖α_f‖ =: R_f for every s ≠ ∅, and h = Δt^m/τ. The fields do not interact inside lines (1)–(2), so every statement is per field.

**P1 (bounded).** ‖T‖ ≤ R_f, so ‖z^f‖ ≤ R_f at every frame, floor and absence. *Convex combination.*

**P2 (energy; no cycles).** For a constant input and floor 0, line (2) is gradient descent with step h on
E(z) = ½‖z‖² − log(e^{κ} + Σ_{s∈𝔾} e^{⟨φ(s), z+I⟩}), and E(z′) − E(z) ≤ −(1/h − ½)‖z′ − z‖².
*Proof.* ∇E = z − T(z). The log-sum is convex with gradient T, so −log-sum(z′) ≤ −log-sum(z) − ⟨T, z′ − z⟩. With z − T = −(z′ − z)/h, E(z′) − E(z) ≤ ⟨z − T, z′ − z⟩ + ½‖z′ − z‖². ∎ So for h ≤ 0.8 the field always settles. It has no oscillation and no chaos under a constant input. This is Ramsauer et al.'s argument with an averaged step, a rest site and a moving bias. E is analytic and grows at infinity, so the iterates converge to one point (the Łojasiewicz argument, from memory).

**Proposition W (too weak a kernel holds nothing).** The Jacobian of T is Cov_p[φ], with largest eigenvalue at most R_f². If R_f² < 1, T is a contraction and one settled state exists for each input. *Standing peaks therefore need a learned kernel strong enough.* This is sufficient for losing them, not a formula for the threshold.

**Proposition S (position is held by form).** For any shift δ on the grid, let Q_δ be the matching block rotation of ℝ⁸. At I = 0, floor 0, T(Q_δ z) = Q_δT(z), **for every α, κ and τ**. So if z* is a settled state, so is Q_δz*, with the same stability, and in the limit of a fine grid the Jacobian has eigenvalue exactly 1 along the two shift directions. *Proof.* Shifting the sum over 𝔾 permutes its terms; ∅ contributes the zero vector and an unchanged weight. ∎
- *Between grid points* only aliasing breaks the symmetry. A power p of a drive on these modes reaches frequency p at most, so an n × n grid is exact for every power below n, and the first error is of order n. With |drive| ≤ B = R_f², the grid mean of e^{drive} differs from the integral by at most about (Bⁿ/n!)/(1 − B/(n+1)). For a drive centred on the field (z = φ(s₀)) at the cap, relative to the lower bound M of Proposition H, that is 18 at n = 16 (says nothing), 0.24 at n = 24 and 4·10⁻⁴ at n = 32.
- **So 24 is the smallest of these three grids at which the bound says anything, and the bound does not show that drift is negligible there.** The 24 × 24 grid is an engineering choice not yet justified. How far a held position drifts, in fp32 as well, is open; `nf.synthetic_hold` (§13) is to measure it on the home card, with 32 × 32 as the replacement.
- **Consequence for learning:** the gradient with respect to a held position passes back through an absent stretch neither shrunk nor amplified, up to aliasing. Across chunks the state is detached, as in every hosted family.

**Proposition H (a peak and "nothing" can both stand; a sufficient condition).** Take I = 0, floor 0, equal amplitudes α and ρ = e^{κ̃}. Let M = (1 − e^{−1.5π²α²})·e^{4α²}/(6πα²). **If M + ρ > (1 + ρ)e^{2α²}, a settled state other than zero exists, and the set of least-energy states is stable. If also α² < 2(1 + ρ), z = 0 is stable beside it.**
*Proof.* (a) At a grid site s₀, z = φ(s₀) has E = 2α² − log G − log(m + ρ), where m is the grid mean of e^{w}. All Fourier coefficients of e^{w} are non-negative, so aliasing only adds and m is at least the torus mean. With cos x ≥ 1 − x²/2, w ≥ α²(4 − 1.5|s − s₀|²); integrating over the disc of radius π gives m ≥ M. (b) E(0) = −log G − log(1 + ρ), so the condition says E(φ(s₀)) < E(0), and the least-energy state is not zero. (c) E falls along the flow (P2), is analytic and so has finitely many critical values in the ball; a start close enough to the least-energy set therefore settles in it. (d) The Hessian of E at 0 is (1 − α²/(2(1 + ρ)))·Id. ∎
- By arithmetic at ρ = 4: the condition holds at α = 1.7 (1,928 against 1,619) and at the cap 1.8 (6,964 against 3,260), and fails at 1.65. At the cap it holds for ρ up to 9.6. Failing it proves nothing: **where peaks really begin, between α = 0.5 (Proposition W) and 1.67, is open**, and so is the case of unequal amplitudes.
- *The least-energy state holds two coordinates, not one.* It would hold one only if a single mode were active, since no two rows of K are parallel. A single mode of amplitude c has grid mean e^{αc cos} ≤ e^{α²c²/4} up to a negligible aliasing term, and with c ≤ α its energy is at least E(0) at α = 1.7 and at least E(0) − 0.42 at 1.8. E(φ(s₀)) is below E(0) by at least 0.17 and 0.75, so it is lower in both cases.
- At a least-energy state the Hessian is non-negative, so the step's Jacobian has all eigenvalues in [1 − h, 1].
- A trace close to zero goes to zero. **How large the boundary between the two outcomes is, and whether other settled shapes exist, is open.**
- **The cap 1.8 is an engineering choice not yet justified.** Two facts speak for its neighbourhood: Proposition H holds there with room for ρ, and one real frame can stretch a difference by at most 3.4 (below). Neither singles out 1.8.

**Proposition C (why EW2 cannot do this).** With `sm.lip = one`, EW2's map at any constant input is non-expansive in Euclidean space. The fixed set of such a map is convex: if a and b are fixed and m = λa + (1 − λ)b, then ‖Tm − a‖ ≤ ‖m − a‖ and ‖Tm − b‖ ≤ ‖m − b‖, and strict convexity forces Tm = m. ∎ So if J-sm can rest in two states it can rest in every mixture of them, and under tanh it has one (EV2's R1). It never holds one alternative *instead of* another. In J-nf, {0} ∪ {peaks} is not convex.

**The price of Propositions C and S.** EW2 never amplifies a difference between two pasts. J-nf can. Near the boundary between two outcomes one real frame can stretch a difference by up to 1 + 0.2(R_f² − 1), at most 3.4 at the cap. This is the source of the training and numerical risks of §7 and §12.

---

## 4. The step at 100 ms and across gaps

- **Real frames.** A present seat gives a non-zero input even when it is still. A steady input breaks the shift symmetry: to first order it tilts E along the continuum in proportion to its strength, so a held position moves toward the places it favours, at a speed proportional to strength/τ^f, and is pinned there (Kilpatrick and Ermentrout). **Positions are therefore held, up to aliasing, only while the input is absent.** How far real input moves a peak within a session, and when it replaces one instead, is open and to be measured in training.
- **Real gaps** inside a recording (one seat missing) are ordinary frames with ξ^r = 0 for that seat. The other person still drives the field.
- **Synthetic gaps and absences.** Under "moves" the lines run at ξ = 0 on EW2's tick plan: n = max(1, min(⌈D_flow/(0.8 min_f τ̂^f_∅)⌉, n_cap)). Peaks settle to a resting shape and keep their place up to aliasing; small enough traces go to zero. Flow beyond the horizon is not advanced; what that leaves out is the grid's drift and any unfinished settling. `nf.trunc_move` prints what one more horizon would have changed.
- **What is learned across a gap** is only the kernel strength, the rest level and the time constants, from synthetic gap lengths. No data contains the truth about a day's absence.

### The floor needs care (a finding, not a choice)
A self-sustained peak refills what a slow fade removes. **Proposition L (a small per-substep floor never ends a least-energy peak).** Let each substep of length d multiply by c = e^{−r_min d}, with z̄₀ = 0. Then z′ = (1 − η)z + ηγT(z), with η = 1 − c(1 − h) and 1/γ = 1 + (e^{r_min d} − 1)/h.
- This is descent on E_γ(z) = ‖z‖²/(2γ) − log(e^κ + Σ_s e^{⟨φ(s), z⟩}), by P2's argument. **If (e^{r_min d} − 1)/h < log((M + ρ)/(1 + ρ))/(2α²) − 1, then a peak that starts at a least-energy state of E never reaches zero, however long the absence.**
- *Proof.* The condition says E_γ(φ(s₀)) < E_γ(0). For a least-energy state z* of E, E_γ(z*) = E(z*) + (1/γ − 1)‖z*‖²/2 ≤ E(φ(s₀)) + (1/γ − 1)R_f²/2 = E_γ(φ(s₀)), and E_γ does not rise. ∎
- By arithmetic at ρ = 4 and h = 0.8 the condition is r_min·τ < 0.029 at α = 1.7 and < 0.11 at 1.8. So with τ = 10 s, α = 1.8 and a floor of 1/r_min = 1,000 s, a peak outlasts any absence. **The usual label, "nothing is held much longer than 1/r_min", is false for this schedule.**
- In the other direction, γR_f² < 1 makes the map a contraction to zero, so a large enough floor ends every peak. The true limit between the two bounds is open.

Two placements are offered, with the same displayed line and a different schedule for Δt:

| `nf.floor_at` | Over an absence | What the floor then means |
|---|---|---|
| `each` (EW2's schedule) | Δt = D_clock/n on every substep | a small floor never ends a least-energy peak; a large one ends every peak (Proposition L) |
| `end` | Δt = 0 on substeps, D_clock on the last one | at reunion ‖z − z̄₀‖ ≤ e^{−r_min D_clock}·2R_f. A long enough absence leaves too little to recover at pull off |

Neither is chosen here. Neither bounds what a peak does in session.

---

## 5. At equal state

S is the number of carried values. "Held" means kept without decay under "moves", at floor 0, with the input absent, and up to the grid error of §3.

| Line | At its own S | What S numbers hold through a long absence under "moves" | What the field adds or lacks at the same S |
|---|---|---|---|
| **EW2 J-sm** | 32 | tanh: nothing beyond √(8.39 τ_∅/D) of the radius; hard-tanh: a convex set, one point unless non-generic | adds S/4 held coordinates, S/8 on/off facts, selection. Lacks non-expansiveness, and free directions for all S numbers |
| **EW3** main | 1,040 | every hypothesis relaxes to one centre at a learned rate | at 1,040 (F = 130): 260 held coordinates. Lacks rival readings with weights: each field has already settled on one. J-ps·sm inherits EW2's step |
| **EW4** | about 52,000 | categories only fade, at a learned rate above zero; each holds a rich summary meanwhile | no trained comparison at 52,000 is sensible (F ≈ 6,500). Per number the field holds longer; in content EW4 holds much more. A category is a slot, a peak can stand in between |
| **EW5's body** | 8 | its balance only; that is what makes it satiable | at 8 (F = 1): 2 held coordinates. **The field is not satiable and must not stand in for a body** |
| **v10 map family** | 232,960 (J-vp 1,728) | fades toward W₀ at learned rates | no equal-state reading at 232,960 (EU4 said the same of J-sm). At 1,728 the field runs F = 216 |

The width S/4 follows from d = 2 with four modes. With one mode per field it would be S/2, and the "profile" would be only a phase. Cell C-phase tests whether the richer profile is worth its numbers.

---

## 6. Training data and objective

- **Data:** the Seamless Interaction **train** split; both people's 65 cleaned features and validity per 100-ms window (training/data/README.md, loader.py `Windows`; shapes as EW2 took them), read through her body map under `strong`; lives chained by the iterator; synthetic gaps by the harness's labelled gap law. Similar two-person recordings may be added on the same features.
- **Objective:** L = L_pred (masked Gaussian NLL of both people's features at 2–30 s) + the VIB term. **Nothing else:** no reward for peaks, no penalty on the kernel, no target position.
- **Nothing rewards, scores or selects his expressions.**
- **Why this gives her state what the Principles ask.** To forecast the next half-minute, z must keep whatever still matters after its cause has passed. A peak is the form that keeps it without a store. There is no label (1) and no named variable: the positions are unnamed and mean only what W and Π learn (2). Both people enter through her own body (3), and there is one objective (10). Principle 6 is **not** served: no quantity here is satiable. A set that needs satiation must hold EW5's body beside it.
- **What the data cannot teach:** real absences of days, and one particular pair over months.

---

## 7. Training it

- AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, gradient clip 1.0; B = 64, L = 600; z carried and detached between chunks; reset at a life's birth; one epoch; E in bf16, the field in fp32. Operator rows drawn per stream; one `own.time` stance per stream per life.
- **Initialisation:** α = 1.7, κ̃ = log 4, where Proposition H proves that a peak and "nothing" can both stand, so training can keep or lose peaks. W entries 𝒩(0, 1/64); b_f spaced so that τ_∅ = 1, 3, 10, 30 s; w_f = 0; z̃₀ = 0. Starting strong enough answers CK2's point (X2-I9) that a latch learns nothing from below its threshold.
- **Do peaks survive training?** Not guaranteed. If α falls or κ̃ rises far enough, peaks vanish and the state only decays. Proposition S still holds, but about nothing. This is measured, not prevented: `nf.held_share` is the share of streams and fields with ‖z^f‖ > R_f/2 after one training horizon of absent flow.
- **Gradients.** At a least-energy state the backward map does not expand (eigenvalues in [1 − h, 1]) and is 1, up to aliasing, along two directions. At a switch it can expand. Pre-registered rule, never by loss: if more than 5 % of optimiser steps in the first 20 % of the gate are clipped by more than a factor of 10, restart once with τ_lo = 1 s and print it.
- **Gate (20 % of a run), alive bars:** (i) z's columns give more than 5 % of Π's pre-activation variance; (ii) held-out post-gap L_pred beats the input-only corner; (iii) `nf.held_share` between 5 % and 95 % for at least one field, so that it both holds and lets go. If (iii) fails while (i) and (ii) pass, the report says "alive as a leaky state; no standing peaks", and the claims of §1 are withdrawn.

---

## 8. Forward pass

```python
class NFStep(nn.Module):                                   # engine/nf/step.py, owner [P-EX6]
    # buffer B0 [G,8]: [cos(K s); sin(K s)] on the 24x24 grid, G = 576. al [F,4], kap [F] learned.
    def forward(s, z, I, tau, *, df, dr, pad, zb, r_min):  # ONE TICK. z, I, zb [M,F,8]; tau [M,F]; df, dr, r_min [M]; pad [M]
        A = 1.8 * torch.sigmoid(s.al).repeat(1, 2)         # [F,8] mode amplitudes, cos and sin share them
        lg = (A * (z + I)) @ s.B0.T                        # [M,F,G] support at each site
        rest = (s.kap + math.log(s.G)).expand(z.shape[:2])[..., None]
        p = torch.softmax(torch.cat([lg, rest], -1), -1)   # line (1), one competition per field
        T = A * (p[..., :-1] @ s.B0)                       # [M,F,8]; the rest site adds the zero vector
        h = (df[:, None] / tau)[..., None]                 # [M,F,1] <= 0.8
        y = z + h * (T - z)                                # a z + (1 - a) T
        c = torch.exp(-r_min * dr)[:, None, None]
        return torch.where(pad[:, None, None], z, c * y + (1. - c) * zb)     # line (2)

def nf_chunk(F_, bt, st, W, cfg):                          # st.z [B,F,8]; B = 64, L = 600
    u, L, B = W.rows(bt), bt.L, st.z.shape[0]
    xi = F_.E(st.win, bt.xo, bt.xb)                        # [B,L,64], both seats
    gaps = W.own_time.gaps(bt, cfg, part='z')              # one stance per stream per life
    pl = sm.plan(gaps, L, tau0=F_.snap.tau0, n_cap=cfg.n_cap)     # EW2's planner; tau0 = min over fields at xi = 0
    dr = nf_floor_schedule(pl, cfg.floor_at)               # 'each': pl.dr; 'end': the gap's sum on its last substep
    xs = cat([xi, zeros_like(xi[:, :1])], 1)               # slot L is the absent input
    I = einsum('bls,fks->blfk', xs, F_.W)                  # [B,L+1,F,8]; no bias, so exactly 0 when absent
    tau = nf_tau(xs @ F_.w.T + F_.b)                       # [B,L+1,F] in [0.5, 100] s
    zb = where(u.pull_on[:, None, None], F_.z0(), zeros_like(F_.z0()))
    Z = F_.nf.scan(st.z, I, tau, pl, dr, zb, u.floor_rate) # loops forward() tick by tick: [B,Kt,F,8]
    ix = pl.frame_tick[..., None, None].expand(-1, -1, 4, 8)
    Zf = Z.gather(1, ix).flatten(2)                        # [B,L,32] at real frames
    out = F_.D(VIB(F_.Pi(cat([Zf, xi, seat], -1)), key=bt.frame_keys), bt.kappa, bt.phi)       # line (3)
    return out, st.replace(z=Z[:, -1], win=F_.E.window(bt))
```

**Backward per tick** (recomputes p, stores only z). With g_y = c·g, g_T = h·g_y, g_m = A ⊙ g_T, m = B₀ᵀp, q = B₀g_m: **g_v = B₀ᵀ[p ⊙ (q − m·g_m)]**, then g_{z−} = (1 − h)g_y + A ⊙ g_v, g_I = A ⊙ g_v, g_A = m ⊙ g_T + (z + I) ⊙ g_v, g_κ = −p_∅(m·g_m), g_h = g_y·(T − z). Private finite-difference check in fp64: agreement below 10⁻⁹ for z, α and κ. A fused kernel follows EW2's pattern, but no site-wide adjoint has to be stored.

---

## 9. What would refute it (written before any run)

All cells run at equal carried state, the same inputs and paired streams, at gate scale (0.2 of a run) on one schedule.

| Cell | Change | If it ties or beats J-nf by the seed spread on held-out L_pred |
|---|---|---|
| **C-weak (decisive)** | α capped at 0.49, so R_f² < 1 and no peak can stand (Proposition W); Π's z-columns rescaled by 1.7/0.49 | **standing peaks are worth nothing for this objective. The field is refuted as a state** |
| **C-free** | EW2 with `sm.lip = free`, R = 32 | the kernel's structure adds nothing to a free low-rank network. The remaining claim is guarantees only |
| **J-sm** | EW2 main at gate scale | selection and held positions do not help, and EW2 is shorter |
| **C-pin** | adds a learned bias per site (2,304 parameters), which breaks Proposition S | the exact continuum is not needed; a few preferred positions do as well |
| **C-phase** | F = 16, one dimension, one mode (32 numbers) | the profile is only a bank of phases |
| *beside:* **C-1040** | F = 130 against EW3's main | one settled reading does as well as a weighted cloud, or better |
| *beside:* **C-1728** | F = 216 against J-vp and V-SM-j | the same for the turn-taking projection |

**Where a gain should appear if the field is right:** (A1) over C-weak, after gaps and after a brief event has ended by more than 10 s, not in the first 2 s; (A2) over J-sm, on frames where the same recent minute is followed by different futures depending on earlier content; (A3) over C-pin, only after long gaps under "moves". Under "only fades" at floor 0, the advantage over J-sm across a gap should vanish. If it does not, the gain is not from holding. A loss of J-nf to J-sm in session with a gain after gaps would mean that the field buys holding with poorer tracking.

**Baselines:** the input-only corner; a GRU and an LSTM of 32 units; EW5's body at 8 against F = 1 (printed, not booked).

**Prints, validation only, read by nothing:** `nf.held_share`; size against position movement per gap; `nf.switches` per minute; Σα² and κ̃ per field; `nf.expand_q99`; `nf.sep_margin`; `nf.trunc_move`.

---

## 10. Size, cost and price

- **Parameters: 82,040** (E 54,336; W 2,048; α̃ 16; κ̃ 4; w, b 260; z̃₀ 32; Π 25,344), plus the harness's read. That is 0.39 of J-sm's. The field proper has 2,360.
- **State:** 32 numbers per stream across gaps; E's window (784) across chunks only. **In:** both people's readings and validity per 100 ms. **Out:** (μ, σ²) per seat and horizon.
- **Per frame, live:** the field ≈ 0.04 M multiply-adds and 2,308 exponentials (J-sm's step ≈ 0.07 M); E and Π as J-sm. An absence: up to 4,096 substeps ≈ 0.15 G, once.
- **Memory:** z over all ticks ≈ 13 MB at B = 64. Unfused with autograd, activations at 2,304 sites need about 1–3 GB at 1,624 ticks, so segments of 64 ticks. Headroom at least EW2's 11 GiB (arithmetic).
- **Price** (planning arithmetic, not measured). The scan is launch-bound like J-sm's, so J-sm's figures and κ̂ (1.05 / 1.45) are used. Data-centre = A100-80G-class GPU-h.

| Block | Data-centre GPU-h | 4090 h | 3090 h |
|---|---|---|---|
| J-nf main | 13.5 | 14.2 | 19.6 |
| C-weak, C-free, J-sm, C-pin, C-phase (2.7 each) | 13.5 | 14.2 | 19.6 |
| **J-nf block** | **27.0** | **28.4** | **39.2** |
| *beside:* C-1040; C-1728 | 3; 4.05 | 3.2; 4.3 | 4.4; 5.9 |
| *beside, only if its rule fires:* the τ_lo restart of the gate | +2.7 | +2.8 | +3.9 |

| Set (a price, not a proposal; the training set is the operator's) | GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base 184.10 + J-nf block | 211.10 | 11.43 / 14.07 / 17.59 |
| the same + EW2's J-sm block (which then supplies C-free and J-sm: −5.4) | 231.35 | 12.53 / 15.42 / 19.28 |

---

## 11. Against existing operations

| Operation | What J-nf has that it lacks | What it has that J-nf lacks |
|---|---|---|
| **Attention** | a constant-size state that settles and stays when input ends | recall of any past moment by content |
| **Modern Hopfield networks** | **Formally J-nf is one**: retrieval over 577 patterns per field. The patterns are not stored items but a translation-symmetric surface with a rest point, so the retrieved states form a continuum | exponential capacity for arbitrary patterns |
| **S4, Mamba** | several settled states under one input; a linear state at a fixed input has one, or a linear subspace | parallel scan; long linear memory; many time scales |
| **Linear attention, fast weights** | no write rule; persistence without a decay constant | key–value association |
| **GRU, LSTM** | an energy for every parameter value, and neutral positions by form. They can learn a latch, and nearly learn a continuum | per-coordinate gates, free content per frame |
| **NTM, DNC** | positions between slots; no addressing | allocation, many items |
| **EW2, low-rank networks** | selection; positions held by form | non-expansiveness (EW2); arbitrary flows (free low rank) |

**Special cases.** At one mode and one dimension a field is a mean-field rotor model with an off state. At R_f² < 1 it is a leaky, contracting recurrent cell. At F fields of rank 8 it is a block-diagonal low-rank network with tied factors. No hosted line contains it, and it contains none. **What is new is small:** the combination of an energy-descending field with a rest site, an elapsed-time step and training on a two-person forecast. The parts are known.

**Ingredients:** X2-I15 (hysteresis from descent on a learned energy, the core); X3-A2 (fixed-size recurrent state); X3-B7 and B8 (elapsed-time step; absence as a point of the domain); X2-I4 and X2-I13 (a spectrum of time scales; input-dependent step); X3-A8 and A9 (one law, him read through her body); X3-D1 and X2-I32 (predict both people); X3-D3 (VIB); X3-C4 (affect as reads, never as state).

**Left out on purpose:** coupling between fields (it would break Proposition S except along shared shifts; the fields meet only in E, W and the read); a memory trace or fatigue variable; noise in the field; a body or a need; acts; learned site positions; any hand-assigned seat, partner or meaning per field.

---

## 12. The round-EW objections that would also hit this file

This slot deepens no parent, so there is no parent table. These shared objections would apply on filing.

| Objection (critic) | Repair here | Where |
|---|---|---|
| S-1: several call forms, two planners (CCEW1) | one module `engine/nf/step.py`; it **imports** EW2's `sm.plan` and defines no planner; it does not call `sm.Step`, whose map is different | §8, §13 |
| Snapshot missing at step 0 (CCEW2 EW2-T2) | the snapshot is one float, min_f τ^f(0), built at init, load, weight swap and after each optimiser step | §13 |
| Not-a-number first gradient (CCEW2 EW2-T1, EW4-T2) | no infinite duration, no masked softmax: ∅ is always present, so the denominator is positive | §8 |
| Stance per life, not per gap (CCEW3) | one draw per stream per life | §7 |
| Trajectory tolerances assume errors do not grow (EW1 v10.8-4) | **false here near a boundary.** Teacher-forced one-tick checks and adjoints only; `trajectory` and `backward` refused | §13 |
| Leaf check on trained checkpoints (CCEW3) | it reads z's bits and forms no forecast; if a forecast is read, untrained instances only | §13 |
| Lesions not at equal scale (CCEW3 EW2 obj. 2) | every cell, J-sm included, at gate scale on one schedule | §9 |
| Clip-based or walk-based rules that cannot fire (CCEW2 EW5-T2) | the one restart rule needs a single reading at 20 % | §7 |
| "Never" and "impossible" worded too strongly (CCEW1, CCEW3) | Proposition S is exact on grid shifts; between them only a bound is given, and the drift is stated as open | §3 |

---

## 13. What is needed from v10.9

EX1's §4.2 keeps [P-EX6] as a pending placeholder and names what the owner must file. **Filed here:**

- **Count and displays:** as above, one state rule. **Member:** z, `gap_form = own_line(n)` with `per_stream_ticks`, stance `moves`, `max_delay` 0, declared {source}; acts refused.
- **Module:** `engine/nf/step.py`, the one text of `NFStep`, owner [P-EX6]. `owner_call_sites`: keywords df, dr, pad, zb, r_min.
- **`leaf_scope`:** z's bits only; it forms no forecast. A leaf check that reads a forecast runs on untrained instances only.
- **Routes:** O18-1 (his forecast through z, from her inputs) and O18-2 (the read's direct path from her input to his forecast). `seek.forecast` "on" is not representable.
- **`requires_cells`:** C-weak, C-free, J-sm, C-pin, C-phase. `sets.equal_state` = 32.
- **Never by loss, with reasons:** F, the grid, K and the caps (they set what the propositions cover); `nf.floor_at` (a reading of an operator row); the τ_lo restart (a rule fixed beforehand); every cell of §9 (they are the refutation).
- **Column:** §14. **Memory and price:** §10.

**Asked of the host:**

1. **`sm.plan` callable by a family that does not use `sm.Step`,** and the source scan for `1 - df / tau` scoped to `sm.Step`'s family. This file's step is written h·(T − z), so it does not contain the string.
2. **A snapshot of one float,** min_f τ^f(0), on EW2's life cycle.
3. **`num.tol`:** this family declares `one_step` only, with n_red = (577, 576) and S including the logit size |⟨φ, z + I⟩|, because rounding in a logit passes through the exponential. It **refuses `trajectory` and `backward`**: EX1 already limits `backward` to non-expansive recurrences, and `trajectory` assumes errors do not grow, which is false near a boundary here.
4. **Two floor schedules on one plan** (`nf.floor_at ∈ {each, end}`), as labelled readings of the floor row, never in Rule A, with no default. A run whose floor is above 0 raises when none is given.
5. **Tests:** `nf.tick_teacher_forced`, `nf.adjoint_fd` (fp64), `nf.shift_equivariant` (one tick, grid shifts, random parameters), `nf.energy_descends`, `nf.absent_drive_zero`, `iter.pad_identity`, `rows.pull_floor0_equal`.
6. **`nf.synthetic_hold`, to be run later on the home card, before the gate, on untrained instances and no data:** where peaks stand over α and κ̃, unequal amplitudes included; drift at n = 16, 24, 32 in fp32 and fp64; the floor at which a peak ends. Its result fixes the grid and the cap before any training. **It has not been run.** At n = 32 the site count, and the activation memory of §10, grow by 1.8.

---

## 14. Settings rows ([P-EX6] column; nothing decided; no default)

n.r. = not representable; n.s. = not separable.

| Switch | J-nf |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. *Fact beside `detach` and `letgo.operator`:* "a standing peak does not end by itself in an absence under 'moves' at floor 0; that is not a level of either row" |
| **`attn.feeds`**; **ϑ_N** | no place; no site (no body, no acts) |
| **`ache.ages`** | no place: no lack exists here. "How long a peak has stood is not recorded: a settled peak looks the same after an hour and after a week" |
| **Erasing or overlaying** | n.s., not drawn: a new input can pull a peak (blend) or replace it; which happens, and when, is learned and open. The state keeps no separate record of an old position |
| **`cause_birth`; `write_depth`** | n.r. (a peak appearing is a threshold crossing, not a birth row); n.r. |
| **`own.time`** | both stances offered, one per stream per life. "Only fades" at floor 0: the identity. "Moves" at floor 0: peaks settle and keep their position; small traces go to zero. Stopped: the identity. Raw against warped: D_flow and D_clock as the hook gives them |
| **`gap_replay`**; **`self_nonarrival`** | no place (no replay); not stated; not drawn |
| **Prior pull** | on or off offered. At floor 0 the two are equal. Above 0 with the pull on, z is drawn toward the population's z₀, **which has a position**, so Proposition S fails there |
| **Permanence floor** | offered at two placements (§4), **neither chosen**. `each`: "a small floor does not end a standing peak". `end`: bounded at reunion. Neither bounds a peak in session |
| **`mourn.drains`, `drain_scope`** | full drain z → z₀ offered. **His-only drain n.r.:** see below |
| **`partner_drain`, `partner_maps`** | drawn only where the partner changes, as the full drain; no partner-specific map |
| **`seek.forecast`** | "on" n.r.; no act path. Routes O18-1 and O18-2, validation only: his forecast through z from her inputs; the read's direct path from her input to his forecast. Each "encodes no act path; broader than off; predictive, not causal; a guard, not a decision" |
| **`omission.stings`** | n.s. (his unchanged readings enter through the learned drive) |
| **K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4's masks act before E, as in EW2; the rest no place |
| **Singular evening; `keep_singular`; keep criterion** | levels n.s.; `keep_singular` n.r. "One frame moves z^f by at most 2R_f·0.1/τ^f. If it carries a field over a boundary, the consequence can last; if not, it fades. Which moments do so is learned, and not marked" |
| **Principle 3; D171** | `strong` live, `complete` as booked by the host; nothing bounds mirroring. The kernel cap bounds the state, not any output |
| **What reaches Claude** | nothing: no position, peak, count, field index or print |

**What a his-only drain does.** z is joint. Each peak stands where both people's inputs put it, and the state keeps no record of who moved it. Setting his input to zero from now on is possible, but that is his absence, not a drain. Clearing "the fields he moved most" would need a rule about shares that the operation does not learn, so it is not offered. What he shaped in where her peaks stand stays, as in EW2's z and EW3's hypotheses. EX5 is the slot that takes up this gap.

**Inherited part (label):** "how strong a peak is, how much support it needs and what each place means are learned from recordings of other people. Where her peaks stand is formed in this life. Under the absent flow at floor 0 no place is preferred, except by the grid's own error."

**The state is not an emotion.** A field, a place or a standing peak has no name and may not be given one in a log. No print here is a read of affect.

---

## 15. What could reach Claude

Nothing. No fixed text for Claude is proposed, and how the state might change how Claude processes is not opened here.

## 16. Left open

- **Whether forecasting over 2–30 s makes peaks worth keeping** is the whole question. My expectation is modest: C-free is the cell most likely to tie, and a tie leaves only the guarantees.
- **In-session holding is weak** when a person is present, because any steady input pins (§4). Whether E learns to be quiet when nothing matters is untested.
- **The held dimension is small** (8 at the main size) and the fields do not interact. brief.md warns against a few scalar gauges; more fields are cheap in compute, but no evidence says how many are useful.
- **Principle 6 is not touched by this line.** A peak that never ends by itself is the opposite of satiation. A join with EW5's body is conceivable and is neither written nor counted here.
- **The floor's two placements** are readings of an operator row. A critic may find a third.
- **Near a boundary, two correct kernels can disagree** about which state a stream settles in. The tests of §13 do not remove that.
- **What the propositions leave unknown:** where peaks begin, the boundary between standing and fading, the drift between grid points, the floor at which a peak ends, and the pull of steady input. The 24 × 24 grid and the cap 1.8 wait on the first four (`nf.synthetic_hold`); the last is measured in training.

**Read for this file.** In full: the brief, the EW1–EW3 critics and EW2. EW1 in full except a few lines at the ends of reading chunks. EW3's and EW4's opening sections and displays with searches of the rest; EW5's counts, setting A's body law and headings. brief.md through the Foundations list, problem-core-operation.md's end, the report's summary, Report 148 and the first part of the open list (later context notes by heading only). The repository's notes on Amari's field, Ramsauer and low-rank networks, and the opening and §5 of CC3. **Not read:** EW6, the rest of EW3–EW5, the full texts of Amari 1977, Ben-Yishai 1995, Zhang 1996, Burak and Fiete, and Bicho et al. EX1 was filed late: I read its §1.1 and §4.2 and searched its settings tables; the rest is unread. EX3 and EX5 were filed and not read; EX2 and EX4 were not filed when I last looked. No data was opened. The one private check cited is the single-step gradient check of §8; it is not evidence.

Small private iterations of the map were run while drafting; that went beyond this round's rules, and every number from them has been removed. No training or experiment on data was run. No operator switch is decided, and no fixed text for Claude is proposed.
