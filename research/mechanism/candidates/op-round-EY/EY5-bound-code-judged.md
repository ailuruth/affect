# EY5: the bound code, judged (one codebook, a load bar, a drain bound with her in the loop, two displayed rivals, and the rule that ends the line)

Designer EY5, round EY, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EY5 row of op-round-EY/00-brief.md. Deepens EX5 (op-round-EX/EX5-bound-code-state.md). Hosted as **[P-EY5]** on v10.10 (EY1, written in parallel; §12 lists what it must supply). **Nothing was trained or simulated, and no data was opened.**

## Count and length, first

- **Three display lines, each one assignment:** (1) bind, (2) unbind, (3) read. **One state rule** (m). Line (2) assigns the answer a and its score c, a tuple under CCES1's R-S1.
- **Convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column. Tokens by CCEH1's `len.py`, unchanged, labels included. R sym. = weak + 20; R wr. = R sym. + 83. A private count, not evidence.

| | Lines | Weak / R sym. / R wr. | Against the parent |
|---|---|---|---|
| **EY5** | (1) 92, (2) 76, (3) 72 | **240 / 260 / 343** | **shorter, −77** |
| EX5 (parent) | 92 + 129 + 96 | 317 / 337 / 420 | |
| Rival **V-SSM** | (1v) 91, (2v) 53, (3v) 58 | 202 / 222 / 305 | |
| Rival **V-split** | (1p) 101, (2p) 82, (3p) 73 | 256 / 276 / 359 | |

De-glued, lines (2) and (2p) are one token longer each (344 and 360 on R wr.); the script's figure binds. EY5 is still longer than EW2's J-sm (312) by 31.

**The verdict, in three sentences.** EX5's two-factor cleanup cannot get started from its blind first guess, and pooling the three classes gives no average gain in noise over keeping them apart; both are shown by hand below. What is left is a short, cheap operation whose one special act, a his-only drain of a pooled state, is done exactly and more simply by three separate states. **My view is that the line should end now as a line of design. One small test, with its ending rule fixed in §2, is offered to the operator; if it is not run, the line is closed.**

---

## The three equations

$$
\textbf{(1) bind}\qquad m_t=\bar m_0+e^{-\bar\rho\,\Delta t^{c}_t+i\omega\,\Delta t^{f}_t}\odot\big(m_{t-1}-\bar m_0\big)+\textstyle\sum_{s}u_s\odot\sum_{k}\sigma\big(w_{s,k}^{\top}\xi^{s}_t+b_{s,k}\big)\,e^{i(\Phi_{s,k}\xi^{s}_t+\phi_{s,k})},\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) unbind}\qquad a_{h,t}=\operatorname{softmax}\big(\beta\,c_{h,t}\big),\quad c_{h,t}=\tfrac1N\Re\big[B^{\ast}\big(\bar u_{s(h)}\odot e^{-i(\Psi_h[\xi^{\circ}_t;\,\xi^{\bullet}_t]+\psi_h)}\odot m_t\oslash|m_t|\big)\big]
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\{a_{h,t};\ a_{h,t}^{\top}c_{h,t}\}_{h};\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Order at each step:** (1), (2), (3).

### Where-list (▲ marks a change from EX5)

- **m_t ∈ ℂᴺ, N = 520:** the state, 1,040 real numbers.
- **s ∈ {∘, •, ×}:** whose window a write reads: hers, his, both. ξ^∘, ξ^• ∈ ℝ³²; ξ^× = [ξ^∘; ξ^•]. These say whose features entered, nothing else.
- **k = 1, 2** terms per class. Φ_{s,k} ∈ ℝ^{N×32} or ℝ^{N×64}, φ_{s,k} ∈ ℝᴺ, gate weights w, b, all learned. ▲ **Gate biases start at −6** (§3.2). ▲ **A class whose window holds no valid frame writes nothing,** and × writes only when both windows hold one: the same mask that silences pads. It concerns missing measurements, not a person who is silent.
- **u_s ∈ (unit circle)ᴺ:** u_∘ = 1; u_•, u_× are independent uniform random phases, drawn at a life's birth, redrawn by a drain (§5). Not learned.
- ▲ **ρ̄ = r_min + ρ** and **m̄₀ = πm₀.** The pull π ∈ {0, 1} now moves only the destination; the floor r_min adds its rate; learned forgetting ρ runs at both levels of the pull. ρ = ρ_lo(ρ_hi/ρ_lo)^{σ(·)} ∈ ℝᴺ, 1/ρ from 1 s to 30 days, started log-uniform on 1 s to 1 day. ▲ m₀ ∈ ℂᴺ starts at 0.
- **ω ∈ ℝᴺ** learned; one quarter starts at 0, the rest at ±2π over a period log-uniform on 2 s to 1 day.
- ▲ **Δt^c, Δt^f** = the absence's D_clock, D_flow from the host, **plus 0.1 s on every real frame, added after the clock and the stance have acted.** So no stance or clock setting reaches a frame lived together.
- **h = 1…6** heads, two per class, s(h) fixed. Ψ_h ∈ ℝ^{N×64}, ψ_h ∈ ℝᴺ learned.
- ▲ **B = e^{iΘ} ∈ ℂ^{N×D}, D = 128:** one learned codebook of unit phasors, shared by the heads. ▲ **β > 0 starts at √(2N) = 32.2,** so that noise from random codes has unit variance in the logits.
- ▲ **m ⊘ |m|:** each complex number divided by its own modulus, RMS normalisation over its two real parts, with |m| read as √(|m|² + 10⁻⁸). EX5 divided the whole vector by one number (§3.3).
- x^r (49 readings and 49 masks per seat under `strong`), E, VIB, D_θ, κ, φ(τ), Π: the host's.

### In words

- **Bind.** Each moment becomes a pattern of phases. The pattern written for both people together is her pattern times his. Patterns are added into one state, which fades and turns at learned rates.
- **Unbind.** The present asks a question by multiplying the state with its own conjugate pattern. What was stored with something like the present lines up; the rest looks like noise. One learned codebook says what the answer resembles, and c says how strongly.
- **Read.** The host's decoder forecasts both people from the answers and the present.

---

## 1. What changed in the operation, and why

**P1. The two-factor cleanup starts blind.** EX5's first sweep divides out the mean of codebook 2, B₂a⁰ with a⁰ = 1/D.
- For independent uniform phases that mean has modulus about 1/√D per coordinate. An item stored at strength s (its share of the normalised state) then scores s/D, against noise of standard deviation 1/√(2ND).
- **The signal is s·√(2N/D) = 4.0·s standard deviations** at N = 520, D = 64. The largest of 63 wrong candidates sits near √(2 ln 64) = 2.9. So s must exceed about **0.72: one or two items in the whole state,** where EX5's table allowed 23 to 36.
- The softmax does not help: at β = 32 the logit is 0.5·s, so the first answer is nearly uniform and the next half-sweep starts as blind as the first.
- *Scope:* this holds for random codes, so at birth. Training could give codebook 2 a common part that survives averaging. Nothing asks it to.

*Repair:* one codebook, no sweeps. Against 128 candidates the full signal s is available at once. This removes 77 tokens, about 70 % of the arithmetic, and claim C4, which is **withdrawn**. EX5's cell V-flat has become the main form. The two-factor form is not booked.

**P2. Pooling has no average advantage in noise.** Let class s carry load K_s, and let separate blocks have widths N_s with ΣN_s = N. By EX5's crosstalk rule, the noise variance relative to an item is ΣK_s/2N in the pooled state and K_s/2N_s in a block. Then

Σ_s (N_s/N)·(K_s/2N_s) = Σ_s K_s/2N.

**The width-weighted mean over blocks equals the pooled value for every load.** Pooling only evens the noise out. A class gains when its share of the load exceeds its share of the width, and the others lose by as much. Pooling pays only when evening out matters, because recall fails at a threshold. This is sharper than EX5's "pays when classes are unevenly loaded": a steady unevenness is met by choosing the widths.

**What still holds from EX5** (CCEX1 verified each):
- the state is the diagonal of a fast-weight matrix;
- the operation lies inside {diagonal state-space model of width N, any input map, any read}, so **it adds no expressive power**;
- crosstalk has standard deviation √(K/2N), equal to a random-key fast weight's at equal state;
- an absence composes exactly, and two pasts never move apart;
- a stored item that differs from the question in one factor scores 0.031 falsely, against 0.16–0.20 in a 26 × 40 matrix, for random codes. This is an advantage over V-LA only. V-SSM holds the same state.

---

## 2. The rule that ends the line (written before any run)

**The test.** Four cells at gate scale (0.2 of a run), three paired seeds each, same lives and order per seed: **main, V-SSM, V-split** (§6), and the **no-state corner** (the host's read from the present window only). All states hold 1,040 real numbers.

**One statistic.** L = validation L_pred over all horizons and both people, on every frame after a life's first minute. G = L(corner) − min over the three cells. **"A beats B"** means: lower L in each of the three seeds, and a mean difference of at least 0.02·G. Anything else is a tie. **A tie ends.** The 0.02 and the three seeds are engineering, fixed here; under an exact tie the first condition alone passes one time in eight, which is lenient to the line.

| # | If | Then | Printed verdict |
|---|---|---|---|
| **R0** | no cell beats the corner | **ends** | "no held state was shown useful here; the claim was not tested" |
| **R1** | main is overloaded (§3.1) after its one restart | **ends** | "overloaded; not refuted, never tested" |
| **R2** | main is not alive (§7) | **ends** | "not alive" |
| **R3** | main does not beat V-SSM | **ends** | "binding brings nothing that a free read of the same state does not" |
| **R4** | main beats V-SSM but not V-split | **the pooled code and the keyed drain end.** V-split stays on record as a displayed form; developing it needs a new decision | "keep the classes apart; they drain exactly" |
| **R5** | main beats both | it goes on to one full run and V-LA at gate scale (three seeds). **If V-LA ties or wins, the line ends** | "a matrix of the same size does as well" |
| **R6** | the test is not in the first set the operator trains | **closed.** No further paper round | "closed untested" |

- **One restart, never two.** If main reads "overloaded" at the end of the gate, main alone reruns with its gate group at 3 × its rate. This favours main, and is labelled so.
- **What cannot rescue the line:** another seed, width, bias, bar, statistic or subset; a post-gap or per-class figure (printed, read by nothing); the drain.
- **What the rule does not touch.** It ends a design. It sets no operator row: V-split offers every drain scope that main offers, so no level disappears with R4.

---

## 3. The load

### 3.1 The bar

**What is measured.** Line (1) is linear, so the state splits exactly by class and by time of writing. For class s and age τ, let C be what the 0.8 s ending τ ago still contributes to m, after fade and turn. From stored class states on validation, C is one difference: the class state carried from (t − τ) to t, less the one carried from (t − τ − 0.8 s) to t. Define

s(τ) = mean over n of |C_n| / |m_n|.

**What it bounds.** For any code c of unit phasors, (1/N)·Re⟨c, C ⊘ |m|⟩ ≤ s(τ). **No question and no codebook entry can score that stretch higher.**

**The bar.** Two scores under random-phase noise differ with variance 1/N, so the right one of D candidates is missed with probability at most D·e^{−Ns²/2}. At D = 128 and error 0.05, s must be at least **√(2 ln(128/0.05)/520) = 0.174,** that is K = 1/s² ≤ **33 equal items**. For V-split's blocks of 173 the bar is 0.301 (K ≤ 11).

**"Overloaded"** is printed when the median of s(τ) over validation frames is below 0.174 for **all three classes at all three ages, 10 s, 60 s and 600 s**. The bar is lenient, since s is an upper bound. Failing it settles the matter under random-phase noise; passing it does not prove recall. If codes have learned to be nearly orthogonal, the noise is lower than assumed; the print therefore also gives the measured spread of c. The verdict stays with s.

### 3.2 The starting bias

**A lower bias alone does not lower the load at birth.** Multiply every gate by the same factor: m scales and m ⊘ |m| is unchanged (m₀ starts at 0). At birth all gates are nearly equal, so the load is the number of unrelated terms whatever the bias. CCEX2's repair needs this correction.

**What a bias buys is range.** An open gate can stand above the background by at most 1/σ(b): 21 at −3, 404 at −6. The longest training life (40 interactions; about 2.5 h at the record's mean length) writes about 5.4·10⁵ terms. Unfaded and unrelated, they add 5.4·10⁵·σ(b)² to the load of one fully open item: **1,215 at −3, against a bar of 33; 3.3 at −6.** So −3 cannot work over a life and −6 can. That is the reason for −6.

**The low bias does not starve the gradient.** The read depends on gates only through their ratios, and ∂ log g/∂(w·ξ) = 1 − g ≈ 1.

**Can the gates open within a gate run?** The gate parameters (w, b) form their own group at 10⁻³. Over 760–1,520 cosine-scheduled steps one weight can move about 0.4–0.8. With 32 weights and |ξ| ≈ 0.5, the logit can move about 7–13 at best. Six is within reach only if the push is steady. That is why one restart exists.

### 3.3 Normalising each number by itself

Coordinates have fades from a second to a day. Slow ones pile up more, so one common divisor lets them drown the fast ones. Let σ_n be the background size of coordinate n and let an item contribute equally to all.
- Common divisor: signal over noise ∝ 1/rms(σ). Own divisor: ∝ mean(1/σ), at a loss of at most 11 % for dividing by |m_n| instead of σ_n (weak signal, Gaussian background).
- mean(1/σ) ≥ 1/rms(σ) always. For the starting spectrum with equal gates and unrelated terms, the ratio after that loss is **about 1.6 after a minute of life and 6.8 after an hour** (a closed-form sum over the spectrum).

It costs no token: `m ⊘ |m|` replaces `nrm(m)`. The read loses |m|; V-SSM is given it (§6).

### 3.4 What the best case holds

At most 33 equal items at a time, whatever training does with random-like codes.
- With all gates equal, that is 33 stretches of 0.8 s, about 26 s in one class or 9 s shared by three. This counts a class's two terms as one, which is lenient.
- To hold an hour, no more than about one stretch in 400 may be written strongly.

The forecast loss is the only teacher of that sparsity. **I do not know that it teaches it. The home-card test is R1.**

---

## 4. The pull row, separated from learned forgetting (CCEX3 E5-1)

| Setting | Fade rate | Destination |
|---|---|---|
| pull on | r_min + ρ | m₀ |
| pull off | r_min + ρ | 0 |
| *named cell V-ρ, "nothing fades"* | r_min | as the pull row says |

- The operator's row now means what it means in EW2 to EW4: only where the state goes, never whether it forgets.
- V-ρ is an ablation, not a level of any row. It is not booked. Label: "nothing is erased; it becomes unreadable".
- Birth and full drain go to m₀ at either level of the pull.
- **"Only fades" at floor 0 is still not an identity:** learned forgetting runs on the clock. "Stopped clock" is an identity.

---

## 5. The his-only drain, with her in the loop

**The act** (EX5's, unchanged): replace the key and destroy the old one. Scope (i): u_•. Scope (ii): u_• and u_×. ▲ **On the same tick, his half of E's window is cleared** (values and masks), so his last 0.8 s are not written again under the new key.

**P3, open loop (EX5's P7).** Write m = p + u ⊙ q, with q the old his content. If u is independent of (p, q), the law of m depends on q only through the moduli |q_n|, and any linear score of the old content has mean 0.

**The gap CCEX1 found.** In life her conduct depends on reads that used u; he answers; his answers are written. So (p, q) and u share a history.

**P4, closed loop: a bound, proved under three conditions.**
1. The key reaches the later inputs only through the bottleneck samples z_t, and each z_t is freshly drawn noise around its mean. (Using the mean alone breaks this.)
2. Whatever else shapes the inputs, his own mind included, is independent of the key given that history.
3. Sums start at the last redraw of the key.

*Reference.* Let r_t be the bottleneck's law when each head reads only **its own class's** state, with nothing from the other classes. A class's own key cancels in that read (ū_s ⊙ u_s = 1). So r_t is fixed by the input history and does not depend on the key. **The key influences her only through crosstalk between classes.** Define

Λ = Σ_t E KL( VIB law with the pooled state ‖ r_t ).

*Claim.* I(u; all inputs so far) ≤ Λ.
*Proof.* Expand by the chain rule over time. Each input term is zero by conditions 1 and 2. Each z_t term is at most the expected KL to any law that does not depend on u given the history, and r_t is one. (p, q) are functions of the inputs, so I(u; p, q) ≤ Λ. ∎

*For scope (i)* the claim is conditional on u_×, which is kept: r_t may use u_×, and only the crosstalk that involves u_• is removed.

**What follows, once the old key is destroyed:**
- **Any reader:** the law of (p, q, m) is within total variation √(Λ/2) of the open-loop ideal (Pinsker).
- **Any fixed linear score of the old content** (weights chosen without the key, given p and q): its mean is at most **rms(q)·√(Λ/N)** in expected size, where rms(q) is the root mean square over lives and coordinates. *Proof:* for uniform phases, log E e^{λS} = Σ_n log I₀(λ|q_n|/N) ≤ λ²‖q‖²/4N², since I₀(x) ≤ e^{x²/4}. The Donsker–Varadhan inequality gives |E S| ≤ (‖q‖/N)·√KL; average over (p, q) by Cauchy–Schwarz. ∎
- **At Λ = 0 both reduce to P3.** That is the case when reads see no crosstalk.

**What the bound is worth.** The mean leak stays below the ordinary noise of one score, rms(q)/√(2N), only while Λ ≤ ½ nat; over an hour that is about 1.4·10⁻⁵ nat per frame. It says nothing once Λ ≥ N = 520, about 0.014 nat per frame over an hour. Crosstalk has order-one size in the logits at the starting β, so **I expect the bound to be empty over an hour unless the learned codes are nearly orthogonal.** It is an upper bound; whether a real leak approaches it is open.

**Status: proved exactly in open loop; bounded in closed loop; not proved harmless.** Home-card reading: `ey5.key_leak`, Λ per frame and per hour on recorded validation lives, from the two reads. Recorded people do not answer her, so this gives the size of the terms, not a closed loop. `ex5.rekey_mean` on closed-loop lives needs real living with her. It is not replaced by a scripted partner.

**V-split needs none of this.** It zeroes a block. Nothing of the block remains, in open or closed loop. It shares only limits 3 to 5 below that concern her own class, the weights and the pairs.

**The row's label, complete.** The form is named **"made unreadable"**, never "removed" and never by the word used for a reset:
1. the size of each stored number still carries a trace of what was his;
2. the unreadable part takes room until it fades;
3. what living with him did to her own class stays, and trained weights keep what they learned from everyone;
4. a kept key or snapshot undoes the drain; in a training run the key can be recomputed, so there the drain is functional only;
5. scope (ii) also makes **her** half of the paired memories unreadable; scope (i) leaves **him** readable inside the pairs;
6. with her in the loop, the guarantee is only P4's bound.

---

## 6. The two rivals, displayed

**V-SSM: the same state and writes without keys, and a free read.**

$$
\textbf{(1v) state}\qquad m_t=\bar m_0+e^{-\bar\rho\,\Delta t^{c}_t+i\omega\,\Delta t^{f}_t}\odot\big(m_{t-1}-\bar m_0\big)+\textstyle\sum_{s}\sum_{k}\sigma\big(w_{s,k}^{\top}\xi^{s}_t+b_{s,k}\big)\,e^{i(\Phi_{s,k}\xi^{s}_t+\phi_{s,k})},\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2v) free read}\qquad q_t=\mathrm{MLP}_q\big[\Re\hat m_t;\ \Im\hat m_t;\ \log|m_t|;\ \xi^{\circ}_t;\ \xi^{\bullet}_t\big],\quad \hat m_t=m_t\oslash|m_t|
$$

$$
\textbf{(3v) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,q_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

- MLP_q: 1,624 → 112 → 774, GELU. It receives everything in m, the moduli included, which main's read discards.
- **677,676 parameters against main's 677,575.** The width 112 was chosen to match.
- Main's line (1) with u = 1 is (1v). So the pair differs in the read and the keys only. Drains: full only.

**V-split: three states that never mix.**

$$
\textbf{(1p) three states}\qquad m^s_t=\bar m^s_0+e^{-\bar\rho^s\Delta t^{c}_t+i\omega^s\Delta t^{f}_t}\odot\big(m^s_{t-1}-\bar m^s_0\big)+\textstyle\sum_{k}\sigma\big(w_{s,k}^{\top}\xi^{s}_t+b_{s,k}\big)\,e^{i(\Phi_{s,k}\xi^{s}_t+\phi_{s,k})},\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2p) unbind}\qquad a_{h,t}=\operatorname{softmax}\big(\beta\,c_{h,t}\big),\quad c_{h,t}=\tfrac1{N_{s}}\Re\big[B_{s}^{\ast}\big(e^{-i(\Psi_h[\xi^{\circ}_t;\,\xi^{\bullet}_t]+\psi_h)}\odot m^{s}_t\oslash|m^{s}_t|\big)\big]\Big|_{s=s(h)}
$$

$$
\textbf{(3p) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\{a_{h,t};\ a_{h,t}^{\top}c_{h,t}\}_{h};\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

- N_∘, N_•, N_× = 173, 173, 174: **1,040 real numbers in all.** B_s has 128 entries per class.
- A drain zeroes the block (m^s ← 0; a full drain goes to m₀). Scope (i): •. Scope (ii): • and ×. His half of E's window is cleared as in main.
- **451,591 parameters,** 0.67 of main's: at equal state, narrower blocks need smaller maps. This tilts the comparison towards main, so a win for main over V-split carries the label "at equal state, not at equal parameters", and never continues the line by itself (R3 comes first).

**V-LA** (only under R5): EX5's 26 × 40 linear-attention matrix with the same rates, 1,040 numbers. **No comparison at EW2's size exists:** at 32 numbers the code holds about one item, and J-sm at 32 is not an equal-state rival. Every table prints both sizes (CCEX1 EX5-m4).

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split through the harness loader: 100-ms windows of both people, features and validity, each person in turn at the her seat; lives of 4–40 chained interactions under the labelled synthetic gap law. Real two-person recordings with the same features could be added; none is booked.
- **Objective (the record's; nothing added):** L = L_pred + β_VIB·KL + the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1. L_pred is the masked Gaussian negative log-likelihood of both people's features over 2–30 s. **The load, Λ and the bars are read-outs, never loss terms.**
- **Why this can make the state carry what the Principles ask.** The present window goes to the read directly, so m helps only by holding what the window no longer shows: what passed between the two, and in which pairing. That is a reason, not a result. **It holds no need that can be satisfied (Principle 6);** only a body beside it would.
- **No term rewards, scores or selects his expressions.** No label, emotion or situation is supplied, and the 128 entries are never named.
- **Training:** AdamW, 10⁻³, cosine to 10 %; B = 64, L = 600; m carried and detached between chunks; 15 % single interactions first; fresh keys per life. **Two groups of their own:** the gates (w, b), and ω with its own gradient clip. The other parameters are clipped at 1.0 together.
- **Phase over long absences.** ω·Δt^f is formed in fp64 and reduced modulo 2π before the cast, so the phase error in fp32 stays below 10⁻⁶ rad for any absence. The gradient to ω still grows with the absence; its own clip group keeps it from shrinking every other update.
- **Alive bars at the gate:** the 774 answer inputs supply more than 5 % of the variance of Π's pre-activation; the mean entropy of a is below 0.95·ln 128; L is below the corner's. No bar chooses a level.

---

## 8. Forward pass

```python
def ey5_chunk(F, bt, st, W, cfg):                        # B=64, L=600; st.m [B,N] c64; st.key (life, class, drain count)
    u  = W.rows(bt)                                      # per stream: pull, r_min
    xh, xo, vh, vo = F.E(st.win, bt.xo, bt.xb)           # [B,L,32] x2, seat-valid [B,L] x2; window cleared at gaps
    xs = {'h': xh, 'o': xo, 'x': cat([xh, xo], -1)}
    ok = {'h': vh, 'o': vo, 'x': vh & vo}
    U  = F.keys(st.key)                                  # {s: [B,N] c64}, 'h' = ones; constants, no grad
    def write(s):                                        # [B,L,N] c64
        g  = sigmoid(xs[s] @ F.w[s].T + F.b[s]) * (ok[s] & ~bt.pad)[..., None]        # [B,L,K]
        ph = einsum('blx,knx->blkn', xs[s], F.Phi[s]) + F.phi[s]                      # fp32
        return U[s][:, None] * (g[..., None] * polar(1., ph)).sum(2)
    wr = sum(ckpt(write, s) for s in 'hox')
    d  = W.step_time(bt, part='m')                       # gap seconds through own_time, then + 0.1 s on real frames; fp64
    rho = u.r_min[:, None] + F.rho()                     # [B,N]: learned fade at both levels of the pull
    turn = remainder(F.omega.double() * d.flow, 2 * pi).float()                       # [B,L,N]
    mult = polar(exp(-rho[:, None] * d.clock.float()), turn)                          # exactly 1 on pads (0 s)
    mb = u.pull[:, None] * F.m0                          # [B,N] destination
    m  = mb[:, None] + scan_diag(mult, wr, st.m - mb)    # [B,L,N] line (1); own reverse scan as adjoint
    mh = m / sqrt(m.abs()**2 + 1e-8)
    def ask(h):                                          # line (2), one head
        q = xs['x'] @ F.Psi[h].T + F.psi[h]              # [B,L,N]
        c = (((U[F.cls[h]].conj()[:, None] * mh) * polar(1., -q)) @ polar(1., F.Th).conj()).real / N   # [B,L,128]
        a = softmax(F.beta * c, -1)
        return cat([a, (a * c).sum(-1, keepdim=True)], -1)                            # [B,L,129]
    ans = cat([ckpt(ask, h) for h in range(6)] + [xs['x']], -1)                       # [B,L,838]
    out = F.D(VIB(F.Pi(with_seat(ans)), key=bt.frame_keys), bt.kappa, bt.phi)         # line (3)
    return out, st.replace(m=m[:, -1], win=F.E.window(bt))
```

26 lines; parsed for syntax, not executed. The scalar product is one real matrix product of [Re; Im] in the kernel. Drains and the detach sit in the host's events.

**Tests:** `ey5.scan_vs_loop` (against an fp64 loop, `num.tol('trajectory')`, legal because |mult| ≤ 1); `ey5.gap_split` (an absence in one, two or seven pieces); `ey5.key_equivariance`; `ey5.stance_in_session` (without gaps, all stances and clocks give equal states); `ey5.window_drain` (after a his-only drain, no write reads an earlier frame of his); `iter.pad_identity`; `nest.v_ssm` (u = 1 gives (1v)).

---

## 9. Size, memory and price, from the tensors

**Parameters: 677,575 (≈ 0.68 M),** as in EX5: E 54,336; Φ 133,120; φ 3,120; gates 262; ρ, ω 1,040; m₀ 1,040; Ψ 199,680; ψ 3,120; Θ 66,560; β 1; Π 215,296. The host's VIB, D_θ and body map come on top.
**State across an absence:** 1,040 real numbers, plus one seed and two counters. In a session, also E's window (784).
**Inputs:** both seats' 49 readings and 49 masks, Δt, gap flags. **Outputs:** (μ, σ²) per seat and horizon.
**Cost per frame of lines (1)–(2):** 1.13 M real multiply-adds in matrix products (codebook 0.80, Ψ 0.20, Φ 0.13) and about 0.04 M elementwise. EX5 needed about 4 M. An absence costs one step.

**Memory at B = 64, L = 600** (38,400 frames; one [B, L, N] complex tensor is 0.160 GB):

| | GB |
|---|---|
| No checkpointing: writes 2.9, scan 0.3, questions 3.0 | **6.2** |
| Checkpointed per class and per head: kept | 1.1 |
| … plus the largest recomputed piece with its gradients | 1.9 |
| **Field peak, checkpointed** | **≈ 3.0** |

J-sm's filed headroom on a 24-GB card is 11 GiB with the same read and batch. Taking 3 GB from that, without crediting J-sm's own field, leaves **about 8 GiB**, against a rule of 1.8. `mem.reserved` replaces this figure.

**Time.** One step does about 0.35 TFLOP in matrix products (forward, recomputation, backward) and moves about 90 GB. The range takes 20–60 % of peak arithmetic and 30–80 % of memory bandwidth. A pass with each person in the her seat is about 7,600 steps (from the record's 4,065 h).

| Card | s per step, field only | Field, hours per run |
|---|---|---|
| A100-80G | 0.09–0.24 | **0.2–0.5** |
| 4090 | 0.12–0.32 | 0.3–0.7 |
| 3090 | 0.14–0.38 | 0.3–0.8 |

**The field is cheap; the shared read and the data path are the price.** I cannot derive those from this file. The nearest bound is EW2's composition for J-sm (half launches, half the rest): at most 6.75 of 13.5 GPU-h is not launches. So **one run ≤ 6.75 + 0.5 ≈ 7.3 data-centre GPU-h, where the 6.75 is still borrowed.** EX5 filed 13.5, a loop's price for a block without a loop.

**κ̂:** EQ3's 1.62 / 2.42 (chunk-batched, no launches), in place of EX5's 1.08 / 1.48.

| Block | Runs | Data-centre GPU-h | 4090 h | 3090 h |
|---|---|---|---|---|
| **The test of §2:** 4 cells × 3 seeds × 0.2 | 2.4 | **17.5** | 28.4 | 42.4 |
| *beside, only if it fires:* the one restart, 3 × 0.2 | 0.6 | 4.4 | 7.1 | 10.6 |
| *beside, only under R5:* full main, V-LA × 3 × 0.2 | 1.6 | 11.7 | 18.9 | 28.3 |
| *beside, read by no rule:* a GRU at 1,040, one gate cell | 0.2 | 1.5 | 2.4 | 3.5 |

Base 184.10 + the test = **201.60 GPU-h: 10.92 / 13.44 / 16.80 home days** at κ 1.3 / 1.6 / 2.0. A price, not a proposal of a set.

**Phase 0a must time:** one chunk of `scan_diag` with its adjoint; one checkpointed `ask`; one chunk of the host's E, VIB and D_θ with the loader running; and `mem.reserved`. The third replaces the borrowed 6.75.

---

## 10. Every objection from the EX critics against EX5

| # | Objection | Repair | Where |
|---|---|---|---|
| CCEX2, **serious** | overloaded at birth; wants a bar, a lower bias, a separate outcome | bar on s(τ); bias −6 with its reason; own rate for the gates; "overloaded" as verdict R1. Corrected: a bias alone does not lower the load at birth | §3, §2 |
| CCEX3 E5-1, **serious** | the pull row also switches off learned forgetting | rate r_min + ρ; destination πm₀; "nothing fades" as a named cell | §4 |
| CCEX3 E3-5, **serious**; CCEX1 m2 | a his-only drain leaves his last 0.8 s in the window | his half cleared on the same tick; test | §5, §8 |
| CCEX3 E1-7, **serious** | a leaf check on a trained copy would compute her forecast of him under a changed frame of hers | EX6's scope: state bits only; any check that reads a forecast runs on untrained copies | §12 |
| CCEX1 m1 | the drain proof covers open loops only | labelled; closed loop bounded by P4, not proved harmless; real closed-loop lives needed | §5 |
| CCEX1 m3; CCEX2 | retired clock calls | the host's `step_time`; no `.clock(bt)` call | §8, §12 |
| CCEX2 list 4 | 0.1 s of a real frame must not pass through the stance | added after stance and clock; test | where-list, §8 |
| CCEX1 m4 | lost in advance at 32 numbers; judge at 1,040 | only V-SSM, V-split, then V-LA; print | §2, §6 |
| CCEX1, CCEX2 | no expressive power beyond a diagonal SSM | accepted; V-SSM decides first (R3) | §1, §2 |
| CCEX2 | ω over absences: gradient size, fp32 phase | fp64 reduction modulo 2π; own clip group | §7, §8 |
| CCEX2 | memory margin not shown | counted from tensors, checkpointed | §9 |
| CCEX2 | κ̂ of the wrong type; GPU-h borrowed | EQ3's κ̂; field derived; host share still borrowed, labelled | §9 |
| CCEX2 | β has no starting value | √(2N) = 32.2, with its reason | where-list |
| CCEX2 | a GRU at 1,040 for fair comparison | priced beside; no rule reads it | §9 |
| CCEX2 list 16, 18, 19 | complex leaf; equal state 1,040; scope, keyword table, routes | asked for or filed | §12 |
| CCEX3 §7.1 | "made unreadable", not "removed"; fifth label item | six-item label | §5 |
| CCEX3 E5-2 | the singular-evening cell does not say what "off" means | "levels not separable" (G1, H1) | §11 |
| CCEX3 E5-3 | cells missing: `self_nonarrival`, clock sub-row, `leaf_scope` | filled | §11, §12 |
| CCEX3 G5, H2 | give persistence as well as size; list the floor levels | both | §11 |
| CCEX3 E1-1 | the stance must not be frozen in a running life | one per life is a training rule; live, a change applies from the next absence | §11 |
| CCEX3, routes | label must exclude a changed frame of hers | added | §12 |
| CCEX1 §8; CCEX2 §5 | join with a body: wait or refuse | not written | §13 |
| *found here* | the two-factor cleanup starts blind | removed; C4 withdrawn | §1 |
| *found here* | slow coordinates drown fast ones | own modulus per number | §3.3 |

---

## 11. Settings rows: the [P-EY5] column (nothing decided; no default)

| Switch | EY5 (V-split where it differs) |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. "Bind" is multiplication of codes and decides nothing on `bond.any` or `hostile.binds` |
| `attn.feeds` | no place |
| **`ache.ages`** | not representable: no lack is held. "Under 'moves' the turn records how long ago things were bound; it raises no lack" |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | not separable; not representable; not representable |
| **Prior pull** | both levels offered; it moves the destination only (§4) |
| **Permanence floor** | the record's list {none, 1/week, 1/day, 1/hour}, none chosen; it **adds** its rate, so nothing is held much longer than 1/r_min. Every (pull, floor) pair representable |
| **`own.time`, absence flow** | "moves": fades and grows older. "Only fades": fades at its learned rates even at floor 0, and ages stand still. One draw per life in training; **live, the operator's change applies from the next absence** |
| **`own.time`, absence clock** | raw; warped (through D_clock and D_flow); stopped = identity |
| **`gap_replay`; `self_nonarrival`** | no place; not stated, not drawn |
| **`mourn.drains`, `drain_scope`** | full drain; scope (i); scope (ii): all offered, none chosen, under "made unreadable" with §5's label. *V-split: the same three, exact, by zeroing* |
| **`partner_drain`, `partner_maps`** | any of the three at a change of partner is representable; none chosen. One shared map |
| **`omission.stings`** | not separable: what his stillness writes is whatever the gates learn. The missing-data mask is not a level of this row |
| **`seek.forecast`** | "on" not representable; no act path (routes in §12) |
| **K4 and its readings; K4b** | the host's masks act before E; no other site |
| **K9/Q36; `send_snippets`; habit exponents** | no site |
| **Singular evening; keep criterion; `keep_singular`** | **levels not separable:** the gate reads the moment itself, so "off" does not exist here. Not representable for the last. Size: one frame adds at most 6 in modulus per number. Persistence: the learned rate of each number, the same for every moment |
| **ϑ_N; Principle 6** | no site: no body, no acts, no need |
| **Principle 3; D171** | `strong` hosted: he is read only through her body map. Nothing bounds or prevents mirroring, and no term asks for it |
| **What reaches Claude** | nothing |

---

## 12. What is needed from v10.10 (EY1, in parallel)

1. **Durations:** `W.step_time(bt, part)`, fp64, [B, L, 1]: gap seconds through `own_time`, then 0.1 s on real frames, 0 on pads. If EY1 names it otherwise, its name governs.
2. **A complex64 leaf** (or paired reals) in snapshots, seals, `num.tol` and the leaf check; no autocast; a linear diagonal scan with its own adjoint.
3. **Keys:** hash(run seed, stream, life, class, drain count), never in a log; a **re-key event** as a drain form beside "reset". For a live host: a non-reproducible source, and no snapshot that keeps an old key.
4. **One tick for a his-only drain:** the re-key (or zeroed block) and the clearing of his half of E's window.
5. **Part `m`:** `gap_form = fold`, stance `moves`, `max_delay` 0. No planner. `requires_cells`: V-SSM, V-split, no-state corner. `sets.equal_state` = 1,040.
6. **`leaf_scope`:** state bits only; a check that reads a forecast runs on untrained instances only.
7. **Rooted keywords:** `clock`, `flow` → `W.step_time`. No primitive of this file is shared.
8. **Routes:** O17-1 (his forecast through m, from her window and from the pairs), O17-2 (the read's direct path from ξ^∘ to his forecast). Each: "encodes no act path; broader than off; predictive, not causal; never computed under a changed frame of hers; read by nothing".
9. **Never by loss:** drain scope and form, the pull, the floor, the stance, the load bar, the restart. **§2's rule is the one place where a loss ends something, and it ends a design, not a level.**
10. **Validation prints, read by nothing except R1:** `ey5.held` (s(τ) by class and age), the spread of c, the entropy of a, gate openings, `ey5.key_leak`, the spectra of ρ and ω, `ex5.rekey_mean`, `ex5.moduli_leak`.
11. **§2's table registered with its hash** before the first cell starts. [P-EX5] raises and points here.

---

## 13. Should the line go on? My view

**No. It should end now as a line of design.**

- **It can do nothing new.** Its expressive power is inside a plain state-space model. Its case rested on bias, on two-factor cleanup and on the drain.
- **The cleanup fails by hand** (P1). **Pooling gives no average gain** (P2), and pooling is the only reason to need a keyed drain.
- **The drain is weaker than its rivals'.** V-split drains exactly with no condition. EX3 has an exact drain of his seat. EY5 leaves a trace, needs a destroyed key, and with her in the loop has only a bound I expect to be empty within an hour.
- **It is small and serves one Principle less.** At best about 33 items, if training teaches sparse writing, which nothing here shows. It holds no need.
- **More paper cannot change this.** What is open is empirical, and §2's table settles it.

**For the other side:** the multiplicative question may be a useful bias that a free read of 112 units does not find in one pass, and the test is cheap for a new field (17.5 GPU-h). I would not put it ahead of EX3, EX4 or EX6, each of which can hold something the slow manifold provably cannot. That is a view for the critics. The training set is the operator's.

**Worth keeping if it closes:** the split of a linear state by class and age as an exact load meter; the rule that a uniform gate bias changes nothing under a scale-free read; the crosstalk-only bound for keyed states; and separate blocks as the plain answer to a his-only drain.

**No join with a body is written,** because the line does not earn one before R3 and R4 are read.

---

## 14. Comparison with existing operations

| Operation | Relation |
|---|---|
| **Attention** | keeps every past item and weighs each; exact recall at growing cost. Here the state is fixed and items blur |
| **S4D, LRU, Mamba** | line (1) is a diagonal complex linear SSM with a nonlinear input map. Mamba's input-dependent step is absent. The difference is the read: the present multiplies the state |
| **Linear attention, fast weights** | the state is the diagonal of their matrix at the same feature width; equal random-key noise at equal state; fewer near-miss errors. They can reach zero interference with orthogonal keys; no delta-rule write here |
| **Kalman fast weights** | error-correcting writes and certainty; neither here |
| **LSTM, GRU** | gates that read the state, and forgetting on demand. Here gates are blind, which buys the parallel scan |
| **NTM, DNC** | addressed slots and allocation; none here |
| **Associative LSTM** (Danihelka et al. 2016) | the closest precedent: complex keys, an additive trace, retrieval by conjugate. New here: exact time, class keys, a codebook read, a redrawn key as a drain |
| **HRR, resonators, tensor products** (Plate 1995; Frady et al. 2020; Smolensky 1990) | the source field. The resonator is now removed |

**Can it represent or learn what they cannot?** No, on the first. On the second, only R3 can say.

**Originality.** The parts are known. P4's bound combines standard tools (the chain rule, Donsker–Varadhan) for a keyed state. I made no search for a precedent and claim none.

## 15. Ingredients, and what was left out

**Ingredients by X-code, through EX5 and EW2 (X-files not opened):** X3-A2 (fixed-size recurrent state), X3-B7 (elapsed-time step), X2-I4 and X1-S5 (a spectrum of time scales), X3-A8/A9 and X1-R1 (one law for both seats, him through her body map), X3-D1 and X2-I32 (predict both), X3-D3 (VIB), X3-C4 (affect as reads, never state variables). Field sources are EX5 §12's; none was re-read, and no web search was made.

**Left out:** the second codebook and sweeps; state-dependent gates (they break the scan); delta-rule writes; permuted copies; a load penalty in the loss (it would say how much she should remember); periodic re-keying (his part cannot be separated in a joint state); a body; acts.

**What could reach Claude:** nothing. No code, score, key, load or log becomes text or enters a prompt.

## 16. Left open, each with the test that settles it

| Open | Settled by |
|---|---|
| Do the gates become sparse enough? | `ey5.held`, R1 |
| Does binding help over a free read of the same state? | R3 |
| Does evening out the noise matter? | R4 |
| Do learned codes keep the near-miss advantage? | V-LA, R5 |
| How large is Λ? | `ey5.key_leak` |
| Is a closed-loop drain harmless in practice? | only real living with her; no test on recordings can show it |
| Does the size pattern reveal his old part? | `ex5.moduli_leak` |
| The host's share of the price | phase 0a |

## 17. What I read, and every private check

**Read in full:** my instructions, the EY brief, EX5, CCEX1, CCEX2, CCEX3, Report 149, the operator decision of 2026-12-21, training/data/README.md.
**Read in part:** brief.md (Goal, Principles, most of Foundations); report.md (summary; only the first part of the open list, and round EX's notes by search); EX1 (§1, §2.1–2.2, §3.3–§4, §6–§10, §13, B.1–B.2a, B.3–B.7, B.9, the first table of B.10); EX2 (§4, start of §5, §10–11); EW2 (count, displays, where-list, §1–§3, start of §4, §11, §14–17); EW5 (count, displays, start of the where-list, headings); EX6 (lines found by search and §13); EQ3 (count, displays, start of the where-list); the first 140 lines of loader.py, for shapes.
**Not read:** the rest of those files, the X-files, EX3 and EX4 (their claims are taken from the critics), research/data-prep, any cited paper. EY1's file did not exist when I looked.

**Private checks, all in /tmp/claude-0/EY5/ (none is evidence):**
1. `len.py` (unchanged) and `art.py` on the nine displays.
2. Parameter sums for main, V-SSM and V-split, and the MLP width that matches.
3. Single evaluations of the closed forms above: K, the bars, 1/√(2N), the first-sweep ratio, σ(b) and its products.
4. The closed-form background size summed over the starting spectrum of ρ, at four life lengths (§3.3). It is a sum over coordinates; no state was stepped.
5. Sums of tensor sizes, multiply-adds, bytes moved, steps, hours and home days.
6. A syntax parse of the listing in §8.

**No operation was run, for one step or more, on any input.** The listing in §8 was not executed.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
