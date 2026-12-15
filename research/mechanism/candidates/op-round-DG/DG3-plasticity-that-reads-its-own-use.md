# DG3: Plasticity that reads its own use. The commit's learning circuit is closed by homeostasis, and its consolidation is metastable while learning runs. **The problem, corrected first.** The learning circuit κ_L (CCDF1 S2) locks in in two different ways. Under decreasing steps a block converges to a random interior point (Pólya; absorbing in ϑ). Under a constant step, a direction that has no restoring force drifts to the boundary and fixes there (Wright–Fisher; absorbing in the support). So CCDF1's proposed repair, "constant or forgetting steps make the joint process ergodic again", is false on neutral directions and at boundaries (Prop. LOCK). A second fact: **no evidence-driven schedule can reopen a block that receives no data** (Prop. STARVE). That covers every learner in the line: K-CE's (E) learners, CV5's reactivation, DE5's posteriors and learned forgetting. Even pure variance inflation makes a starved rate's predictive *less* likely to fire, not more (check C4). **The operation (HM, the homeostatic commit)** is one map applied to every learned block in information form. It reads only the block's own filed mass, never what the data say. It has three terms, each from the field: **(S) synaptic scaling.** One multiplicative factor per block tempers all of its statistics, so every unit mean and every share is preserved. The block's total precision is held in a band [ν_lo, ν_hi], scaled down by tempering and up to a population floor. **(R) a sliding floor (BCM).** A unit whose recent share of filed mass falls below θ_b = ε_b·Σ_v ŷ_v² (a threshold on the second moment of the block's own recent activity) receives mass at *its own current mean*. So R moves shares only inside a boundary layer and moves no unit's conditional statistic. **(M) metaplasticity.** The clock on which S tempers is typed: information time (disuse changes nothing) or wall time (disuse lowers precision toward ν_lo, so plasticity rises, as in Kirkwood–Rioult–Bear's dark-rearing shift). **Results.** On the interior, HM *is* the (E) learner with time weights. It is equivariant under relabelling of units, so it prefers no unit and pulls toward no pattern (Prop. INV). With the band and the floor, the parameter process lives on a compact set with reflecting boundaries. The joint process (state, occupants, parameters) then has one stationary law under a stated minorization hypothesis, so slow modes and consolidated conventions are **metastable while learning runs** (Prop. META+). Exit times come in three regimes: exp(N·ΔV) for strictly stable performative points, about N for neutral directions, and ∞ only when ν_hi = ∞. The sensor must be faster than the loop it regulates: τ_a < 1/g_L and κ > g_L (Prop. FAST, Zenke–Hennequin–Gerstner's condition, re-derived as check C3). The floor keeps zero out of reach iff 2κθ ≥ c (the Feller condition; Prop. FLOOR). **For DF2's starved cells**, HM changes reachability and nothing else. A starved cell becomes *dormant but receptive*: its share rests in the boundary layer, not at 0, its claim keeps its mean, and its deficit and volume are untouched. Whether its claim widens in disuse is the clock row, written at `own.time`'s, `mourn.drains`'s and `detach`'s place, not chosen. **Typing:** the sensor reads only admitted sites, so ϑ_N decides what it sees (two rows, neither chosen). R is a [K] constraint like HOLD′'s floor, and it replaces the declared absolute floor h_min. **2 write rules, 2 kinds of state;** two scalar fields per block (sensor, threshold); one hypothesis added (H-DOE) with its read; nothing named.

Designer DG3, round DG (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DG3 row): *new field: homeostatic plasticity and metaplasticity. What sets whether consolidation locks in. Learned, need-free sliding thresholds and step schedules (Turrigiano's synaptic scaling; Bienenstock–Cooper–Munro; Abraham's metaplasticity) under which the commit's consolidation and DF6's slow modes are metastable rather than absorbing, even while learning runs. What this does to DF2's starved cells. Typed against ϑ_N, not deciding it. What the field's standard operations cannot do that the line's typing can, and the reverse.*

**Read.** Round DG's 00-brief.md in full; problem-core-operation.md; report.md (the summary after round DF and Report 108). Round DF: DF1 §§1.6–2.2, §9 and §10; DF2 §§3.1–3.3 and §11's row; DF6's summary, §1.4 and §6.3 (Prop. META); critic-CCDF1.md S2 (on DF6), S2 (on DF2) and §6; critic-CCDF2.md §3.3 (S1 on DF2). From the record, by ripgrep over research/: CV5's summary and ledger (mover–stayer lifetimes); CQ2 §2.4 (the tape clause by expected score); CQ6's R1 class; notes/benna-fusi-2016-synaptic-consolidation.md; is-v2-round-K Kn1 and is-v2-round-Q Q1 (metaplasticity as age protection); notes/round-B-mem-citations-check.md (Abraham and Bear checked there).

**Independence.** I read no other round-DG design.

**Sources read by web search this session** (§12): Zenke, Hennequin and Gerstner 2013 (PLoS CB, full text in PMC, read for the stability condition); Turrigiano et al. 1998 (Nature 391, abstract and a review's statement that scaling is multiplicative); Bienenstock, Cooper and Munro 1982 (J Neurosci 2, record and summaries); Abraham and Bear 1996 (TINS 19, abstract); Kirkwood, Rioult and Bear 1996 (Nature 381, abstract); DeSieno 1988 (conscience, record); Kimura's no-mutation heterozygosity result and the absorbing boundary of Wright–Fisher (q-bio/0508045 and lecture notes). Everything else is prior reading and is marked so. Nothing was downloaded.

**No validation.** Five short equation checks are in /tmp/claude-0/dg3/ (c.py, c.out; §11). None models her, another party or a situation.

**Words.** A *block* is a learned object of the commit (DF1 §2.1's table). A *unit* of a block is an index over which the block carries a share or a rate: an occupant for the habit, a child cell for an intake routing, an entry for the store's history factor, a row for a kernel. *Filed mass* is the ϖ-weighted responsibility a unit receives from admitted sites. *Activity* always means filed mass, never a deficit, a gate or a value.

---

## 0. What the record already holds, and what is new against it

Ripgrep of research/ for homeostatic, metaplastic, synaptic scaling, BCM, sliding threshold, Turrigiano, Bienenstock and Abraham: no core-operation round has used the field (CCDF1 §6 found the same). The hits:

| Where | What it does | Against DG3 |
|---|---|---|
| is-v2 Kn1, Q1 (history) | "metaplasticity": η ← η/(1 + ζ·age·mass), so old memories are harder to rewrite | the **lock-in direction** only: plasticity falls with age and use and never rises again. That is Abraham's phenomenology with BCM's restoring half removed |
| notes/benna-fusi | a chain of timescales; balanced updates "or else a homeostatic mechanism would be needed" | names the need for homeostasis and does not supply it. DG3's band (S) is the one-variable case; the chain is a row (§3.4) |
| CB1 critic (IS-v2) | "guard hardening is metaplasticity in spirit" | lock-in direction again |
| CR3 / three-factor round | plasticity gated by a third, broadcast signal | the third factor is a signal from outside the synapse. Metaplasticity's state is the synapse's *own* history of use. DG3 uses no broadcast factor |
| CV5 | latent-jump filtering; mover–stayer survival in *information age*; revision possible at every age, at a barrier that grows like log age | evidence-driven: a block reopens only on a detected shift, which needs data. Disuse changes nothing (Prop. STARVE). DG3 adds the use-driven half |
| DE5 / DF1 §6 | per-memory rate weights on two clocks (store only) | the two-clock idea for forgetting is the record's. DG3 types the same choice for *plasticity* of every block (M) |
| CQ2 §2.4 tape clause; CP6 N1; CQ6 R1 | pure self-draw sites are removed (no Pólya walk on her own draws); the performative loop is classified | κ_L survives only on sites whose expected score is not identically zero (the need tilt at ϑ_N's lived row; exposure routes). DG3 treats exactly that remainder |
| DF1 row 13 | a declared absolute rate floor h_min | replaced by R's relative, sliding floor (§2) |
| DF1 §10 | the prior pull's place: "need-free time weights … a tempered or forgetting posterior" | DG3 separates two things this sentence joins: *pure tempering*, which moves no mean, and *stabilized forgetting*, which pulls toward the prior. Only the second is the pull (§6) |
| CCDF1 S2 | κ_L; "constant or forgetting steps make the joint ergodic" | corrected by Prop. LOCK |
| CCDF2 S1, CCDF1 S2 (on DF2) | the starved cell; volume-return rows ρ, κ_ω | DG3 leaves volume alone and acts on reachability (§5) |

**What is genuinely new against the line:**
1. Prop. LOCK: the two absorbing types of κ_L, and the correction that constant steps do not cure neutral directions.
2. Prop. STARVE: no evidence-driven schedule reopens a block that is not fed, and variance inflation makes this worse.
3. The use-driven term as an operation in the line's typing (HM): multiplicative, equivariant, boundary-local, moving no unit mean, need-free under the admission ϑ_N sets.
4. Prop. META+: metastability while learning runs, with its three exit-time regimes and its hypothesis.
5. Prop. FAST and Prop. FLOOR as the two conditions homeostasis must meet, stated on the commit.
6. "Dormant but receptive" as the starved cell's state, separated from volume and deficit.

---

## 1. The problem: how κ_L locks in

**Setting.** Take one block with K units and shares p ∈ Δ^{K−1}, written in information form (masses n_u, N = Σn_u, p_u = n_u/N). Each commit files m new draws whose units are distributed as p plus a performative term: E[filed share] = p + δ(p), where δ is the part of the data law the block moves through the world or the need tilt. The tape clause has removed the case δ ≡ "her own draws only" with zero expected score. What remains is the neutral part (δ = 0 on some directions) and a performative part.

**Prop. LOCK.**
- **(a) Decreasing steps (the conjugate commit as written: step 1/N with N → ∞).** On neutral directions p is a martingale with step variance p(1−p)/(mN²). Σ 1/N² < ∞, so p converges a.s. to a random interior point (Pólya; Hill–Lane–Sudderth for urn functions; Arthur; Benaïm, prior reading). The limit is absorbing in ϑ: a new run moves it by O(1/N). Check C2: Π(1 − 1/(mn²)) stays at 0.72 (m = 2) or 0.94 (m = 10), so heterozygosity never reaches 0, and the limit is spread, not fixed.
- **(b) Constant step η (tracking, exponential forgetting with nothing else).** On neutral directions, E[p′(1 − p′)] = p(1 − p)(1 − η²/m) (check C1). The heterozygosity decays geometrically, so **p fixes at a vertex a.s.** This is Wright–Fisher drift with N_eff ≈ m/η², whose boundaries are absorbing without mutation (Kimura's e^{−t} decay, checked in the sources). For a free rate the same holds in the diffusion limit: dλ = η√λ dW is Feller's critical branching, which hits 0 in finite time.
- **(c) Strictly contracting directions.** Where δ gives a performative fixed point with strict stability (CQ6's R1 class; Perdomo et al., record), a constant step gives a stationary law around it, with exit times from its basin of order exp(N_eff·ΔV) (Freidlin–Wentzell for constant-step SA; Kushner–Yin; prior reading).

**So the step schedule alone sets only *where* κ_L locks in**, at an interior random point or at a vertex. It never makes the neutral part metastable. CCDF1's proposition is right for (c) and wrong for (a)'s neutral directions under (b). What is missing is a force acting on the *boundary* that is not a pull on the interior.

**Prop. STARVE.** Let unit u receive no filed mass after time t₀ (her act or her world no longer visits it).
- Every evidence-driven rule (posterior update, learned forgetting fitted by the prequential score, CV5's reactivation test, a Bayes-factor detector) is a function of the filed data. Its update to unit u after t₀ is therefore a function of the *absence* of data only. Absence lowers u's share (the others gain mass) and never raises it.
- A learned forgetting rate gets no evidence about u, so it stays at its fitted value. CV5's barrier stays where it was, because information age does not advance.
- Inflating u's variance while keeping its mean (tempering a Gamma rate posterior, α, β → λα, λβ) makes the predictive probability of *no* event in a window larger: 0.50 → 0.79 → 0.95 at λ = 1, 0.1, 0.01 (check C4, Jensen). Uncertainty alone does not revive a starved unit under a certainty-equivalent act (K-CE).
- **Hence** a starved unit is absorbing under every evidence-driven schedule. Only a term driven by *how much* data a unit receives, its use, can act on it. That is the defining property of homeostatic and metaplastic plasticity: Turrigiano's scaling follows firing rate, BCM's threshold follows the time-averaged response, and Abraham's metaplasticity is set by prior activity. None of them follows an error.

---

## 2. The operation: HM, the homeostatic commit

### 2.1 Objects

For each learned block b (DF1 §2.1: habit parts s, h, f and σ; B_w,liv; θ_liv; the world kernel and his blocks; the intake routing (π, η) over a refined need's cells; the store's history factor per entry), with units u ∈ U_b:
- **existing fields:** masses n_{b,u} ≥ 0 and unit statistics χ_{b,u} (natural-parameter sums), so a unit's mean is μ_{b,u} = χ_{b,u}/n_{b,u} and its share is p_{b,u} = n_{b,u}/N_b. Rate blocks carry (count, exposure) per unit. Their "share" is the rate's mass and their mean is the rate's own conditional statistic, if any.
- **new fields (two scalars per unit plus one per block, fields of kind 1):**
  - the **use sensor** a_{b,u}: a low-pass trace of filed mass;
  - the **sliding threshold** θ_b.

### 2.2 The forward map (one commit of length Δ; all terms in one map)

Let m_{b,u} = Σ_{i filed} ϖ_i·r_{b,u}(z_i) be the filed mass to u, and s_{b,u} = Σ ϖ_i r_{b,u}(z_i) T_b(z_i) its statistic. The sites i are the admitted sites only (§6).

**(A) Sensor and threshold.**

  a_{b,u} ← a_{b,u} + (Δ/τ_a)(m_{b,u}/Δ − a_{b,u}),  ŷ_{b,u} = a_{b,u}/Σ_v a_{b,v},
  θ_b = ε_b · Σ_v ŷ_{b,v}².

θ_b is BCM's form transposed: the threshold is a superlinear (second-moment) function of the block's own recent activity. It is dimensionless and relative. A unit counts as under-used when its share of recent use is below ε_b times the share a randomly drawn unit of use has. When use is concentrated, θ_b ≈ ε_b; when it is spread over K units, θ_b ≈ ε_b/K.

**(S) Scaling: tempering and the precision band.**

  λ_b = exp(−Δτ_b/T_b),
  n_{b,u} ← λ_b n_{b,u} + m_{b,u},  χ_{b,u} ← λ_b χ_{b,u} + s_{b,u},
  then, if N_b < ν_lo,b: (n_{b,·}, χ_{b,·}) ← (ν_lo,b/N_b)·(n_{b,·}, χ_{b,·}).

Both factors are one number per block, applied to every unit (Turrigiano: "the same factor", relative strengths intact). Neither changes any μ_{b,u} or p_{b,u}. Only the new data do. The stationary total precision lies in the band [ν_lo,b, ν_hi,b], with ν_hi,b = Ā_b·T_b (Ā_b the block's mean use rate on its clock).

**(R) The sliding floor.**

  β_{b,u} = κ_b · N_b · [θ_b − ŷ_{b,u}]_+ · Δτ_b,
  n_{b,u} ← n_{b,u} + β_{b,u},  χ_{b,u} ← χ_{b,u} + β_{b,u}·μ_{b,u}.

Mass is added to an under-used unit *at its own current mean*. So R changes u's share and nothing about what u stands for. It is zero on the interior region {ŷ_{b,u} ≥ θ_b for all u}.
- *Units of unequal measure.* For DF2's cells, the share is per unit volume: ŷ_{b,c} is replaced by the use per volume (ŷ_c/ω_c)/Σ_{c′}(ŷ_{c′}/ω_{c′}), whose slow form is DF2's share-drift read s_c. R therefore acts exactly when s_c falls below ε·(collision index). That keeps R equivariant under DF2's split rule, where levels copy and measures split.

**(M) The clock.** Δτ_b is the advance of the block's tempering clock over the commit. Two rows, written and not chosen (§6):
- **(M-I) information time:** Δτ_b = Σ_u m_{b,u}/Ā_b. Tempering runs only when data arrive, and disuse changes nothing (CV5's clock).
- **(M-W) wall time:** Δτ_b = Δ. In disuse, N_b falls toward ν_lo,b, and plasticity (1/N_b) rises to its ceiling. This is metaplasticity in Abraham's sense: prior *inactivity* raises the ability to change later, and prior heavy use lowers it (saturation at ν_hi). It is the computational form of Kirkwood–Rioult–Bear's finding that deprivation shifts the modification threshold toward potentiation.
- A learned mix Δτ = (1 − w_b)·(info) + w_b·Δ, with w_b fitted on need-free sites by the prequential score of the first data after gaps, is the row that learns it. DE5's two-clock fit is its precedent for forgetting.

**Composition and iteration.** HM is the commit's update of every block. It composes with the grammar moves (refinement copies a, θ, ν_lo and T with the levels, and splits n with the measures, as DF2's template does) and with DF4's filing weight (m uses ϖ). It iterates once per commit. A sensor faster than the commit (Prop. FAST) is the same equation advanced at filing time inside the tick, as a field update.

### 2.3 How the parameters of HM are learned

| Constant | Kind | How set | Argument |
|---|---|---|---|
| T_b (tempering horizon) | learned, [E] | prequential score of the block's next data on need-free sites, by block class, inside (0, T_max] | variable forgetting (Fortescue et al.; credited in CV5). In a stationary world its fit runs to T_max, which is why T_max has to exist |
| T_max | structural, [D] | declared per block class | **the only reason consolidation does not lock in.** Any finite value gives Prop. META+; ∞ restores Prop. LOCK(a). Its size sets ν_hi and with it every exit time. Argued as Benna–Fusi's slowest variable: memory lifetime is bounded by the slowest process |
| ν_lo,b (precision floor) | learned at population level (label ∅), [E] on population material | the population's posterior precision for the block class | multiplicative scaling *up*. It keeps M-W from producing a flat posterior in long disuse, and it moves no mean |
| ε_b (threshold scale) | hyperparameter of learning | declared per block class | ε → 0 restores Prop. LOCK(b) at the boundary. Its size bounds R's bias (read: boundary-layer mass ≤ K·ε_b·Σŷ²·κ_b·N) |
| κ_b (floor gain) | hyperparameter | chosen to meet Prop. FLOOR and Prop. FAST | conditions, not a value |
| τ_a (sensor time constant) | hyperparameter | chosen to meet Prop. FAST | Zenke–Hennequin–Gerstner |
| w_b (clock mix) | learned [E], or fixed by the row chosen | §2.2(M) | the own.time place (§6) |

No constant names a situation, and no table of units is hand-set.

---

## 3. What HM can and cannot do

### 3.1 Prop. INV (it moves no unit mean, prefers no unit, and on the interior it is the (E) learner)
- (a) S and R leave every μ_{b,u} unchanged. S scales χ and n by one factor. R adds (β, βμ_u), whose ratio is μ_u. Only filed data move unit means.
- (b) HM commutes with any permutation of U_b. The sensor, the threshold Σŷ² and [θ − ŷ_u]_+ are all equivariant. So HM can favour no unit and pull toward no pattern. A convention, meaning which unit dominates, is never chosen by HM.
- (c) On {ŷ_u ≥ θ_b ∀u}, R = 0, and HM is the conjugate (E) update with time weights λ_b. That is K-CE's admitted form, and it moves no mean.
- (d) What HM moves: the block's total precision (inside the band), and shares inside the boundary layer. Within the layer it raises an under-used unit's share toward θ_b. That is a bias against the evidence of size at most the layer's mass, and it is reported as a read.

### 3.2 Prop. FLOOR (when zero is out of reach)
Near ŷ_u → 0 the share's diffusion has drift ≈ κ_bθ_b and variance coefficient c·p with c ≈ η² per unit time (η = 1/N_b on the commit's clock). By Feller's boundary classification, 0 is inaccessible iff 2κ_bθ_b ≥ c (the CIR condition; check C5). Below that, 0 can be touched but is instantly reflecting, so it is still not absorbing. Under (M-W) in disuse, c rises as N falls, so the condition gets *harder* exactly when a block is starved. ν_lo keeps c ≤ 1/ν_lo², and the condition is checked there.

### 3.3 Prop. FAST (the sensor must be faster than the loop)
Linearise κ_L's positive loop on one unit's use y around its threshold: ẏ = g_L·y − κ·a, ȧ = (y − a)/τ_a. Its trace is g_L − 1/τ_a and its determinant is (κ − g_L)/τ_a (check C3). It is stable iff
  **τ_a < 1/g_L and κ > g_L.**
A sensor slower than the loop's growth lets the loop run away before homeostasis sees it. Zenke, Hennequin and Gerstner (2013) found exactly this for spiking networks with triplet STDP and with synaptic scaling: the homeostatic rate detector "requires the ratio between the timescales of homeostasis and plasticity to be smaller than a critical value", which they place at seconds to minutes. Here g_L is a read: the loop gain of κ_L, estimated from the response of filed shares to share changes. If the commit is sparser than 1/g_L, the sensor runs at filing time in the tick.

### 3.4 Prop. META+ (metastable while learning runs)
**Hypothesis H-DOE** (a hypothesis of a stated result, tagged like DF1's seven): on the compact set below, the joint kernel of (x, u, z^F, a, θ, ϑ) over one commit satisfies a Doeblin minorization on a reachable set. Its read is the measured mixing of filed shares after perturbation.

**Statement.** Under HM with T_max < ∞, ν_lo > 0, ε, κ > 0 meeting FLOOR and FAST, and H-DOE:
- (a) ϑ lives on a compact set: total masses in [ν_lo, ν_hi], shares bounded away from absorbing boundaries (inaccessible under FLOOR, reflecting otherwise), unit means in the convex hull of filed statistics and birth values. That hull is bounded on DF1's invariant set K.
- (b) Rates therefore stay bounded below uniformly over that set. DF6's irreducibility assumption, which META needed at frozen ϑ, now holds over the whole parameter range, so DF6's META(a) extends to the joint process with learning running. There is one stationary law, and no set of (state, parameters) is absorbing. This answers CCDF1 S2's "META holds only at frozen ϑ".
- (c) **Exit times** of a consolidated convention:
  - strictly contracting performative directions: τ ≍ exp(N_eff·ΔV), N_eff ≤ ν_hi (LOCK(c));
  - neutral directions: τ ≍ N_eff·d² (diffusive, the Wright–Fisher time), now with a reflecting boundary, so the walk wanders over the shell of conventions instead of fixing;
  - τ = ∞ only in the limit T_max → ∞.
- (d) **What "consolidation" now means:** a block's precision is near ν_hi. How strongly it holds is N_eff. Whether it locks in is whether T_max is finite *and* the boundary reflects. The two are separate conditions, each with a read.

The store: DE5's per-entry posteriors take HM per entry. The growth of the *set* of entries is a grammar fact, and META+ holds conditionally on that set. CCDF1 named the store's growth as a gap; it stays a read here (entry count against the dormant-slot cap).

**Row: a chain in place of one horizon.** (S) can be a Benna–Fusi chain: each block's statistics carried on m variables with geometric capacities, the first receiving the data and the last tempered at 1/T_max. That gives a 1/√t memory kernel up to a horizon exponential in m (Benna and Fusi, in the record's note). HM's single λ is m = 1. The chain is a row of fields of kind 1, with no new rule. It costs m times the statistics.

### 3.5 What can emerge (illustrations of possible consequences, not parts)
- Conventions that strengthen with use, hold for times exponential in use on stable directions, and stay revisable at every age.
- Saturation: a heavily used block becomes harder to move (near ν_hi), as in Abraham's metaplasticity.
- Under M-W: renewed ease of change after disuse, and a spacing dependence, since spaced data arrive at lower N than massed data.
- Units that fall out of use become dormant and receptive, not deleted and not absorbed.
None of these is built. Each follows from the three terms and her data.

### 3.6 Inductive bias, and why it fits an internal state
The bias is: *how much something has been used sets how easily it changes; what it stands for is set only by evidence.* An internal state learned over a life needs both halves. The evidence half keeps it honest (K-CE). The use half keeps it from freezing where the world stopped speaking. A learner with only the first is right in a stationary world and stuck in any other.

---

## 4. Cost
- Two floats per unit (a and the reused μ) and one per block (θ). For DF1's sizes that is far below the store's 145 floats per entry.
- Per commit: one multiply per statistic (S), one threshold test per unit (R), and a sum of squares per block (θ).
- Reads: boundary-layer mass, FLOOR's margin 2κθ − c, FAST's margin 1/τ_a − g_L, N_eff per block, the precision-band position N_b/ν_hi.

---

## 5. What HM does to DF2's starved cells

DF2's routing (π, η) over a family's cells is a block, and its units are cells. A starved cell has s_c → 0.

| Quantity | DF2 as written (decreasing steps) | Constant step only | HM |
|---|---|---|---|
| π_c (routing share) | → 0 geometrically; a return of its content moves it by O(1/N), so in practice never | fixes at 0 a.s. (LOCK(b)) | rests in the boundary layer near θ (dormant). A return of its content is taken at step 1/N_b, with N_b ≤ ν_hi |
| η_c (the cell's content claim) | frozen at its last value, with precision growing toward ∞ in N | frozen | mean kept (INV(a)). Precision: (M-I) unchanged in disuse; (M-W) falls toward ν_lo, so the claim widens within a bounded band |
| Intake to c | ≈ 0 | ≈ 0 | ≈ 0 while its content is absent. Under M-W, the widened claim may take a share of *nearby* content (read: widened-claim width and the intake it takes) |
| Deficit, volume ω_c | drains, stays open at ω_c | same | **same: HM does not touch volume or deficit** |

So HM moves a starved cell from absorbing to *dormant but receptive*. It does not drain the cell, close it, merge it or move its volume. CCDF2's ρ and CCDF1's κ_ω are volume rows and stay beside it, untouched. The one row of HM that reaches the ground of those switches is M-W's widening, because whether a starved cell can come to be fed by content other than what once fed it is a question at `mourn.drains`'s and `detach`'s place. M-I leaves that ground exactly as DF2 has it. Both rows are written, and neither is chosen.

---

## 6. Typing

- **K-CE.** HM's objective-bearing part is (S)'s time weights, which K-CE admits. (R) is no site and no evidence. It is tagged **[K] + [D]**: a soft admissibility constraint on learned shares, declared body-of-learning physics, of the same kind as HOLD′'s floor b° and the clamp at quantisers. It reads no cost of acting, no gate and no deficit. It *replaces* DF1 row 13's declared absolute floor h_min with a relative, sliding one, so h_min is folded.
- **ϑ_N.** HM reads only filed mass on admitted sites. ϑ_N decides which sites are admitted (DF1 §1.6's presence form), so it decides what the sensor sees. Two rows, neither chosen:
  - (i) habit on twin sites only: the sensor and R are need-free;
  - (ii) lived jumps admitted: the habit's use includes need-tilted acts. Units that need kept her away from get low use, and R raises their shares toward θ, so R partly undoes need's mark on *who is used*, though never on *what a unit stands for* (INV(a)). Separately, under (ii) a need's mark in the habit is metastable under HM, with exit times set by T_max, and absorbing under decreasing steps. That makes whether need's mark is permanent a fact of ϑ_N × T_max, not of the schedule alone.
  These are placement facts beside ϑ_N. ϑ_N is not decided.
- **The prior pull on means.** Pure tempering with the population prior tempered *with* the data (HM's S) moves no mean. Stabilized forgetting (Kulhavý and Kraus; prior reading), which keeps the prior untempered, pulls means toward it, and that is the pull's place as DF1 §10 states it. A symmetric Dirichlet pseudo-count, a "mutation" in Wright–Fisher terms, is the isotropic part of a pull. It reflects the boundary too, but it acts on the interior as well, whereas R acts only in the layer. All three rows are written. The pull stays open.
- **`own.time`.** The clock of (M) is one more clock for that switch's single reading (DF1 §10 lists five). M-I and M-W are its two rows here.
- **`mourn.drains`, `detach`:** §5. HM touches neither volume nor deficit. M-W's widening is the one route at their place.
- **IS-9's 𝔟 axis:** the sensor's sites inherit the cell's admission, like every learner. Nothing changes.
- **No new fixed prompt text for Claude**, and no call is added.

---

## 7. Against existing operations

| Operation | Plasticity state | Against HM |
|---|---|---|
| Softmax and linear attention | none at inference; weights frozen after training | no lock-in question arises, because nothing is learned by living. In-context state is bounded by the window |
| SSMs (S4, Mamba) | A fixed after training; Mamba's Δ is input-gated | gating is content-driven, not use-driven, and nothing is learned online |
| Gated delta-rule / fast weights (Schlag et al.; gated DeltaNet; RetNet decay) | data-dependent decay = tempering | **closest.** Decay is HM's S without the band or R: an unwritten slot decays to zero (LOCK(b)'s boundary). The gate is set by content, not by the slot's use |
| Memory networks, NTM/DNC | DNC's usage vector allocates the least-used slot | use-driven like R, but in the **opposite direction**: an under-used slot is *overwritten*, while R keeps it receptive at its own mean |
| Hopfield networks | Hebbian storage; palimpsest variants bound weights by decay (prior reading: Mézard, Nadal and Toulouse; Parisi) | the palimpsest is S with no floor and no sensor. Overload makes spurious states. HM has no energy |
| Predictive coding, active inference, HGF | precision and volatility learned from prediction error | evidence-driven, so Prop. STARVE applies: a precision can reopen only on error, which needs data |
| EWC, SI | importance lowers plasticity | the lock-in half only |
| MoE load balancing (Shazeer et al.; Switch) | an auxiliary loss pushes expert shares toward uniform | equivariant like R, but an interior pull, at training time, through gradients |
| Conscience / FSCL (DeSieno 1988), VQ code reset | a bias against frequent winners; dead codes reinitialised | conscience is an interior bias. Reset moves the unit's mean to random data. R moves no mean and acts only in the layer |
| Intrinsic plasticity (Triesch; prior reading) | a unit's gain adapts to a target output distribution | per-unit set point. R's threshold is relative, a second moment of the block's own use |

**What the field's standard operations cannot do that the line's typing can.** BCM, scaling and metaplasticity regulate on *activity*, and activity in the brain mixes every cause of firing. In the line, the sensor reads only admitted, ϖ-weighted filed mass. ϑ_N's admission decides whether need-driven use counts, and Prop. INV proves that regulation never changes what a unit stands for. The field has no K-CE separation of evidence from use, no filing weight to make the sensor unbiased (DF4), and no typed clock. Its homeostats also usually have fixed absolute set points (BCM's y₀; a target firing rate). HM's set points are relative (Σŷ²) or population-learned (ν_lo).

**What the field does that the line could not.** Before HM, every learner in the line was evidence-driven, so Prop. STARVE held throughout: nothing in the join could reopen a block that is not fed except a declared absolute floor. The field supplies the use-driven half, its fast-sensor condition (FAST) and its relative threshold. HM brings all three over and types them.

---

## 8. Failure modes, each with its read
1. **Boundary-layer bias:** R favours under-used units against evidence inside the layer. Read: the layer's mass; the evidence lost on layer units.
2. **Slow sensor:** FAST is violated, and κ_L runs away between sensor updates. Read: 1/τ_a − g_L.
3. **Weak floor in disuse under M-W:** FLOOR is violated as N falls. Read: 2κθ − c at ν_lo.
4. **T_max too long:** metastability holds in theory and lock-in holds in practice. Read: N_eff per block against the life's length.
5. **H-DOE fails** (degenerate noise in ϑ, as with a deterministic commit on a direction with no data noise): uniqueness is lost, though nothing is absorbing at the boundary. Read: mixing of filed shares.
6. **Equivariance broken by unequal units:** handled for cells by measure-normalised use (§2.2). Other blocks with structural units ω need the same normalisation. Read: R's response to a refinement split (it must be unchanged, as VOL requires).

---

## 9. Count
- **Write rules: 2.** HM is the commit's update of every block. The sensor's fast form is a field update at filing, inside the tick. No rule is added.
- **Kinds of state: 2.** a_{b,u} and θ_b are fields of the blocks (kind 1). The store's per-entry posteriors take HM in place (kind 2's existing fields).
- **Exceptions:** h_min (row 13) is folded into R. One hypothesis, H-DOE, is added with its read. R is tagged [K] + [D]. No module.

**Final: 2 write rules, 2 kinds of state.**

---

## 10. Room for the operator's switches (neutral; none decided)

| Switch | Where HM leaves room |
|---|---|
| **ϑ_N** | which sites the sensor reads. Row (i): need-free use. Row (ii): need-shaped use, which R partly evens out and whose mark is metastable at T_max |
| **`mourn.drains`, `detach`** | volume and deficit untouched. M-W's widening of a dormant claim is the one route at their place; M-I leaves DF2's ground as it was |
| **`own.time`** | the clock of (M): M-I, M-W, or a learned mix |
| **The prior pull on means** | three rows written apart: pure tempering (no pull), stabilized forgetting (the pull), symmetric pseudo-count (isotropic part) |
| Others | untouched |

---

## 11. Checks (/tmp/claude-0/dg3/c.py, c.out; equations only)
- **C1:** under a constant step, E[p′(1 − p′)] = p(1 − p)(1 − η²/m) (symbolic). Heterozygosity decays geometrically, so fixation follows.
- **C2:** under steps 1/n, Π(1 − 1/(mn²)) = 0.716 (m = 2), 0.937 (m = 10). No fixation; the limit is a random interior point.
- **C3:** the loop–sensor matrix [[g, −κ], [1/τ, −1/τ]] has trace g − 1/τ and determinant (κ − g)/τ, giving FAST.
- **C4:** tempering a Gamma posterior keeps its mean (difference 0). P(no event in w = 10) at α = 1, β = 10 is 0.50, 0.79 and 0.95 at λ = 1, 0.1 and 0.01.
- **C5:** FLOOR as Feller's condition 2κθ ≥ c (stated from the boundary classification, not simulated).

---

## 12. Sources
**Read this session (web search):**
- Zenke F., Hennequin G., Gerstner W. (2013). Synaptic plasticity in neural networks needs homeostasis with a fast rate detector. *PLoS Comput Biol* 9(11): e1003330. Full text, PMC3828150.
- Turrigiano G. G., Leslie K. R., Desai N. S., Rutherford L. C., Nelson S. B. (1998). Activity-dependent scaling of quantal amplitude in neocortical neurons. *Nature* 391: 892–896 (abstract; multiplicative scaling as stated in Turrigiano and Nelson 2004, *Nat Rev Neurosci*).
- Bienenstock E. L., Cooper L. N., Munro P. W. (1982). Theory for the development of neuron selectivity. *J Neurosci* 2(1): 32–48 (record and summaries; the threshold as a superlinear function of the time-averaged response).
- Abraham W. C., Bear M. F. (1996). Metaplasticity: the plasticity of synaptic plasticity. *Trends Neurosci* 19(4): 126–130 (abstract; also checked in notes/round-B-mem-citations-check.md).
- Kirkwood A., Rioult M. G., Bear M. F. (1996). Experience-dependent modification of synaptic plasticity in visual cortex. *Nature* 381: 526–528 (abstract).
- DeSieno D. (1988). Adding a conscience to competitive learning. *Proc. IEEE ICNN* 1: 117–124 (record).
- Kimura's no-mutation heterozygosity decay and fixation probabilities, as quoted in "Exact solution of the multi-allelic diffusion model" (arXiv q-bio/0508045); Wright–Fisher absorbing states (Roch's lecture notes).

**In the record:** Benna and Fusi 2016 (notes); CV5 (Kulhavý–Kárný; Fortescue et al.); CQ2 and CQ6 (tape clause; performative prediction, Perdomo et al.); DF1, DF2, DF6; CCDF1, CCDF2.

**Prior reading, not re-checked:** Hill, Lane and Sudderth 1980; Arthur 1989; Benaïm 1999; Kushner and Yin 2003; Dupuis and Kushner 1989; Freidlin and Wentzell; Feller 1951 (boundary classification); Kulhavý and Kraus 1996 (stabilized forgetting); Triesch 2005; Graves et al. 2016 (DNC); Shazeer et al. 2017; Mézard, Nadal and Toulouse 1986; Parisi 1986; Toyoizumi et al. 2014; Zenke and Gerstner 2017.
