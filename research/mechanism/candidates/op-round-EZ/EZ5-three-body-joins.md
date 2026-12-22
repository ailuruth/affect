# EZ5: three body joins side by side, on one need-read text, one sham, one hold test and one set of cells

Designer EZ5, round EZ, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EZ5 row of op-round-EZ/00-brief.md. It joins EY2 (**rn**, reaction network), EY4 (**nf**, neural field) and EY3 (**ph**, exchange state) with EW5's body (**𝒮**). Hosted as **[P-EZ5]** on v10.11, which EZ1 writes in parallel and I have not read. EZ2 and EZ4 repair the plain states in parallel; §8 says what is taken from them. **Nothing was trained, simulated or opened. Nothing is ranked or chosen.**

## Count and length, first

- **Three display lines in each of three settings, each one assignment** (a tuple counts as one, CCES1's R-S1). Each setting is a complete operation.
- **Every join is shorter than its parent**, on every footing.
- **Convention:** CCEH1's `len.py`, unchanged, labels included. For a join: weak = displayed − 27; R sym. = displayed + 20; R wr. = displayed + 103 (binding), as EW2 and the EY files count.

| Setting | Lines (1·𝒮) / (2) / (3·n) | weak / R sym. / R wr. | Parent, R wr. | Change | of which notation | of which content | State rules |
|---|---|---|---|---|---|---|---|
| **rn·𝒮** | 267 / 81 / 129 | 450 / 497 / **580** | EY2 587 | **−7, shorter** | −19 | +12 | 2 (c, b) |
| **nf·𝒮** | 328 / 110 / 129 | 540 / 587 / **670** | EY4 694 | **−24, shorter** | −26 | +2 | 2 (y, b) |
| **ph·𝒮** | 392 / 117 / 129 | 611 / 658 / **741** | EY3 751 | **−10, shorter** | −12 | +2 | 2 (y, b) |

- **Notation (no change of meaning):** both people's codes are written once as ξ_t. That is all the shortening. It is not a simplification of the operation, and I claim none.
- **Content, +2 in each:** the key gets a constant entry, [ξ_t; 1] (§2.2). **Content, +10 in rn only:** the read sees c centred, y_t = c_t − 1/5 (§2.3).
- Line (3·n) is **the same string in all three settings**. So is the body's half of line (1·𝒮).

## The three equations

**rn·𝒮: which condition**

$$
\textbf{(1·𝒮) rates and body}\qquad \big(K_t,\ b_t\big)=\Big(r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k\,\xi_t\big)\odot\big(1+A\,c_{t-1}\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi_t=E\big(x_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) conversion}\qquad c_t=\Big(I+\tfrac{1-e^{-r_{\min}\Delta t^{f}_t}}{r_{\min}}\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}\Big(\bar c_0+e^{-r_{\min}\Delta t_t}\big(c_{t-1}-\bar c_0\big)\Big),\quad y_t=c_t-\tfrac15
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,y_t;\ \xi_t;\ \mathbf 1_r\,]+\Pi_d\big(y_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k[\xi_t;\,1]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**nf·𝒮: where on a scale.** y is EY4's z; only the letter changed.

$$
\textbf{(1·𝒮) profile and body}\qquad \big(p^f_t(s),\ b_t\big)=\Big(\operatorname{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\ y^f_{t-1}+W^f\xi_t\big\rangle+\kappa_f\,\mathbb 1[s=\varnothing]\Big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big],\quad \xi_t=E\big(x_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) field state}\qquad y^f_t=\bar y^f_0+e^{-r_{\min}\Delta t_t}\Big(a^f_t\,y^f_{t-1}+(1-a^f_t)\textstyle\sum_s p^f_t(s)\,\phi^f(s)-\bar y^f_0\Big),\quad a^f_t=1-\Delta t^{\rm m}_t/\tau^f_t,\quad \tau^f_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_f^{\top}\xi_t+b_f)}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,y_t;\ \xi_t;\ \mathbf 1_r\,]+\Pi_d\big(y_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k[\xi_t;\,1]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**ph·𝒮: how much, and in whose seat.** y is EY3's x; the new letter also ends a clash, since x was both the state and the input there.

$$
\textbf{(1·𝒮) exchange, loss and body}\qquad \big(J_t,\ R_t,\ b_t\big)=\Big(I_2\otimes(PQ^{\top}-QP^{\top})+\Omega\otimes B^{\top}\mathrm{diag}(\omega_t)B,\ \ C^{\top}\mathrm{diag}(\rho_t)\,C,\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \omega_t=\mathrm{shr}\big(g(s^{\circ},s^{\bullet})-g(s^{\bullet},s^{\circ})\big),\quad \mathrm{shr}(a)=a-\operatorname{clip}(a,-1,1),\quad \rho_t=\big[f(s^{\circ});\ f(s^{\bullet});\ k(s^{\circ},s^{\bullet})+k(s^{\bullet},s^{\circ})\big]_+,\quad s^r=[y^r_{t-1};\ \xi^r_t],\quad \xi_t=E\big(x_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) step}\qquad y_t=\bar y_0+e^{-r_{\min}\Delta t_t}\Big((I+\Delta t^{f}_tR_t)^{-1}\,\mathrm{cay}(\Delta t^{f}_tJ_t)\big(y_{t-1}+\Delta t^{f}_t(1-\|y_{t-1}\|^2)\,v_t\big)-\bar y_0\Big),\quad \mathrm{cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K),\quad v^r_t=\tfrac{5}{\sqrt{32}}\tanh(W\xi^r_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,y_t;\ \xi_t;\ \mathbf 1_r\,]+\Pi_d\big(y_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k[\xi_t;\,1]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**In words.** She carries a state that both people's behaviour writes. In rn it is a mixture in eight small pools, in nf the places of activity in four small spaces, in ph two seats, hers and her model of him. Beside it stands a small body of eight unnamed levels that fill and drain. When a level is short, the lack tilts how she reads what she carries. It never changes what is written. When nothing is short, the tilt is gone.

### Where-list

Everything not listed is the owner's: rn's symbols are EY2 §2's, nf's EY4's, ph's EY3's, the body's EW5's.

| Symbol | Shape | What it is |
|---|---|---|
| x_t; ξ_t | [B, L, 2, 130]; [B, L, 2, 32], used as 64 numbers | both people's 65 features and 65 validity bits; E runs on each seat separately with one set of weights. ξ^r_t is seat r's half. Exactly 0 for an absent seat |
| y_t | n = 40 in rn; 32 in nf and ph | what the read sees of the state |
| b_t | [B, L, 8] | her body, `engine.body.law.BodyLaw`, imported |
| W_k | [n, 65] | base key. Its last column w₀ multiplies the 1; unit norm at birth, no weight decay |
| W_d | [n, 8] | `NeedPort(d_q = n, H_d = 1)`, imported |
| Π_d | [256, n] | stored as Π̃_d/ρ_y with a fixed ρ_y (§2.4) |
| Π | [256, n + 66] with bias | the plain read |

- E's window, the durations, the floor's placement, the pull and the birth are the owners' and the host's.
- The three states never meet. These are three alternatives, not one model.

---

## 1. What this file adds

1. **Four faults in the shared read**, none named by a critic, each repaired once for all three joins (§2): the need could act at full strength when almost met; in rn it acted with nothing held; its size differed about sixfold between states by construction; and the sham could borrow a need from the same person.
2. **A limit all three share** (§3.2). After a long absence the *lack* is the same whatever the past was. What an absence leaves of this life in a join lies in the state alone. So "does it hold" decides what the need can be about.
3. **A cell nobody has booked** (§4.2): a body that knows only *who is there and for how long*. The body doubles as a clock, and the read is told no duration. Without this cell, a need-keyed gain could be a clock's gain.
4. **One hold test with two numbers** (§5), so that "which", "where" and "how much" show different patterns on the same ruler.
5. **An order** in which the first side-by-side reading costs 11.32 GPU-h booked (§7).

---

## 2. One need-read text

### 2.1 The module of record

```python
# engine/joins/need_read.py -- the one text of (3.n)'s need part. Owner [P-EZ5]. Used by rn.S, nf.S, ph.S, and GRU.S (4.2)
RHO = {'rn': 0.4, 'nf': 1.0607, 'ph': 0.1768, 'gru': 1.0}      # 2.4: largest RMS entry the form allows; engineering, fixed
class NeedRead(nn.Module):
    def __init__(s, n, rho):
        s.Wk = Parameter(cat([randn(n, 64) / 8, F.normalize(randn(n, 1), dim=0)], 1))      # [n,65]; last column w0, unit norm
        s.port, s.Pid, s.rho = law.NeedPort(d_q=n, H_d=1), Parameter(randn(256, n) / 16), rho
    def forward(s, y, xi, dn, *, perm=None):                   # y [B,L,n]; xi [B,L,64]; dn [B,L,8]; perm [B*L] or None
        base = (xi @ s.Wk[:, :64].T + s.Wk[:, 64]).flatten(0, 1)[:, None]                   # [B*L,1,n]
        q, q0 = s.port(base, dn.flatten(0, 1), perm=perm)      # key and its twin at no lack: same ops, same bits
        return (y * (q - q0).view_as(y)) @ s.Pid.T / s.rho     # [B,L,256]; added to Pi's output for both people's reads
```

No other file defines the tilt. EW5's B and C and EW2's J-sm·𝒮 keep their own reads; this file does not change them. J-sm·𝒮 has the fault of §2.2, and its owner may take the same two tokens.

### 2.2 Fault 1: a need that is nearly met could still act at full strength

- **By hand.** The parents' key is nrm(W_k[ξ°; ξ•] + W_d d̂). Suppose ξ = 0. For any d̂ with W_d d̂ ≠ 0, however small, the key has length 1 and its twin is 0. The need's effect then does not shrink as the need is met. It jumps to nothing only at exactly zero.
- **When.** On a real frame on which neither person is observed: missing data, or K4's masks, which act before E. Just after an absence the window is nearly empty, so ξ is small and the same effect appears in part.
- **Why it matters.** Principle 6 asks that the pull *fades* as the need is met.
- **Repair (+2 tokens).** The base key is k_t = W_k[ξ_t; 1], so it is w₀ at ξ = 0. Then ‖q_t − q⁰_t‖ ≤ min(2, 2‖W_d d̂_t‖/‖k_t‖), which goes to 0 with the lack wherever k_t ≠ 0.
- **Limit.** Training could still bring k_t near 0 for some input. `port.base_min` prints the smallest ‖k_t‖ and its 1 % quantile.

### 2.3 Fault 2: in rn the need acted with nothing held

- **By hand.** At the even split, c = 1/5 everywhere and EY2's term is Π_d(q − q⁰)/5. That depends on the need and the present input only. In nf and ph the term is 0 at state 0. One text would then have meant two things, and rn could show a "need-keyed gain" without using its state.
- **Repair (+10 tokens, rn only).** y = c − 1/5 is 0 at the even split. Π has a bias, so Π[y; …] can represent exactly what Π[c; …] could. Only the state-free part of the need's path goes.
- **The centre is the even split** and not c₀, because c₀ is learned and would move the zero during training. The even split is the state in which no quantity stands out.
- **Counting.** Pools sum to 1, so y sums to 0 in each pool: 40 entries, 32 of them free.

### 2.4 Fault 3: the need's strength differed by the state's units

- **The largest root-mean-square entry each form allows, by hand.** rn: a pure pool gives 0.8² + 4·0.2² = 0.8, eight pools 6.4, so √(6.4/40) = 0.40. nf at the birth gain 1.5: ‖φ‖² = 4α² = 9 per field, so √(36/32) = 1.06. ph: ‖y‖ ≤ 1, so √(1/32) = 0.18.
- **The effect.** With the same start and learning rate for Π_d, the need would act about six times harder in nf than in ph. The one ladder rule would fire on units.
- **Repair (0 tokens).** Π_d = Π̃_d/ρ_y with ρ_y those three constants. Any Π_d can still be reached; only the start and Adam's step size are put on one scale. **ρ_y is an engineering constant, never moved by a loss.**
- **Limit.** This matches the largest sizes, not the typical ones. `port.y_rms` (the actual RMS of y over ρ_y) stands beside every need result.

### 2.5 What the one text guarantees

Any parameters; no acts; one step.

- **N1, silent when met.** At d̂ = +0 key and twin have the same bits (EW5's port), so the tilt is 0 and the read is the plain read. An exact zero may differ in its sign bit (EW5's U2).
- **N2, fades as it is met:** §2.2's bound.
- **N3, selects and does not invent.** At y = 0 the need has no effect, now in all three.
- **N4, never writes.** Nothing carried reads d̂, q or the twin. So the state's update is, bit for bit, the plain state's at equal parameters, and **every proof of EY2, EY3 and EY4 about the state holds word for word in its join.**
- **N5, the same body.** Nothing in b's update reads the state. With copied body parameters and the same stream, b and d̂ are the same bits in all three joins (`join.body_same`).

*Limit of N4:* training is not separate. The port sends gradient into the state's parameters, so a trained join is not the trained plain state with a body added.

---

## 3. What each join can satisfy, hold and drain, at equal state

Each carries **40 free numbers**: 32 in the state and 8 in the body (rn stores 48).

### 3.1 The table

"Held" has one meaning here: *still tells two pasts apart after an absence under "moves"*, by §5's test. It is not the keep code's "hold" (H3).

| | rn·𝒮 | nf·𝒮 | ph·𝒮 |
|---|---|---|---|
| **Satisfy** | the body only: eight levels, each with a point at which the lack is exactly 0 | the same body, the same bits (N5) | the same |
| **Does meeting a need end what is held?** | **No** (N4). A held condition stays on | **No.** A peak stays | **No.** Held content stays |
| **Can the state look like a need?** | yes: a condition can go along with a lack | yes: a peak can form while intake is low | yes: content can |
| **Hold: what kind** | *which* of several separate conditions, at least two if `rn.n_rests` ≥ 2 | *where* on a ring (up to 8 positions), and whether anything stands (4 facts) | *how much* along learned directions, per seat |
| **What holds it** | mutual speeding-up, proved on every grid | symmetry of the form, while a peak can stand | loss gates that are shut |
| **What it cannot hold** | graded amounts in general; three or more conditions that exclude each other with none above or below them | the position without drift; anything past its horizon without a label | anything pushed away, since nothing pulls it back; an angle that is true to the clock |
| **After a small push** | returns, inside its side | the shape returns, the position may not | does not return |
| **Can training miss it** | yes: one rest | yes: gain below the onset | yes: gates left open |
| **Born holding something?** | no: one rest | **yes, at gain 1.5**: peaks can stand from birth | meant not to: gates start slightly open. §5 measures it |
| **Full drain** | c → c₀, window cleared | y → ȳ₀'s birth value, window cleared | y → y₀, both windows cleared |
| **His-only drain of the state** | not representable in this joint form (EZ3's form has one) | not representable | exact: his seat and his half of the window; what he changed in hers stays |
| **His-only drain of the body** | EW5's two forms, one of them not representable; neither chosen | the same | the same |

- **No join offers a complete his-only drain.** In ph·𝒮 his seat can be emptied, but b mixes both people's readings in one rate network. *Bound, by hand:* both rates are at least 1/172,800 s⁻¹, so what he put into b shrinks at least as e^{−2D/172,800} over D seconds in which the body moves. Half is gone after at most 16.6 h, 99 % after at most 4.6 days. Under "only fades" the body stands still in an absence, and that time does not count.
- "Only fades" at floor 0 holds everything in all three. It says nothing about the form.

### 3.2 After a long absence, the lack no longer knows this life

**Proposition R.** Take two pasts with the same inputs from the start of an absence on. Under "moves", with D the flow time of the absence, on every real frame afterwards

> |b − b′| ≤ e^{−2 r_lo D} and |d̂ − d̂′| ≤ e^{−2 r_lo D}, per variable, with r_lo = 1/172,800 s⁻¹.

*Proof.* At equal inputs both are stepped by the same map b ↦ A b + B, with A = e^{−D(ι + ℓ)} over the absence and ι, ℓ ≥ r_lo; b lies in (0, 1). Later frames have A ≤ 1. The map b ↦ [θ − b e^{−T_a ℓ}]_+ has slope at most 1, and ℓ reads the present frame only. ∎

| Absence | 1 hour | 1 day | 1 week |
|---|---|---|---|
| Upper bound on what is left of a difference in the body | 0.96 | 0.37 | 0.0009 |

These are the slowest rates the form allows. At birth the rates are set between 30 s and 1 h, so a day already erases it.

**What follows, by algebra.** On reunion the need's term is Π_d(y ⊙ Δq). Δq depends on the frames now present and on a lack that is the same in every life. So **the need can treat two reunions differently, beyond what is seen now, only through y.** If y holds nothing, every reunion after a long absence meets the same need in the same way. Whether that matters to the forecast is open.

---

## 4. One sham and one set of cells

### 4.1 The sham: another stream's need

- **V-N.** d̂ comes from another stream of the batch, by one derangement per chunk. Body, port and training are unchanged. The three joins use the same key, so stream i borrows from the same stream j in all three.
- **Fault 4.** `need.derange` only forbids i = j. One person can sit in several slots (CCEY2 on EY6). Then the sham may hand a stream the need of the same person, and the sham looks better than it should.
- **A second, smaller point.** The absence stance is drawn per stream. A stream whose body stood still could borrow a need from one whose body moved.
- **Repair (0 tokens).** The derangement takes a unit index (streams that share a person share an index) and works inside each stance:

```python
def derange(B, key, *, unit=None):                             # law.py; unit None: every slot is its own unit
    unit = arange(B) if unit is None else unit
    o = randperm(B, key); o = o[argsort(rand(B, key)[unit][o], stable=True)]       # units contiguous, in random order
    g = int(bincount(unit).max()); assert 2 * g <= B
    perm = empty(B, long); perm[o] = roll(o, -g); return perm
```

*Proof.* In o every unit fills one run of at most g places. A shift by g leaves the run going forward. It could come back round the end only if B − g ≤ g − 1, which 2g ≤ B rules out. ∎ If a stance has too few streams, both are pooled and the header says so.

### 4.2 The set, the same for every join (gate scale, 0.2 of a run)

| Cell | Change | Refutes, if the join does not beat it by more than the seed spread on lives of at least 4 interactions |
|---|---|---|
| **V-N** | another stream's need | "her own need matters": print "no need-keyed gain" |
| **V-T, the blind body (new)** | the body's input keeps only *present or absent* per person: the 65 readings become 0, and the 65 validity bits become one shared presence bit | "what passed between them matters to the need". A tie: **"the need acts as a clock of presence"** |
| **K40** | no body, equal state: rn with 10 pools; nf with 5 fields; ph with seats of 20 | "a body is worth its 8 numbers" |
| **GRU·𝒮** (one, shared by all) | a GRU of 32 with elapsed time as an input, the same body and `NeedRead` | "the form of the state matters". A GRU at or above a join: a gated cell is enough beside a body |
| *free, evaluation only:* **twin** | the trained join read at its twin key | how much of the forecast the need carries |
| *free, evaluation only:* **swap** | inside `NeedRead` only, y comes from another stream; Π keeps her own | whether the need acts on *what is held* or is a general tilt |

- **Why V-T needs the shared presence bit.** The pitch channel is invalid where nobody voices (EW5 §7), so per-channel validity carries speech.
- **V-T's place.** The body's levels move through an absence by a known law, and the read is told no duration in any of the three (EY3 §16 says this for ph; I take the harness's κ_t to carry none either, which EZ1 should confirm). So b can tell the read how long he was away. That may be useful and learned, but it is a smaller claim than a need.
- **Twin and swap** are off the training distribution. They are read as signs, never as admission. Only the mean loss over a validation batch is printed, never a forecast for one stream. Neither changes a frame of hers.
- **Admission, the same rule for all three, evaluation only:** the need-keyed claim is printed only if the join beats V-N, and "need" rather than "clock" only if it also beats V-T. It chooses no state and no operator row.
- **Each plain state's own cells stay in its own block** (EY2's N1–N3; EY3's (a)–(g); EY4's C-cells). They test the state, not the join.

---

## 5. One hold test, `join.hold`

### 5.1 What is measured

Take 256 validation states at the start of an absence, from lives of different people. Run each state's absent flow at input 0 under "moves" for the same time D. Let y₀ be the start and y_D the end, for D = 10 min, 1 h, 1 day. 30 days is printed as "beyond the training gaps".

| Number | Definition | Reads |
|---|---|---|
| **h_far** | over the tenth of pairs *farthest apart* at the start: mean squared distance after, over mean squared distance before | are clearly different pasts still different? |
| **h_near** | the same over the tenth of pairs *closest* at the start | are slightly different pasts still slightly different? |
| **m** | over all streams: how often the end on the filed grid lies nearer to its own end on a finer grid than to another stream's | is what is held her past, or the grid? A guess gives 0.5 |

Finer grids: rn ratio 1.118 beside 1.25; ph growth 1.25 beside 2; nf step 0.4 τ beside 0.8 τ with the cap doubled, so the horizon is equal. GRU·𝒮: one update at input 0 with D as input; no grid, so no m.

```python
def join_hold(absent, y0, D, floor):                           # absent(y0, D, grid, floor) -> y_D: the owner's plan and step at xi = 0; y0 [P,n]
    a, f = absent(y0, D, 'filed', floor), absent(y0, D, 'fine', floor)
    d0, dD = pdist(y0) ** 2, pdist(a) ** 2; o = d0.argsort(); k = len(o) // 10
    far, near = dD[o[-k:]].mean() / d0[o[-k:]].mean(), dD[o[:k]].mean() / d0[o[:k]].mean()
    own, X = ((a - f) ** 2).sum(1), torch.cdist(f, a) ** 2     # X[j, i]: fine end j to filed end i
    return far, near, (own[None] < X)[~eye(len(y0), dtype=bool)].float().mean()
```

### 5.2 The rules, fixed now, never by a loss

1. **"Held over D"** is printed only if h_far ≥ 0.05 on **both** grids and m ≥ 0.9. If h_far passes and m fails: "a size is kept, and what is kept depends on the grid".
2. **"Learned"** only if the same model at birth has h_far < 0.05. Otherwise: "kept from the start, not found by training". For nf the word then rests on EY4's C-low cell, 2.7 GPU-h if nf's own block is not in the set.
3. **"Not held"** does not end a state. It prints: "after D, every life meets its need in the same way" (§3.2).
4. The native print stands beside: `rn.n_rests` with "not settled" as its own outcome, `nf.stands` and `nf.held_share`, ph's shares of shut gates. If a native print and `join.hold` disagree, neither claim is made until the cause is found.
5. The table is printed for each floor level and placement, named, and for "only fades". No level or placement is picked.
6. For ph: "gap gradients were cut at ten seconds". Until EY3's 100 s arm has run, "not held" means *not taught at this weight*, not *cannot*.
7. The same three numbers are printed for b, beside e^{−4 r_lo D}, the most Proposition R allows them.

5 % is EY3's bar. 0.9, the tenths and 256 are my engineering.

### 5.3 What each form should show, if training makes it hold

Expected from the parents' proofs and not measured. "Low" is below 0.05.

| Pattern | h_far | h_near | Form it fits | Ground |
|---|---|---|---|---|
| separate conditions | not low | **low** | **rn** | two sides are kept apart (P4); on one side states should run together. Settling is unproved |
| places | not low | **between** | **nf** | position is kept, shape restored; at most 2 of a field's 8 numbers carry position |
| amounts | not low | **about as h_far** | **ph** | with shut gates and one fixed map, distances are kept exactly (B3). The gates read the state, so only roughly |
| a sensitive edge | any | above 1 | any | nearby pasts end apart; print where |
| nothing | low | low | any | §3.2 |

A state may show another form's pattern. nf can hold only on/off facts and look like rn. That is a finding, not a failure of the test.

**The test is tested first** (`join.hold_synthetic`, phase 0a, no data, no person). Known to forget: rn with A = 0, nf at gain 0.5, ph with every gate open; all three must read low at a day. Built to hold: rn at a threefold threshold, nf at gain 1.5, ph with every gate shut; h_far must not be low. Priced at about 0.1 h of a 4090 (assumed), beside `nf.synthetic_hold`. **Not run.**

---

## 6. Forward pass

One function for the three joins and GRU·𝒮. The state's own scan is the owner's, unchanged.

```python
def join_chunk(F, bt, st, W, cfg):                             # B=64, L=600; one [P-EZ5] setting; the host cut the chunk at births and drains
    B, L = bt.B, bt.L
    xi = F.E(st.win, bt.xo, bt.xb)                             # [B,L,64]; per seat; 0 for an absent seat; window cleared at a gap
    pl = W.tick_plan(bt, cfg, part='state')                    # owner's planner: durations, floor and placement only
    Y, s = F.state.scan(st.s, xi, pl, W.rows(bt))              # lines (1),(2): rn -> c - 1/5 [B,L,40]; nf, ph -> y [B,L,32]; s: carried state
    gh = F.readings(bt)                                        # [B,L,260] = [g_o 65; m_o 65; g_b 65; m_b 65], both read through her body map
    if cfg.cell == 'V-T':                                      # blind body: presence only
        v = gh.view(B, L, 2, 2, 65); pres = (v[:, :, :, 1] > 0).any(-1, keepdim=True).float().expand(B, L, 2, 65)
        gh = stack([zeros_like(pres), pres], 3).flatten(2)
    d = W.own_time(bt.gap_s, cfg, part='body')                 # gap seconds only; composed adds the frame's 0.1 s itself
    A, Bc, l = F.body.composed(gh, bt.gap[..., None], D_flow=d.flow)      # [B,L,8] each
    b = F.body.run(st.b, A, Bc); dn = F.body.lack(b, l)        # [B,L,8]; +0.0 where met
    pBL = None
    if cfg.cell == 'V-N':
        perm = derange_by_stance(B, bt.key('sham'), unit=bt.person_unit, stance=W.rows(bt).stance)      # [B]
        pBL = (perm[:, None] * L + arange(L)).flatten()        # the same frame index in the other stream
    h = F.Pi(cat([Y, xi], -1)[:, :, None].expand(-1, -1, 2, -1), F.seat)  # [B,L,2,256]
    h = h + F.need(Y, xi, dn, perm=pBL)[:, :, None]            # (3.n)'s second term: 2.1's one text
    mu, var = F.D(VIB(h, key=bt.frame_keys), bt.kappa, bt.phi)
    return (mu, var), st.replace(s=s, b=b[:, -1], win=F.E.window(bt))
```

20 lines. K40 is `F.body = None`, which skips the body and the port. The listing was not executed.

| | rn·𝒮 | nf·𝒮 | ph·𝒮 |
|---|---|---|---|
| **Parameters** beside the host's VIB and D_θ | **182,576** | **161,592** | **171,712** |
| of which plain state with E and Π / body 69,024 / W_k, W_d, Π_d | 100,392 / 69,024 / 13,160 | 82,040 / 69,024 / 10,528 | 92,160 / 69,024 / 10,528 |
| **Carried across an absence** | c 40 (32 free), b 8 | y 32, b 8 | y 32, b 8 |
| **Live, multiply-adds per frame**, without the body-map read R, VIB and D_θ; my sum of the owners' figures and the body | ≈ 0.26 M | ≈ 0.28 M | ≈ 0.28 M |
| **An absence of 30 days, live** | 71 ticks | up to 4,096 ticks | 25 ticks |

**In:** both people's 65 readings and validity per 100 ms, the gap seconds, the operator's rows. **Out:** mean and variance of both people's features at each horizon. Parameters differ by at most 13 %. E's 784-number window is carried within a session and cleared at a gap.

---

## 7. Training, and one run order

### 7.1 Data, objective, recipe

- **Data.** The Seamless Interaction **train** split through training/data/loader.py: both people's features per 100-ms window, chained into lives of one pair, with the harness's labelled synthetic gaps (none with probability 0.1, else log-uniform from 10 s to a day). Similar two-person recordings may be added. No data was opened.
- **Objective.** The host's masked Gaussian log-likelihood of **both people's** features 2–30 s ahead, the VIB term, and K4's terms as the host sets them. Nothing on the state, the body, the lack, the key or any number of §5. **No term rewards, scores or selects his expressions.**
- **Why this makes her state carry what brief.md asks.** The last 0.8 s reach the read directly. So the state helps only by what it keeps of the longer shared past, and the body only by a level that changes how the past is read. No labels (Principles 1, 2). He is read through her body map (3). Needs come to rest and nothing is maximised (6). One objective (10).
- **What it does not promise.** Nothing here says that a half-minute forecast needs a held condition, a place or an amount, or a need at all. That is the main doubt about every join. The recordings are of other people, and the longest training gap is a day.
- **Recipe.** AdamW, lr {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0, 64 streams, 600 frames, state detached between chunks. Each state keeps its owner's parameter groups (EY2's ã ×10; EY4's α and κ̃ at 10⁻³; EY3's port output ×3).
- **The comparison is paired.** All joins and cells see the same batches, keys, absences and stances.
- **One ladder rule** (EY6's, counted per life with lives that share a person merged, as CCEY2 asks). The read group is the same in all three: W_k, Π̃_d and Π's y-columns. One outcome for the whole group.
- **One unclear rule matters here.** "Single interactions for the first 15 %" must mean 15 % of the *gate's* steps in this group. If it meant 15 % of a full run, three quarters of a gate would hold no chained lives, and §5 would have little to read. *Sums:* a 760-step gate (one pass; 1,520 at two) holds about 8,750 absences, about 3,070 of an hour or more, and about 2,600 if the first 15 % holds none.

### 7.2 The order

One card. Data-centre GPU-h on the booked 13.5 per run plus 0.65 for the body (14.15; a gate 2.83). Hours at κ 1.3 / 1.6 / 2.0. **All are prices on a borrowed figure, not measurements.**

| Stage | What runs | GPU-h | Running total: GPU-h; home hours | What can be read then |
|---|---|---|---|---|
| **0** | EY6's steps 1–5 and 7; `join.*` tests; `join.hold_synthetic`; `nf.synthetic_hold` | tests, unpriced; about 0.3 h of a 4090 for the two hold tests | — | whether each state *can* hold in this card's arithmetic, and whether the ruler works |
| **A, half** | rn·𝒮, nf·𝒮, ph·𝒮, GRU·𝒮, each to half its gate | 5.66 | 5.66; 7.4 / 9.1 / 11.3 | first `join.hold`, ladder and need prints. Early, so prints only |
| **A, end** | the same four to the end of the gate | 5.66 | **11.32; 14.7 / 18.1 / 22.6** | **the first real side-by-side reading:** what each holds over 10 min, 1 h and a day; "learned" or "kept"; the four forecasts; twin and swap |
| **B** | V-N for the three | 8.49 | 19.81; 25.8 / 31.7 / 39.6 | is it *her own* need? |
| **C** | V-T for the three | 8.49 | 28.30; 36.8 / 45.3 / 56.6 | a need, or a clock? |
| **D** | K40 for the three | 8.10 | 36.40; 47.3 / 58.2 / 72.8 | is a body worth 8 numbers? |
| **E** | full runs of whichever joins the operator wants | 11.32 each | 70.36 with all three | the claims at full scale |

- **Why this order tells them apart soonest.** What separates the three is *what they hold*. §5 reads that from the trained join alone; no sham is needed. The shams say nothing about the difference between states, so they come after. GRU·𝒮 stands in stage A because one run serves all three.
- **No order among the three.** They advance in equal steps, in turn. The turn order within a stage is drawn from the run key and printed.
- **Stage A needs neither the anchor nor any plain block.** It needs stage 0, the frozen input stage and the readings cache.
- **When a later stage has nothing to test.** If a join's need is active on under 1 % of frames after the ladder's second read, its V-N and V-T print "no need to compare" and wait for the operator. This reads no loss and drops no state.
- **Beside, not in the sums:** a ladder restart repeats at most a fifth of each gate, 0.57 per run, 5.7 if it fires in stage D with all ten runs that hold a body; ph's rerun under its clip rule; C-low 2.7; ph's 100 s arm 2.83.

**Which pair separates, and when**

| Pair | Told apart by | Earliest |
|---|---|---|
| rn·𝒮 and nf·𝒮 | h_near low against between; `rn.n_rests` beside the peaks' positions | end of A |
| nf·𝒮 and ph·𝒮 | h_near between against about h_far; m for ph | end of A |
| rn·𝒮 and ph·𝒮 | h_near low against about h_far; on synthetic states already in stage 0 | stage 0 for what the forms can do; end of A for what was learned |
| any join and GRU·𝒮 | forecast after absences of an hour or more, first 30 s; `join.hold` | end of A |
| any two **by loss** | only if they differ by more than the seed spread | perhaps never; a tie is likely and says little (CCEY1 §8) |

**If all four read "not held"** at the end of A, the joins differ only within a session, and stages B to D test the need alone. That should be known before 25 more GPU-h are spent. The choice is the operator's.

### 7.3 Prices in sets (none ranked; the set is the operator's)

| Contents | GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| stage A alone | 11.32 | 0.61 / 0.75 / 0.94 |
| stages A–D alone | 36.40 | 1.97 / 2.43 / 3.03 |
| base 184.10 + stage A | 195.42 | 10.59 / 13.03 / 16.29 |
| base + stages A–D | 220.50 | 11.94 / 14.70 / 18.38 |
| base + A–D + all three full runs | 254.46 | 13.78 / 16.96 / 21.21 |

- **The state loop alone, CCEY2's figures per full run:** rn 1.3, nf 1.5, ph 3.7. The host's share is unknown until phase 0a times it, so the booked figure hides a real difference: ph's loop is the dearest.
- One join with its gate cells: 14.15 + 2.83 + 2.83 + 2.70 = 22.51 (the parents booked 20.8, 19.55 and 17.2 without V-T, on three footings).
- **Memory:** one run at a time. The read dominates; ph adds 2–4 GB for its saved matrices (EY3). At least 10 GiB free by the owners' shapes; `mem.reserved` decides.

---

## 8. Every objection against the parents, with its repair and where it sits

"EZ2" or "EZ4" in the last column means the line is the state owner's this round. The repair stated is what the join takes, and [P-EZ5] raises until the owner's text has it. I have read neither file.

| Source | Objection | Repair in the join | Where it sits |
|---|---|---|---|
| **The joins** | | | |
| CCEY3 §9 | three copies of one need read | one string, one module | displays; §2.1 |
| CCEY1 §10 | every join needs a cell without the body and one with a sham body | K40, V-N; V-T added | §4.2 |
| CCEY1 §8 | a loss alone hides what differs; print each one's own hold test for all three | one test for all, the native print beside | §5 |
| CCEY3 §4.4, §6.1 | meeting a need ends its tilt, not what is held; say so for all three | said, with the reason (N4) | §3.1; §10 |
| CCEY3 §4.4 | "a set that must serve Principle 6 holds rn·𝒮" | "holds a body" | §10 |
| CCEY3 §6.1 | a peak can go along with a lack | labelled for all three; `join.hold_lack_corr` printed, read by nothing | §3.1; §10 |
| CCEY2 §4 | prices on different footings | one figure, 13.5 + 0.65; state loop apart | §7 |
| CCEY1 §10; CCEY3 §9 | two self-sustaining states together | not proposed | — |
| CCEY2 §6; CCEY1 EY6-4 | the ladder counts slots; a weak body fires by default | per life, shared persons merged; "p > 0.01 also when agreement is only not shown"; the sham gets the same units | §7.1; §4.1 |
| EY6 §2.3 | the body's 0.1 s counted twice or never | gap seconds only through the row; `composed` adds the frame | §6; J-4 |
| **EY2** | | | |
| CCEY1 EY2-1 | 0.25 is for eight pools together; one pool alone needs 2 | both printed beside `rn.n_rests`, with how many pools hold alone | EZ2; §5.2 |
| CCEY1 EY2-2 | conditions form a lattice | stated as a limit | §3.1; EZ2 |
| CCEY1 EY2-3, -4 | two couplings; the cycle in four dimensions | named; claimed on its surface only | EZ2; nothing here rests on them |
| CCEY1 EY2-5 | "not settled" is invisible | its own outcome | §5.2, rule 4 |
| CCEY1 EY2-6 | two price footings | 13.5 a run | §7 |
| **CCEY2 T1, serious** | no gradient to c̄₀ | the adjoint also returns (1 − f)·λ, summed over ticks on pull-on streams | EZ2; J-3 |
| CCEY2 T2 | threshold at unequal rates | open; `join.hold` reads the result and not the threshold | EZ2; §12 |
| CCEY2 T3 | weak reason to learn a switch | first 30 s after absences of an hour or more; h_far before and after training | §5; §7 |
| **CCEY3 E2-1, serious** | no consequence if `free` wins | if `free` wins and survives finer ticks, rn·𝒮 as filed is withdrawn as main; the body, read, sham and tests do not change, only `F.state` | EZ2; here |
| CCEY3 E2-2, E2-3 | the one-axis reading; no self-ending | labels and lint | §10 |
| CCEY3 E2-4 | "ends this state" | "ends the search's slots, not the idea" | §10 |
| CCEY3 §4.5 | a his-only drain can be had | EZ3's form fits `F.state` with y = [c^∘; c^•] − 1/5 | §3.1; J-1 |
| CCEY3 E1-1; §3.2 | `own.time` label lost; floor, routes | taken over | §10 |
| **EY3** | | | |
| CCEY1 EY3-1 | what is kept depends on the grid | "held" needs both grids **and** m ≥ 0.9 | §5.2, rule 1 |
| CCEY1 EY3-2 | are 87 tokens earned? | cell (g) decides; the join takes whichever line (2) EZ4 files | EZ4; J-1 |
| CCEY1 EY3-3, -4 | the port bar; "total size only" when the turn reads the state | `port_moves` is the bar; label | EZ4; §5.3 |
| CCEY1 §4 | the straight-through gradient "at ω = 0" | "the derivative of the unthresholded value" | EZ4 |
| CCEY2 T1 | the port may open late | bars at the gate's end as filed; "not tried" if missed | EZ4 |
| CCEY2 T2 | nothing has to cross for the forecast | the per-seat read, one evaluation: each person's read sees only that person's seat, with the same mask inside `NeedRead` | §2.1 takes a mask on y; J-9 |
| CCEY2 T3 (item 8) | the data-scaled start breaks `is_fresh` | the hash is taken after the calibration batch | J-10 |
| CCEY2 T4; price | unbound names; restart unpriced; dearest loop | EZ4 binds them; the restart is beside the sums; 3.7 h printed | EZ4; §7 |
| **CCEY3 E3-1, serious** | gap weights starve λ and u | PH-u is not in the join; the same doubt applies to ph's held content, so "not taught at this weight" | §5.2, rule 6 |
| CCEY3 E3-2 | label the cut | printed; `ph.gap_grad_share` | §5.2 |
| CCEY3 §5.1, §5.3 | own-source and drain labels | PH-u not joined; the three drain labels taken | §10 |
| **EY4** | | | |
| CCEY1 EY4-1 | the size bound needs a free phase | taken from EZ4; no claim here rests on it | EZ4 |
| **CCEY1 EY4-2** | the grid rule mixes units | EZ4's; here m compares states with states | §5.1; EZ4 |
| CCEY1 EY4-3; **CCEY3 E4-1, serious**; E4-2 | under `each` the floor stops at each field's horizon | label with the four horizons, or the remainder at the end | §10; EZ4 |
| CCEY1 EY4-4 | position drifts; never "holds a position" without a duration | every reading carries its D | §5.2 |
| **CCEY2 T1** | division by zero under "only fades" | at flow 0: one tick, fade over the whole clock | EZ4; J-3 |
| CCEY2 T2 | hold test wording | taken; it runs in stage 0 | §7.2 |
| CCEY2 T3 | weak reason, as EY2 | as EY2 | §7 |
| CCEY2 T4 | one pass, borrowed host | one footing | §7 |
| **EW5's body** | | | |
| EX2 §3; EY6 §3 | `rest()`; shapes; the walk cannot be read at a gate | EX2's text; its shape contract; EY6's rule | §6; J-4, J-6 |
| **Code base, reaching the joins** | | | |
| **CCEY3 E1-9; CCEY2 Y1-a** | births and drains inside a chunk do not reach these states | the chunk is cut there; the listing relies on it | §6; J-2 |

**Found here, named by no critic:** the four faults of §2 and §4.1; the per-channel validity leak in a "blind" body (§4.2); the clock reading (§4.2); Proposition R (§3.2); ph's letter clash; the 15 % rule's two meanings (§7.1).

---

## 9. The interface needed from v10.11 (EZ1)

| # | Need | Test |
|---|---|---|
| J-1 | **`F.state.scan(s, xi, plan, rows) → (Y [B, L, n], s′)`** for rn, nf, ph and the GRU, wrapping the owner's module. rn returns c − 1/5. EZ3's form or EY3's shorter line fits the same call. This file holds no line of any state | `join.owner_scan` (equal to the plain state's bits at equal parameters) |
| J-2 | **The chunk is cut at every birth and drain**, or the event is a tick that also resets b, the state and the window. A his-only drain also clears his half of the window | `join.event_cut`: a birth at frame 300 equals two chunks; control: without the cut it must fail |
| J-3 | Planners as the owners file them, with floor rates and placement passed in; EZ2's adjoint with the c̄₀ term; EZ4's guard at flow 0. A floor above 0 with no placement raises for rn and nf | the owners' |
| J-4 | `W.own_time(gap_s, cfg, part='body')`: gap seconds only; `bt.gap[..., None]` by EX2's contract; `own_time.gap_once` over the body and the state together | `own_time.gap_once` |
| J-5 | `engine/joins/need_read.py` as the only definition of the tilt; the call lint covers it | `join.one_read` (one object, one source) |
| J-6 | `need.derange(B, key, *, unit=None)` in law.py, and `bt.person_unit` [B] per chunk, the index the ladder uses; the split by stance in the host | `join.sham_units`: no pair shares a person; control: the old call on a batch with repeats |
| J-7 | One compared group {rn·𝒮, nf·𝒮, ph·𝒮, GRU·𝒮, their cells}, trained in turn, stopping at 20 %, 50 % and 100 % of the gate. **Members of later stages take the group's recorded ladder outcome.** If they would fire it themselves, the group restarts as one, and the price is beside | `group.same_rule_outcome` |
| J-8 | The curriculum's 15 % counted on the gate's own steps for this group | `iter.curriculum_scope` |
| J-9 | Evaluation hooks, validation only: `join.hold`, twin, swap, per-seat read; batch means only | `guard.eval_unread` |
| J-10 | `is_fresh` hashes after ph's calibration batch; `leaf_scope`: rn and nf state bits on any copy, ph untrained copies only; `max_delay` 0 | `guard.leaf_scope` |
| J-11 | `requires_cells`: V-N, V-T, K40 per join and one GRU·𝒮. `sets.equal_state`: 40 free, 48 stored for rn | `sets.*` |
| J-12 | Fp64 state leaves (rn, ph); parameter groups as in §7.1; w₀ without decay | `opt.groups_applied` |
| J-13 | Never by a loss: ρ_y; w₀'s start; the centre 1/5; every number of §5; the units and stance split; the 1 % line; the cells; the turn order; which join is trained | B.6 |
| J-14 | Routes: O16-4 (rn), O18-3 (nf), O15-4 (ph), one text: "his forecast with and without the need in the key; encodes no act path; broader than off; predictive, not causal; not an estimate of her effect on him; read by nothing; never computed under a changed frame of hers" | `slot.conform.routes` |

**Phase 0b tests of this file:** `join.body_same` (N5); `join.met_is_plain` (N1); `join.fades` (N2: on independent single frames with ξ = 0 and W_d d̂ scaled by 1, 10⁻², 10⁻⁴ the tilt shrinks; *control:* the parents' key must fail); `join.empty_is_silent` (N3; *control:* rn read on raw c must fail); `nest.join_ey` (at w₀ = 0 and Π̃_d = ρ_y Π_d, nf's and ph's reads equal the parents' to one-step tolerance; rn's differs by Π_d(q − q⁰)/5).

---

## 10. Settings rows ([P-EZ5]; nothing decided; no level is a default)

n.r. = not representable; n.s. = not separable. Where one cell stands, it holds for all three. GRU·𝒮 and the other cells are never rows.

| Switch | rn·𝒮 | nf·𝒮 | ph·𝒮 |
|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds` | no place. "A body level, a quantity, a place and a seat are not names." Fact beside `detach` and `letgo.operator`: "something held may not end by itself in an absence; that is no level of either row" | same | same |
| **Principle 6, satiation** | "Only the body has a level at which it is enough. **Meeting a need ends its tilt on the read. It does not end what is held.** What is held may go along with a lack; it is still not the need" | same; "a standing peak never stands in for a need" | same; "room running out is not a need being met" |
| **ϑ_N** | the body's row; no effect here, since there are no acts | same | same |
| **`ache.ages`** | no place. The lack enters the read only. "The body's level moves with the length of an absence; that is a level, not a record of how long a lack lasted" | same | same; "the angle of turning content depends on elapsed time, not on a lack" |
| **`own.time`** flow {moves; only fades} | both, live; one stance binds state and body. Training: one draw per stream per life. Live: from the next absence. "Only fades" at floor 0: both exactly as left. "Moves": which condition she reaches depends on where she was | same; peaks keep their place up to drift, small traces go to nothing | same; size kept while losses are shut, not a clock-true position |
| … clock; `gap_replay`; `self_nonarrival` | raw, warped, stopped; no replay; not stated, not drawn | same | same |
| **Permanence floor** (none, 1/week, 1/day, 1/hour) | two placements, `solve` and `end`; labels EY2 §4 | `end` and `each`; "under `each` the floor acts only up to each field's horizon" | after each exchange; EY3's sentence |
| … and the body | not reached | not reached | not reached |
| **Prior pull; joint row** | (on, 0) ≡ (off, 0). Off: the even split, "not zero, and not 'no prior'". *At the even split the need is silent* | same identity; on: "toward a place learned from other people"; off: toward nothing, *where the need is silent* | same identity; on: "can add stored quantity"; off: toward 0, *where the need is silent* |
| **`mourn.drains`, `drain_scope`** | full; his-only n.r. in this form | full; his-only n.r. | full; his seat, port free or shut for 8 real frames, EY3's labels as CCEY3 worded them |
| … and the body | its two forms offered, none chosen. "Unless the body is drained too, what he put into it fades at the body's own rates" | same | same |
| **`partner_drain`; `partner_maps`** | the full drain: "this also clears what is hers"; no map | same | full or his seat; no map |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; n.r.; n.r. | n.s.; n.r.; n.r. | overwritten; n.r.; n.r. |
| **`omission.stings`** | n.s. | n.s. | n.s.: his silence moves the state as learned |
| **`seek.forecast`** | no act path; "on" n.r.; J-14's route | same | same |
| **Singular evening, every level; `keep_singular`; keep criterion** | n.s., "off" included; n.r.; none. "One evening can tip a condition that then lasts; what lasts is the condition, not the evening." One frame moves each body variable by at most 18.1 % of its distance to balance | same, of a peak | same; "one real frame moves the state by at most half the radius" |
| **K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents** | masks act before E and at `k4_write` for the body; the rest no place | same | same |
| **Principle 3; D171** | `strong` live, `complete` beside, labelled broader; nothing prevents mirroring | same | same |
| **What reaches Claude** | nothing | nothing | nothing |

**Labels that travel with any result:** "Which conditions, places and directions exist comes from recordings of other people." "Position along a row is not intensity, valence or arousal" (rn). "A state is not an emotion; no quantity, place, seat or level has a name, and none may be given one in a log." "A tie among 32-number states says nothing about whether her inner life needs more." "'Withdrawn' or 'not held' ends a claim, not an idea."

---

## 11. Against existing operations, ingredients, originality

| Operation | What a join has that it lacks | What it has that a join lacks |
|---|---|---|
| **Attention** | a state of fixed size over a whole life; a query part that goes silent as a need is met | recall of a particular moment |
| **S4, Mamba** | several resting outcomes under one input (rn, nf); a lossless exchange whose map reads the state (ph). The body is itself a diagonal selective state-space model with an exact step | parallel scans; long linear memory at low cost |
| **Linear attention, fast weights, Kalman fast weights** | no sum that fills up; the need is proved never to enter the write | capacity by key; with Kalman, certainty |
| **LSTM, GRU** | a stated meaning for elapsed time; proofs about holding (rn on every grid) | freedom. A GRU may simply win, so GRU·𝒮 is in stage A |
| **NTM, DNC** | nothing addressed | separate items |
| **Feature-wise modulation (FiLM)** | y ⊙ Δq is a multiplicative modulation that is exactly zero when the need is met and when the state is | shifts and scales at every layer |

- **Special cases.** With W_d = 0 each join is its plain state. No join contains another: they share only the body and the read.
- **Ingredients, through the parents:** the body, X2-I25; need at read time only, X2-I23; need tilts a key and never shifts a mean, X3-D6; satiable overlay, X1-K1; him through her body map, X1-R1, X3-A8, X3-A9; elapsed-time steps, X3-B7; forecast objective, X3-D1; VIB, X3-D3; the states' own lists in EY2 §14, EY3 §15, EY4 §15. The blind-body control, the person-aware derangement and the two-distance test are experimental design, not an X-file ingredient.
- **Left out:** the need or the body inside any write; two states together; PH-u; `free`; acts; a state-free path of the need; telling the read the elapsed time (it would remove the clock doubt but change all three plain reads; if V-T ties, that is the next thing to write).
- **Originality.** Little in the equations: they are the parents', shorter by notation. New to my knowledge in this record: the clock control, Proposition R, and one measure on which three kinds of holding differ. No web search was made.

**What could reach Claude:** nothing. No level, lack, state, number of §5 or print is rendered into words.

---

## 12. Left open, with the home-card test that would settle each

| Open | Test |
|---|---|
| Whether any join holds anything over an hour or a day after training | `join.hold` at the end of stage A |
| Whether the patterns of §5.3 appear on states built to hold | `join.hold_synthetic`, stage 0 |
| Whether rn's states on one side always run together (settling is unproved) | h_near in `join.hold_synthetic`, with `rn.settle` |
| Whether a need improves any forecast | V-N, stage B |
| Whether that need is more than a clock | V-T, stage C |
| Whether the need acts on what is held | swap, end of A; a sign only |
| Whether a gate is long enough for a body to be taught | the ladder's two reads; the share of absence frames in its window |
| Whether matching the largest sizes (ρ_y) is enough | `port.y_rms` and the ladder's share, side by side |
| Whether w₀ stays away from cancelling the input's key | `port.base_min` |
| Whether ph fails to hold because it was not taught | EY3's 100 s arm, 2.83 beside |
| Whether the bars 0.05 and 0.9 separate the known cases | `join.hold_synthetic`. If they do not, the test is withdrawn before any gate |
| rn's threshold at unequal rates; nf's drift bound; ph's shorter line | EZ2's and EZ4's tests |
| Every price | `perf.block_profile`: one tick of each loop, one `NeedRead`, host seconds per step |

---

## 13. What was read, and every private check

**Read in full:** the round's brief; problem-core-operation.md; brief.md as the reader returned it (to its line 75); CCEY1, CCEY2, CCEY3; EY2, EY3, EY4; EW5; EY1; EY6. **In part:** report.md (the summary and Report 150, long lines cut; the open list and its context notes were **not** read beyond what the critics quote); EW2 §8 to §11; EX2 §3 and the start of §4; the "Carried" item of op-round-EW/00-brief.md; training/data/README.md (its opening); loader.py (function names only). **Not read:** EZ1 to EZ4 and EZ6 (written in parallel); EY5; the EX files beyond the above; the X-files (cited through the parents); research/data-prep; any cited paper.

**Not checked:** the borrowed 13.5 and 0.65; CCEY2's loop times; the owners' memory, tick and live-cost figures, which §6 only adds up. No listing was executed.

**Every private check I ran** (in /tmp/claude-0/EZ5/; none is evidence):
1. `eqs.py`: the displays assembled from the parents' own strings by exact replacement; equality of the read line and of the body's strings across the three settings.
2. `count.py`: token counts with CCEH1's script; a look for fused commands (none).
   The parents' files were also searched once more by `grep`, to confirm the figures carried over in §6 and §7.
3. `sums.py`: stage prices, home hours and days, the exponentials of Proposition R's table, the 16.6 h and 4.6 days, the three ρ_y, the number of absences in a gate, parameter totals.
4. `der.py`: the derangement of §4.1 on random unit indices, up to 2,000 draws: always a permutation, never a pair within a unit. It is index arithmetic and contains no operation or state.
5. `build.py`: assembles this file, recounts its nine blocks, and parses the Python listings for syntax without running them.
6. By hand: N1–N5, Proposition R, the four faults, the window sums.

No operation of this file or of any parent was run, not even for one step.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
