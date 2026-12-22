# EX5: one bound code (who did what to whom, held as a sum of learned bindings in one fixed-width complex state, with a keyed drain)

Designer EX5, round EX, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EX5 row of op-round-EX/00-brief.md (new field: vector symbolic, or hyperdimensional, computing). Hosted as **[P-EX5]** on v10.8's slot interface; §14 lists what it needs from v10.9 (EX1, in parallel). **Nothing was trained or simulated, and no data was opened.**

## Count and length, first

- **Three display lines, each one assignment** (line (2) assigns the two factor weights of one sweep and the vector they share, a tuple under CCES1's R-S1): (1) bind, (2) unbind, (3) read. **One state rule** (m).
- **Convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column. Tokens by CCEH1's `len.py`, unchanged, labels included. R sym. = weak + 20; R wr. = R sym. + 83. This is a private count, not evidence.

| | Lines | Weak / R sym. / R wr. |
|---|---|---|
| **EX5** | (1) 92, (2) 129, (3) 96 | **317 / 337 / 420** |
| Nearest earlier line by its step: EQ3 (diagonal complex observer) | 100 + 76 + 109 | – / 285 / 364 |
| EW2 J-sm | 52 + 100 + 57 | 209 / 229 / 312 |
| EW3 main (equal carried state) | | 392 / 412 / 495 |
| EW4 main | | – / 467 / 546 |

- **Longer or shorter:** there is no EW parent. Against the nearest earlier line, EQ3, EX5 is **longer: +52 (R sym.), +56 (R wr.)**. Against EW2 J-sm it is **+108** on every footing. Against EW3 main it is **−75**.
- The forerunner CL1 has no display blocks the script can read, so no token comparison with it is given. By its own text it has a Bayes tick, an itemised store and up to H read hops. EX5 has none of these.

---

## The three equations

$$
\textbf{(1) bind}\qquad m_t=\bar m_0+e^{-\bar\rho\,\Delta t^{c}_t+i\omega\,\Delta t^{f}_t}\odot\big(m_{t-1}-\bar m_0\big)+\textstyle\sum_{s}u_s\odot\sum_{k}\sigma\big(w_{s,k}^{\top}\xi^{s}_t+b_{s,k}\big)\,e^{i(\Phi_{s,k}\xi^{s}_t+\phi_{s,k})},\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) unbind}\qquad a^{j}_{h,1}=\operatorname{softmax}\Big(\tfrac{\beta}{N}\Re\big[B_{1}^{\ast}\big(v_{h,t}\odot\overline{B_{2}a^{j-1}_{h,2}}\big)\big]\Big),\quad a^{j}_{h,2}=\operatorname{softmax}\Big(\tfrac{\beta}{N}\Re\big[B_{2}^{\ast}\big(v_{h,t}\odot\overline{B_{1}a^{j}_{h,1}}\big)\big]\Big),\quad v_{h,t}=\bar u_{s(h)}\odot e^{-i(\Psi_h[\xi^{\circ}_t;\,\xi^{\bullet}_t]+\psi_h)}\odot\mathrm{nrm}(m_t)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\{a^{J}_{h,1};\ a^{J}_{h,2};\ \tfrac1N\Re\langle B_1a^{J}_{h,1}\odot B_2a^{J}_{h,2},\,v_{h,t}\rangle\}_{h};\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Order at each step:** (1), then (2) for j = 1…J, then (3).

### Where-list

- **m_t ∈ ℂᴺ, N = 520:** the state, 1,040 real numbers, the same carried state as EW3's main setting.
- **s ∈ {∘, •, ×}:** which window a write reads. ξ^∘ and ξ^• ∈ ℝ³² are the encodings of the two seats' windows; ξ^× = [ξ^∘; ξ^•] ∈ ℝ⁶⁴. The three classes say only whose features entered. They are not situations or meanings.
- **k = 1…K, K = 2** terms per class. Φ_{s,k} ∈ ℝ^{N×32} or ℝ^{N×64}, φ_{s,k} ∈ ℝᴺ, gate weights w, b. All learned, all unnamed. Gate biases start at −3.
- **u_s ∈ (unit circle)ᴺ:** u_∘ = 1. u_• and u_× have independent uniform random phases, drawn at a life's birth from a per-life seed and redrawn by a drain (§3). They are not learned, and they say nothing about any event.
- **ρ̄ = r_min + πρ,** with ρ = ρ_lo(ρ_hi/ρ_lo)^{σ(·)} ∈ ℝᴺ learned, 1/ρ from 1 s to 30 days (engineering range), started log-uniform on 1 s to 1 day. π ∈ {0, 1} is the prior-pull row and r_min the floor row. **m̄₀ = πm₀,** m₀ ∈ ℂᴺ learned.
- **ω ∈ ℝᴺ** learned, one quarter started at 0, the rest at ± 2π over a period log-uniform on 2 s to 1 day.
- **Δt^c, Δt^f** = the host's `D_clock` and `D_flow`; both 0.1 s on a real frame.
- **h = 1…H, H = 6** heads, two per class; s(h) is fixed. Ψ_h ∈ ℝ^{N×64}, ψ_h ∈ ℝᴺ.
- **B_f ∈ ℂ^{N×D}, D = 64, f ∈ {1, 2}:** codebooks of unit phasors e^{iΘ_f}, Θ_f learned, shared by the heads. a⁰_{h,2} = 1/D. β > 0 learned. **J = 2** sweeps.
- **nrm(m)** = m divided by its root-mean-square modulus (floored at 10⁻⁶), the RMS-norm primitive on one vector.
- x^r (49 readings and 49 masks per seat under `strong`), E, VIB, D_θ, κ, φ(τ), Π: the host's.

### In words

- **Bind.** Each moment is turned into phases. A sum of phases inside the exponent is a product of codes, so the × terms hold her code *times* his code: a pairing, not two separate facts. Terms are added into one state that fades at learned rates and turns at learned speeds.
- **Unbind.** The present asks a question by multiplying the state with its own conjugate code. What was paired with something like the present lines up; the rest looks like noise. Two learned codebooks then clean up the answer, each taking the other's current guess out first (a resonator with a fixed number of sweeps).
- **Read.** The host's decoder forecasts both people from the answers and the present.
- **How long ago is itself bound.** A term of age τ carries e^{iωτ}. A head can learn, in ψ_h, to ask for what was bound about τ earlier.

---

## 1. What is claimed, and what is not

Derivations are short enough to redo by hand. Private algebra on random numbers in /tmp/claude-0/EX5/ agrees with P3 to P6; it is a check of algebra, not evidence.

**P1 (exact relation to fast weights and linear attention).** Take one class, one term per frame written as the product of two codes c_j ⊙ v_j, and J = 0 with a linear read. A linear-attention or fast-weight memory at the same feature width holds M = Σ_j λ_j v_j c_jᵀ ∈ ℂ^{N×N}. Then **m = diag(M)**, and unbinding is diag(q̄) applied to that diagonal. So:
- the write is an outer-product memory with only its diagonal kept, N numbers in place of N² (Frady, Kleyko and Sommer give this diagonal sampling for the Hadamard product);
- the linear read is a kernel smoother over the past with a product kernel.

**P2 (exact relation to SSMs).** Line (1) is a diagonal complex linear SSM (S4D, LRU) driven by a nonlinear input map. For fixed keys, EX5 is contained in {diagonal SSM of width N, any map of the window as input, any joint function of (m_t, ξ_t) as read}. **There is nothing EX5 can compute that this class cannot.** What differs exactly:
1. the present multiplies the state (a plain SSM's read adds them);
2. the read is nonlinear in the state through two mutually conditioned softmaxes. Linear attention's is linear in the state;
3. both are built from few parameters, with one codebook cost D per factor for D² combinations.

The case for EX5 is therefore the bias it brings at a given size, and the drain. It is not greater expressive power.

**P3 (crosstalk; no raw capacity gain).** With K stored unit terms of independent uniform phases, a non-matching score has mean 0 and **standard deviation √(K/2N)**. The matching score is 1 plus the same noise.
- Picking the right one among D' candidates fails with probability at most D'·e^{−N/(2K)}. So **K ≤ N/(2 ln(D'/δ))** terms are held at error δ: linear in the width, only logarithmic in the vocabulary.
- **A fast weight with S real numbers has the same noise for random keys and values: √(K/S), and S = 2N.** At equal state the superposed noise is equal. A fast weight can do better: with a 26 × 40 matrix, 26 exactly orthogonal keys give no interference (Schlag et al. state that limit). A phasor code reaches that only if training makes its codes orthogonal.

| N (real numbers) | noise at K = 8 / 32 | K at D' = 64, δ = 0.05 | K at D' = 64² (exhaustive search) |
|---|---|---|---|
| 16 (32, EW2's state) | 0.50 / 1.00 | 1.1 | 0.7 |
| **520 (1,040, EW3's)** | 0.088 / 0.175 | **36** | **23** |
| 4,160 (8,320, a map's) | 0.031 / 0.062 | 291 | 184 |

- Two alternating sweeps do no better than an exhaustive search. A resonator has no convergence guarantee; its N² operational capacity is a simulation result of Kent et al. for one factored product, not a bound that applies to this bundle.
- **K counts moments, not frames.** A code repeated for ℓ frames adds coherently to size about ℓg. The load for an item of size A is Σ_j(ℓ_j g_j f_j)²/A², where f_j is the remaining fade. A state written at 10 Hz overflows unless the gates learn to be sparse. Only the forecast loss teaches them that. This is the design's main training risk; `ex5.load` logs it.
- **At EW2's state size EX5 is predicted to hold about one item, and to lose.**

**P4 (the one representational gain at equal state: near misses).** Let one stored item share one factor with the question and differ in the other. With random codes the false score is of order √(1/2N) = **0.031** for the phasor code. For a 26 × 40 matrix it is √(1/40) = 0.16 or √(1/26) = 0.20, because each factor has only 26 or 40 numbers. With three factors, a cube of 1,040 numbers leaves about 10 per factor (0.31), while the code keeps 0.031. So the field buys **full width for every factor**: more factors do not shrink the space each lives in. The gain is for telling apart facts that share a part (same doing by the other person). Learned codes may narrow it; the ablation decides.

**P5 (time).** e^{−ρ̄c+iωf} composes exactly: a gap in pieces equals the gap in one step (checked to 10⁻¹⁵). An untimed question loses an item of age τ at the rate |mean_n e^{iω_nτ}|, apart from fading. Coordinates with ω = 0 keep it. Resolution in age is about 1/spread(ω).

**P6 (stability).** The step is linear in m with modulus e^{−ρ̄Δt} ≤ 1, so no product of Jacobians grows. Two pasts that differ by d still differ by at most e^{−ρ̄D}d after D seconds, coordinate by coordinate. A slow coordinate keeps the difference for days; EW2's tanh flow bounds it by √(8.39 τ_hi/D) whatever it learns.

---

## 2. What EX5 does that the EW lines do not, and what would refute it

| Claim | EW2 | EW3 | EW4 | EW5's body | v10's maps | **Result that refutes it (set before any run)** |
|---|---|---|---|---|---|---|
| **C1. A his-only drain on one pooled joint state** (§3) | n.r. | n.r. | (i) n.r.; (ii) his outcome columns only | mask on intake, offered | B/C of the EW5 joins: his part of M n.r. | V-split forecasts within one seed-spread of main. Then separate states are better: they drain exactly, with nothing left behind |
| **C2. Her part and his held as one product, each factor at full width** | mixed in 32 numbers | mixed per hypothesis | one category index | no pairing | pairing in a matrix; width per factor limited by the shape | V-add or V-LA ties or beats main |
| **C3. How long ago is bound, and moves exactly over a gap** | position on a flow | the same | category durations as EW4 has them | levels only | fades only | V-ω ties main on post-gap frames |
| **C4. Two-factor cleanup** | none | reweighting | posterior over categories | none | softmax or sparsemax address | V-flat ties main |

- **If V-SSM (equal state, MLP read of [m; ξ]) ties main and C1 is refuted too, the field yields nothing the earlier lines cannot already do.** That is the plain verdict to record.
- **What those lines have and EX5 lacks:** error-correcting writes and certainty (the maps); rival hypotheses weighed by outcomes (EW3); allocation of a new category (EW4); needs that fill and satiate (EW5's body); a settled resting place (EW2). EX5 alone carries **no satiable need**, so it does not meet that Principle by itself. It would have to stand beside the body.

---

## 3. A his-only drain on a bound code

**The problem.** In a joint state his part cannot be subtracted, because no one kept it. EX5 makes his part *unreadable* without locating it.

**The act.** Class • and class × enter under random phasor keys. A drain **replaces the key and destroys the old one**. It costs O(N) and leaves m untouched.

**P7 (what is left).** Write m = p + u ⊙ q, with q the old his terms, p the rest, and u of independent uniform phases, independent of p and q. For any unit phasor vector c, u ⊙ c has the law of u. So the law of m given (p, q) depends on q **only through the moduli |q_n|**: the phases of q are under a one-time pad. This holds for everything computed later from m, once u is gone.
- **Any linear score of the old his terms has mean 0** and standard deviation ‖q‖/(√2·N). Old his content is noise to his new reads, to hers and to the joint ones.
- **Her own reads are not made worse.** His terms were already noise of the same law to a her-only head, because the key was random before the drain as well. They are not made better either, until the residue fades at ρ̄.

**Two scopes, both offered, none chosen:**

| Scope | Redrawn | What stays |
|---|---|---|
| (i) his class | u_• | the pairings (×), and her own class |
| (ii) his class and the pairings | u_•, u_× | her own class |

Every new key and destination is independent of the pull. A full drain sets m to m₀ whatever the pull, and redraws both keys.

**Limits, stated with the row:**
1. **The moduli leak.** N of the 2N real numbers of q are not hidden. Where her part is small, |m_n| ≈ |q_n| and the size pattern of his old part can be read. This is not cryptography (Alam et al. say the same of their HRR secrets).
2. **The residue takes room** until it fades. At r_min = 0 a slow coordinate can hold it for days.
3. **Her own class keeps what he did to her.** What she did in answer to him entered through her window. No drain here touches it: "her own part keeps what living with him did to it."
4. **Trained weights keep what they learned** from everyone.
5. **"Destroyed" must be true.** A key that can be recomputed from the run seed and stream number is not destroyed. In a run, provenance makes it recomputable, so the drain is functional only (no part of the operation reads the old key). A live host needs non-reproducible randomness and no key in any log or snapshot. This is key-erasure deletion (Boneh and Lipton 1996), with its known weak point.

**Compared with separate states (V-split).** Three blocks of N/3 drain exactly, by zeroing. They cost capacity (12 items per class in place of 36 shared, by P3), which matters only when the classes are unevenly loaded; at equal load the two are equal. So the keyed code is better only if pooling pays. V-split is a required cell for this reason.

**Checks of the drain (evaluation only, no training):** `ex5.rekey_mean` (old his content scored under fresh keys, mean 0 within its standard error); `ex5.rekey_control` (a his-class read after the drain against a life in which he was never met; differences must fall as the residue fades); `ex5.moduli_leak` (a held-out linear probe on |m| for his pre-drain readings, printed with the row).

---

## 4. The step at 100 ms and over gaps

- **Real frame:** Δt^c = Δt^f = 0.1 s, one step of line (1).
- **Gap of Δ:** one step with no writes. The fade reads D_clock and the turn reads D_flow. `gap_form = fold`, exact (P5), no substeps. E's window is `cleared_at_gap`.
- **"Moves":** things fade and also become older. **"Only fades":** things fade, and their ages stand still, so after a night the last evening is read as if just past. Learned fades are on the clock under both stances (as in EQ3), so at floor 0 "only fades" is **not** an identity on m. It is one only at (pull off, floor 0).
- **At (pull off, floor 0) nothing fades** and noise relative to one item grows as √(moments lived / 2N). Label: "nothing is erased; it becomes unreadable."
- **Synthetic gaps** follow the harness's labelled law; the learned turn over hours is then a carry taught by synthetic gaps, and is labelled so. Real breaks inside an interaction use the same step with the true Δ.

---

## 5. Comparison with existing operations

| Operation | Exact relation |
|---|---|
| **Attention** | No stored items, no per-item weight. Cost and state do not grow with the past. Exact recall of any one item is lost |
| **S4D, LRU, Mamba** | P2. S4D and LRU are line (1) with a linear input. Mamba's input-dependent step is not here: ρ and ω read no input |
| **Linear attention, fast weights** | P1, P3, P4. The diagonal of a wide outer-product memory. No delta-rule write (Schlag et al.) |
| **LSTM, GRU** | Write gates are blind to the state and there is no forget gate |
| **Associative LSTM** (Danihelka et al. 2016) | **The closest precedent for lines (1)–(2)'s linear part:** complex keys, elementwise binding, an additive trace, retrieval by conjugate. EX5 differs in blind writes, exact time, class keys, two-factor cleanup, and one copy where theirs averages permuted copies |
| **NTM, DNC** | No slots, allocation or addressing |
| **TPR networks** (Smolensky 1990; Schlag and Schmidhuber 2018) | Same idea with the full tensor. State grows as the product of factor sizes; EX5's does not, at the price of crosstalk |
| **Hrrformer** (Alam et al. 2023) | HRR binding in place of self-attention over a sequence. Not a carried state across gaps |
| **EQ3** | Same diagonal complex step and native Δt. EQ3 has an innovation write with a lagged gate, no pairing and no unbinding |
| **CL1 (forerunner)** | §6 |

**Originality.** Binding, bundling, unbinding, fractional powers and resonators are all prior art. The combination with class keys redrawn as a drain on a learned joint state is the part I did not find, in one web search and the sources below; that is weak evidence of novelty. It joins two known ideas (HRR secrets; deletion by key erasure).

## 6. Against the forerunner CL1

| | CL1 | EX5 |
|---|---|---|
| Source of the update | derived Bayes tick | fitted end to end |
| Store | itemised beliefs; codes index them | one superposed code; nothing itemised |
| Codes | fixed by the characteristic function of a Gaussian belief | learned phases and codebooks |
| Resonator | first linear sweep read as an exact marginal | two softmax sweeps, no probabilistic claim |
| Chains | up to H hops | none: one question per head per frame |
| Certainty | yes | no |

**What is lost:** calibrated uncertainty and chained recall. **What is gained:** a fixed state, one loss, and an order of magnitude less text.

---

## 7. Objections met

EX5 has no EW parent, so no parent's objections are owed. These are the general findings of the EW critics and the ones made to CL1.

| Objection | Repair | Where |
|---|---|---|
| A his-only drain is n.r. in joint states (CCEW3) | keyed classes; two scopes, limits | §3 |
| A scope must say what of him remains | label in limit 3; moduli in limit 1 | §3, §13 |
| Whose clock: fade, flow or age (CCEW2 W-9) | fade on D_clock, turn on D_flow; no stored age | §4, §14 |
| One stance per stream | one part `m`, one stance | §14 |
| Gap form declared per component | `m: fold` | §4 |
| Tolerances that grow with length | one-step 10⁻⁶ + 10⁻⁶\|ref\|; whole chunk against an fp64 loop | §10 |
| Keyed draws by real frame; pads leave state alone | VIB by frame; u_s by (life, class, drain count) | §14 |
| Equal state made explicit | V-LA, V-SSM and EW3 at 1,040; others labelled | §9 |
| Silent switch cells | every row filled, "not stated" printed | §13 |
| A gate or bar choosing a level by loss | never-by-loss list | §14 |
| CL1: V1 largely prior art (Furlong and Eliasmith; Frady et al.) | nothing claimed on beliefs; prior art named | §5, §12 |
| CL1: "first sweep" was a named variant, and fails on chains | sweep written out in line (2), sequential; no exactness claim; no chains | (2), §6 |
| CL1: closest precedent is Hersche et al. 2023 | cited; it reasons over designed rule codes with learned perception, EX5 learns all codes | §12 |
| CL1: crosstalk needs width exponential in the resolved dimension | true for exact kernels over a continuum. EX5 resolves only what the forecast rewards, and P3 gives the load it can carry | §1 |

---

## 8. Training data and objective

- **Data:** the Seamless Interaction **train** split through the harness loader: 100-ms windows of both people, features and validity, each person in turn at the her seat; lives of 4–40 chained interactions under the synthetic gap law (labelled). Similar real dyadic recordings could enter only through the same features; none is booked.
- **Objective (the record's, nothing added):** L = L_pred + β_VIB·KL + the K4 terms at (0.4, 0.2, 0.4) with the word clause at factor 1. L_pred is the masked Gaussian negative log-likelihood of both people's features over 2–30 s.
- **Why this makes the state carry what the Principles ask.** What will happen to both people in the next half minute depends on what passed between them and in which pairing. The present window is given to the read directly, so m earns its place only by holding what the window no longer shows. The × class earns its place only if the *pairing* forecasts. That is a reason to expect it, not a result.
- **No term rewards, scores or selects his expressions.** They are forecast targets and, through her body map, readings.
- **No label, need, emotion or situation is supplied.** What the 64 entries of each codebook come to stand for is not named or read out.
- **Training:** AdamW, lr {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; B = 64, L = 600; m carried and detached between chunks; one epoch; 15 % single-interaction curriculum. Fresh keys per life, so the read is learned for any key. Phases Φξ are computed in fp32; all complex arithmetic is complex64 with autocast off.
- **What the gradient cannot reach:** truncation at 60 s. Slow ρ and ω are taught only through carried states; nothing guarantees that days-long coordinates are used well.
- **Gate (20 % of a run), alive bars:** share of Π's pre-activation variance from the 774 unbinding inputs > 5 %; post-gap L_pred below the no-state corner's; mean codebook weight entropy below 0.95 ln D. Otherwise report "not alive". No bar chooses a level.

## 9. Baselines and ablations

| Cell | Change | Predicts, if the claim holds |
|---|---|---|
| **V-add** (required) | × replaced by a second ∘ term and a second • term (no pairing), same state | main better at 2–30 s |
| **V-LA** (required) | 26 × 40 linear-attention matrix with the same rates, 1,040 numbers | main better where items share a part; a tie on the rest |
| **V-SSM** (required) | line (1) unkeyed, MLP read of [m; ξ] at matched parameters | main at least equal; else see §2 |
| **V-split** (required) | three blocks of 173/173/174, zeroed by a drain | main better when classes are unevenly loaded |
| **V-flat** (required) | one codebook of 128, no sweeps | main better |
| V-ω | ω ≡ 0 | main better after gaps |
| V-shuf | his window shuffled across streams in × only | main better |
| V-N | N ∈ {16, 4,160} | gain follows √(K/2N); at 16, EW2 wins |

Also: no-state corner; GRU at 1,040; EW2, EW3 and EQ6 from their own blocks. EW2 (32), EW4 (52,032), the maps (8,320 or more) and the body (8 per seat) are **not** at equal state with main, and each comparison is printed with both sizes.

## 10. Forward pass

```python
def ex5_chunk(F, bt, st, W, cfg):                  # B=64, L=600; st.m [B,N] c64, st.key (life seed, drain count per class)
    u    = W.rows(bt)                                        # per-stream levels: pull, r_min, one stance
    xi_h, xi_o = F.E(st.win, bt.xo, bt.xb)                   # each [B,L,32]; window cleared_at_gap
    xs   = {'h': xi_h, 'o': xi_o, 'x': cat([xi_h, xi_o], -1)}
    U    = F.keys(st.key)                                    # {s: [B,N] c64}; 'h' = ones; constants, no grad
    wr   = 0
    for s in ('h', 'o', 'x'):
        g  = sigmoid(xs[s] @ F.w[s].T + F.b[s])              # [B,L,K]
        ph = einsum('blx,knx->blkn', xs[s], F.Phi[s]) + F.phi[s]       # [B,L,K,N] fp32
        wr = wr + U[s][:, None] * (g[..., None] * polar(1., ph)).sum(2)   # [B,L,N]
    wr   = where(bt.pad[..., None], 0, wr)                   # pads write nothing
    dc, df = W.own_time.clock(bt), W.own_time.flow(bt)       # [B,L,1]; 0.1 on frames, the gap added at its first frame
    rho  = u.r_min[:, None] + u.pull[:, None] * F.rho()      # [B,N]
    lam  = -rho[:, None] * dc + 1j * F.omega * df            # [B,L,N] log-multiplier; 0 on pads
    m0   = u.pull[:, None] * F.m0                            # [B,N]
    m    = m0[:, None] + scan_diag(lam, wr, st.m - m0)       # [B,L,N] line (1); log-depth, exact
    q    = einsum('blx,hnx->blhn', xs['x'], F.Psi) + F.psi   # [B,L,H,N]
    Uh   = stack([U[s] for s in F.head_class], 1)            # [B,H,N]
    v    = Uh.conj()[:, None] * polar(1., -q) * rms_norm(m)[:, :, None]    # [B,L,H,N]
    B1, B2 = polar(1., F.Th1), polar(1., F.Th2)              # [N,D]
    e2   = B2.mean(-1).expand_as(v)                          # a0 uniform
    for _ in range(2):                                       # line (2), J = 2
        a1 = softmax(F.beta / N * ((v * e2.conj()) @ B1.conj()).real, -1); e1 = a1.to(v) @ B1.T   # [B,L,H,D]
        a2 = softmax(F.beta / N * ((v * e1.conj()) @ B2.conj()).real, -1); e2 = a2.to(v) @ B2.T
    l    = ((e1 * e2).conj() * v).real.mean(-1, keepdim=True)              # [B,L,H,1] strength
    c    = cat([cat([a1, a2, l], -1).flatten(2), xs['x']], -1)             # [B,L,838]
    hpi  = F.Pi(with_seat(c))                                # [B,L,2,256] line (3)
    return F.D(VIB(hpi, key=bt.frame_keys), bt.kappa, bt.phi), st.replace(m=m[:, -1], win=F.E.window(bt))
```

28 lines. The gradient detach between chunks and the drain (`st.key` count + 1, or m ← m₀) sit in the host's events. **Tests:** `ex5.scan_vs_loop` (fp64 loop, bound scaled with length); `ex5.gap_split` (a gap in one, two or seven pieces); `ex5.key_equivariance` (his terms and the key jointly changed: his reads equal); `iter.pad_identity`; one-step teacher-forced at 10⁻⁶ + 10⁻⁶|ref|.

## 11. Size, cost and price

- **Parameters 677,575 (≈ 0.68 M):** E 54,336; Φ 133,120; φ 3,120; gates 262; ρ and ω 1,040; m₀ 1,040; Ψ 199,680; ψ 3,120; Θ₁ and Θ₂ 66,560; β 1; Π 215,296. The host's VIB, D_θ and body map come on top.
- **State carried across a gap:** 1,040 real numbers and one seed with two counters. Inside a stretch, E's window of 784.
- **Inputs:** both seats' 49 readings and 49 masks, Δt, gap flags. **Outputs:** (μ, σ²) per seat and horizon.
- **Cost per frame:** about 4 M real multiply-adds, 3.2 M of them in the two sweeps. This is about 15 × EW2's arithmetic, but in batched matrix products and a log-depth scan, with no per-frame launches and no gap substeps.
- **Memory:** the unrolled sweeps hold about 7.7 GB of activations at B = 64, L = 600 without checkpointing. Headroom on 24 GB is estimated at 10 GiB or more, above the 1.8 GiB rule. Not measured.
- **Price: a planning prior borrowed from EW2's filed main (13.5), not derived from a chunk count and not measured.** The gate re-prices it. κ̂ 1.08 / 1.48 is also a prior.

| Block | Data-centre GPU-h | 4090 h | 3090 h |
|---|---|---|---|
| main | 13.5 | 14.6 | 20.0 |
| five required cells at 0.2 run each | 13.5 | 14.6 | 20.0 |
| **EX5 block** | **27.0** | **29.2** | **40.0** |
| *beside:* V-ω, V-shuf, V-N = 16 | 8.1 | 8.7 | 12.0 |
| *beside:* V-N = 4,160, taken at 4 × a cell; needs checkpointing on 24 GB | 10.8 | 11.7 | 16.0 |

Base 184.10 + EX5 block = **211.10 GPU-h: 11.4 / 14.1 / 17.6 home days** at κ 1.3 / 1.6 / 2.0. A price only; no set is proposed.

---

## 12. Sources and ingredients

**Field sources.** Existence, authors and venue of each were checked by web search. Unless marked †, only the abstract or a search summary was read. For † a page-reading tool answered from the paper's text (or, for the first, its abstract page); I did not read any paper in full.
- Frady, Kleyko, Sommer 2018, Neural Computation 30:1449–1513 (arXiv 1803.00412)†: crosstalk limits recall; gradual forgetting makes an endless stream storable.
- Danihelka et al. 2016, ICML, Associative LSTM (1602.03032)†: complex binding in a trained cell; retrieval noise grows with items and falls with copies.
- Schlag, Irie, Schmidhuber 2021, ICML (2102.11174)†: fast weights as linear attention; the orthogonal-key limit.
- Frady, Kleyko, Sommer, Variable binding for sparse distributed representations, IEEE TNNLS (2009.06734)†: Hadamard binding samples the diagonal of the outer product. Their equivalence with the tensor product is conditional.
- Smolensky 1990, Artificial Intelligence 46:159–216, through the repository's note on Smolensky et al. 2016 (research/mechanism/notes/smolensky-2016-basic-reasoning-tpr.md), which was read.
- Plate 1995, IEEE TNN 6(3):623–641; Gayler 2003 (cs/0412059); Kanerva 2009, Cognitive Computation 1:139–159; Kleyko et al. 2022, ACM Computing Surveys 55(6):130; Schlegel, Neubert, Protzel, Artificial Intelligence Review (2001.11797); Clarkson, Ubaru, Yang (2301.10352), dimension bounds.
- Frady, Kent, Olshausen, Sommer 2020 (2007.03748) and Kent, Frady, Sommer, Olshausen 2020, Neural Computation 32:2332–2388 (1906.11684): resonators, no convergence guarantee, N² operational capacity by simulation.
- Frady et al. 2021 (2109.03429); Furlong and Eliasmith 2022, 2023: fractional powers, kernels and quasi-probability.
- Ganesan et al. 2021, NeurIPS (2109.02157): HRR is numerically unstable in training without a projection. Unit phasors are EX5's answer: they hold by construction.
- Alam et al. 2023, ICML, Hrrformer (2305.19534); Alam et al. 2022, ICML (2206.05893), HRR secrets, not provably secure; Hersche et al. 2023, Nature Machine Intelligence 5:363–375; Steinberg and Sompolinsky 2022, Scientific Reports 12:21808; Schlag and Schmidhuber 2018, NeurIPS (1811.12143); Gu et al. 2022, S4D (2206.11893); Orvieto et al. 2023, ICML, LRU (2303.06349); Boneh and Lipton 1996, USENIX Security, 91–96.

**Ingredients by X-code, taken through EW2's own citations; the X-files were not opened:** X3-A2 (a fixed-size recurrent state), X3-B7 (the elapsed-time step), X2-I4 and X1-S5 (a spectrum of time scales), X3-A8/A9 and X1-R1 (one law for both seats, him through her body map), X3-D1 and X2-I32 (predict both), X3-D3 (VIB), X3-C4 (affect as reads, never state variables).

**Earlier in the record:** CCEQ2's ER6 row proposed this field ("who-did-what-when by circular convolution") and it was not taken.

**Left out:** state-dependent gates and delta-rule writes (they would break the blind write that makes the scan exact); redundant permuted copies (at equal state they divide the width); sparse block codes; convergence tests on the sweeps; chains; certainty; acts; a body.

## 13. Settings rows: the [P-EX5] column (nothing decided; no default)

| Switch | EX5 |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | not representable: no place. "Bind" here is multiplication of codes. It is not attachment, and it decides nothing on `bond.any` or `hostile.binds` |
| **`attn.feeds`** | no place; not stated as a level. Its site would be a mask on the • and × gates; not written |
| **`ache.ages`** | not representable: no lack is held. Label: "under 'moves' the turn records how long ago things were bound; it raises no lack and feeds no write" |
| **Erasing or overlaying** | not separable: new terms are added over old ones, and all fade. Neither can be selected |
| **`cause_birth`; `write_depth`** | not representable |
| **Prior pull; permanence floor** | both levels of the pull offered (π); the floor offered, it **adds** its rate; every pair representable; birth and full drain at m₀ whatever the pull. (off, 0): see §4's label |
| **`own.time`** | both stances offered, exact; one per stream. "Only fades" at floor 0 still fades at learned rates (§4) |
| **`gap_replay`** | not representable |
| **`mourn.drains`, `drain_scope`** | full drain; his class; his class and the pairings: all offered, none chosen, with §3's five limits as the row's label |
| **`partner_drain`, `partner_maps`** | a re-key at a change of partner is representable, not stated as chosen; one shared map; keyed per-partner classes not written |
| **`omission.stings`** | not separable: what his stillness writes is whatever the learned gates do |
| **`seek.forecast`** | "on" not representable: no act path. Routes: his forecast through m from her window and from ×; the direct ξ^∘ path to his forecast. Each "encodes no act path; predictive, not causal; read by nothing" |
| **K4, its readings, K4b** | the host's masks act before E; no other site |
| **K9/Q36; `send_snippets`; habit exponents** | not representable: no site |
| **Singular evening; keep criterion** | not stated. One frame adds at most Σ_sΣ_k 1 = 6 in modulus per coordinate, whatever the evening was |
| **`keep_singular`** | not representable |
| **ϑ_N** | no site (no body, no acts) |
| **Principle 3; D171** | `strong` hosted: he is read only through her body map. Nothing bounds or prevents mirroring, and no term asks for it |
| **What reaches Claude** | nothing |

**Never by any loss:** the drain scope and form, the pull and floor, the stance, which class holds what. If V-split wins by loss, that is a finding for the operator about form. It sets no scope.

## 14. What is needed from v10.9 (EX1)

1. A complex64 state leaf (or paired reals) in snapshots, content seals, `guard.leaf_pure_acts_refused` and `num.tol`; `scan_kind = linear` with a complex diagonal and no autocast.
2. One part `m`: `gap_form = {m: fold}`, `D_clock` and `D_flow` of shape [B, L, 1], one stance per stream.
3. **A per-life keyed draw with a drain counter:** key = hash(run seed, stream, life, class, drain count), never fused into a logged tensor. **A re-key event** as a drain form beside "reset to a value". For a live host, a non-reproducible source and a snapshot rule that never keeps an old key.
4. Snapshots taken before a drain hold the old key and the old m; whether they are kept is a host rule that must be stated.
5. `max_delay = 0`; window of 20; `cleared_at_gap` for E.
6. `requires_cells`: V-add, V-LA, V-SSM, V-split, V-flat; `sets.equal_state` 1,040.
7. A route prefix for EX5 that does not clash with the other EX fields; the [P-EX5] column; the never-by-loss entries above.
8. Logs, validation only: `ex5.load`, `ex5.entropy`, `ex5.fade_spectrum`, `ex5.turn_spectrum`, `ex5.moduli_leak`.

## 15. What could reach Claude

Nothing. No code, weight, strength, key or log becomes text or enters a prompt.

## 16. Left open

- Whether the gates become sparse enough for a 10 Hz stream (P3). If not, the state is noise and the gate says so.
- Whether pooling pays over separate blocks. If not, V-split is the better form, and the keyed drain is not needed.
- Whether learned codes keep P4's advantage, which is derived for random codes only.
- Whether the moduli leak matters in practice, and whether an operator would call an unreadable but present residue "drained".
- Whether two sweeps help at all; on a bundle there is no guarantee.
- The price: borrowed, unmeasured.
- A join with EW5's body is not written. Without it there is no satiable need.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
