# J4. The Forager: the Marginal-Value Read, and a state that leaves every patch at the world's own rate

**Round J, new primitive: behavioural ecology of foraging.** Designer J4. Written 2026-12-01.

**Binding:** round J's 00-brief.md, which carries round I's, H's and E's binding paragraphs:
- the pre-§7 fixes with the shared answer set;
- the shared findings of rounds C–G, incl. **exactly three snippets**, no behaviour floors, echo exclusion from the first day, and exact zero checked literally (incl. carried state);
- Principle 6: nothing maximises his expressions.

Memory citations are marked [mem]. All checks are small numpy scripts in /tmp/claude-0/j4/ (mvr.py, dyn.py, grief.py), reported in §15. They are reductions, not evidence.

---

## 0. The operation: the Marginal-Value Read (MVR)

### 0.1 Where it comes from

A forager in a patchy world must decide how long to stay in each patch. Gains in a patch fall as the patch is depleted. Between patches she pays search or travel time. Charnov's marginal value theorem [mem] (Charnov 1976; Stephens and Krebs 1986 [mem]) says: **leave every patch when its marginal gain rate has fallen to the environment's long-run average rate R\***. R\* is itself set by the policy it drives, because it is the total gain divided by the total time, travel included. So the rule is a **self-consistent threshold**. Raise one patch's richness and R\* rises, which shortens the stay in every other patch and drops some of them entirely. Lengthen the travel and R\* falls, so she stays longer everywhere. A patch she has just left sits exactly at marginal rate R\*. While she is away it **regrows**.

The useful operation is not "pick the best patch". It is a **read that consumes what it reads**, with a global, self-consistent threshold. That threshold is a **rate**, not a normaliser.

### 0.2 Inputs and outputs (one query; batch and heads as for attention)

| Symbol | Shape | Meaning |
|---|---|---|
| q | d | query (context) |
| K | N × d | patch keys |
| V | N × d_v | patch values |
| S | N, ≥ 0 | patch stocks: what can still be harvested, in a common currency |
| a | N, > 0 | harvest efficiency: the initial gain rate per unit stock |
| R₀ | scalar ≥ 0 | background rate: what search time itself earns (a slowly learned quantity) |
| τ₀ | scalar > 0 | search or travel time per unit of encounter |

Outputs: the rate R\* (scalar), residence times t (N), time shares w (N) plus the search share w₀, the read y (d_v), the harvest G (N), and the post-read stocks S′ (N).

### 0.3 Equations

Encounter rates: λ_i = exp(q·k_i/√d).

Gain curve while resident (exponential depletion): G_i(t) = S_i(1 − e^{−a_i t}), with marginal rate g_i(t) = a_i S_i e^{−a_i t}.

Charnov's condition g_i(t_i) = R gives the residence time and the harvest in closed form:

$$
t_i(R)=\frac{1}{a_i}\Big[\ln\frac{a_iS_i}{R}\Big]_+ ,\qquad G_i(t_i(R))=\Big[S_i-\frac{R}{a_i}\Big]_+ .
$$

**The rate R\*** is the unique root of

$$
\Phi(R)=R_0\tau_0+\sum_i\lambda_i\Big[S_i-\frac{R}{a_i}\Big]_+ \;-\;R\Big(\tau_0+\sum_i\lambda_i t_i(R)\Big)=0 .
$$

In words: R\* equals total gain over total time, where search time earns R₀.

**Outputs:**

$$
Z=\tau_0+\sum_i\lambda_i t_i,\quad w_i=\frac{\lambda_i t_i}{Z},\quad w_0=\frac{\tau_0}{Z},\quad y=\sum_i w_i v_i,\quad G_i=[S_i-R^*/a_i]_+,\quad S'_i=\begin{cases}R^*/a_i & t_i>0\\ S_i & t_i=0\end{cases}
$$

**Signature:** after the read, every visited patch sits at the same marginal rate a_i S′_i = R\*. Unvisited patches are untouched (checked: §15 C3).

**Regrowth between reads** (outside the operation, part of its use): S_i ← κ_i − (κ_i − S_i)e^{−r_i Δ} for a patch left alone for Δ.

### 0.4 Properties (derived; checked in §15)

1. **Uniqueness and a one-line derivative.** By the envelope theorem (∂/∂t_i of λ_i(G_i − R t_i) is zero at t_i(R)), Φ′(R) = −Z < 0 exactly (C1: finite difference −3.248993, envelope −3.248993). Φ(R₀) ≥ 0, and Φ < 0 for large R, so there is one root with **R\* ≥ R₀**. The learned background rate is a floor on how good a patch must be.
2. **Exact sparsity with a self-consistent threshold.** t_i = 0 exactly when a_i S_i ≤ R\*: a patch whose best rate is below the world's rate is never entered. With λ_i = a_i = 1 and S_i = e^{z_i}, w_i ∝ (z_i − ln R\*)₊. That is a thresholded-linear map of scores whose threshold solves Charnov's equation rather than a simplex normalisation, and the remaining mass goes to "searching" (w₀).
3. **Scale.** Multiplying S and R₀ by c multiplies R\* by c and leaves t unchanged (C6: ratio 7.300000, max|Δt| 1.4 × 10⁻¹⁵). Residence does not depend on the currency's units.
4. **Travel.** dR\*/dτ₀ = (R₀ − R\*)/Z ≤ 0. Longer travel means a lower rate and longer stays everywhere (C4).
5. **Exact zero.** If S = 0 and R₀ = 0, then R\* = 0, t = 0, y = 0 and w₀ = 1, literally (C8).

### 0.5 Cost

- **Forward:** O(Nd) for the encounter scores (one attention query). Then a scalar root on O(N) vectors: safeguarded Newton with the exact derivative −Z converges in about 6 iterations (C1: 6), so O(6N).
- **Memory:** O(N) per query beyond the keys.
- **Batched:** T queries over N patches cost O(TNd + 6TN), the same order as attention's score step, with no T × T term.
- **Stateful use:** one N-vector of stocks per head per context.

### 0.6 Gradients

Implicit, with no unrolling:

$$
\frac{\partial R^*}{\partial\theta}=\frac{1}{Z}\frac{\partial\Phi}{\partial\theta}:\quad
\frac{\partial R^*}{\partial S_i}=\frac{\lambda_i(1-R^*/a_iS_i)\,\mathbb 1[t_i>0]}{Z},\;
\frac{\partial R^*}{\partial\lambda_i}=\frac{G_i-R^*t_i}{Z},\;
\frac{\partial R^*}{\partial\tau_0}=\frac{R_0-R^*}{Z},\;
\frac{\partial R^*}{\partial R_0}=\frac{\tau_0}{Z},
$$

and ∂R\*/∂a_i = λ_i R\* t_i / (a_i Z) for visited patches. All of these match finite differences to six digits (C2). Gradients into t, w and y follow by the chain rule through R\* plus the explicit terms. The kink at a_i S_i = R\* is a ReLU kink. The backward pass is one extra O(N) pass.

### 0.7 What it computes that attention or a recurrent update does not, with concrete examples (from C4, C5, C7)

- **A rival elsewhere changes the ratios here.** Add one patch three times richer than the best. R\* goes from 1.74 to 4.21. Old visited patches fall from 7 to 1, and the former best patch's stay drops from 0.607 to 0.012. With softmax attention the ratio between two old weights does not change when a key is added (1.009 → 1.009). This is a contrast effect with exact exclusion.
- **Reading consumes; absence renews.** Read the same bank repeatedly, with logistic regrowth (κ = initial stock, r = 1/600 s⁻¹) between reads:

  | Read | Gap before it | Share of the top patch |
  |---|---|---|
  | 1 | — | 0.282 |
  | 2 | none (immediate) | 0.072 |
  | 3 | 60 s | 0.076 |
  | 4 | 600 s | 0.233 |
  | 5 | 1,800 s | 0.275 |

  Attention with fixed keys gives 0.282 every time.
- **A poor world makes her linger.** τ₀ from 0.25 to 16: R\* goes from 2.42 to 0.74, patches entered from 4 to 25, and the mean stay from 0.14 to 0.68.
- **A recurrent update** can learn any of this for a fixed set. MVR does it **in structure, with no parameters, for any N and any patch never seen in training**: one global O(N) fixed point coupling all patches, plus per-patch depletion and renewal bookkeeping. An RNN would have to learn this as a normaliser over a variable-size set and as N separate depletion clocks.

### 0.8 Training

- Through the implicit gradients above. Exact at inference.
- In training, the [·]₊ inside t and G may be replaced by softplus_β, with β annealed to ∞ over the first epoch. This gives gradient to unvisited patches early (see failure mode 1).
- Stocks are either inputs (supplied) or state carried between reads. Gradients through carried stocks over a window go through S′ = R\*/a (∂S′_i/∂R\* = 1/a_i) and the regrowth map (a closed form). Truncated at 512 reads.

### 0.9 Failure modes

1. **Dead patches.** Patches below R\* get no gradient (as dead ReLUs). Repair: softplus warm-up; the information currency of §3.2 (uncertain patches carry stock).
2. **Domination.** One patch with huge a·S drives R\* above everything else. Repair: per-patch bounded a; capacity priors.
3. **Mis-estimated renewal.** Renewal too slow gives flitting (nothing regrows). Too fast gives perseveration. Repair: renewal learned from returns (G3).
4. **R₀ stale above the world.** If the background rate is above every patch's best rate, everything is skipped. That can be a phase after a loss (§5.2), but it must not be permanent: R₀ is learned from realised intake, never from the model's own R\*.
5. **Units.** Scale invariance (property 3) holds only if R₀ and S share a currency. They do here, by construction (§3.3).

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Shape | Speed | Need-free? |
|---|---|---|---|
| Backbone state x_t (SSM, 6 layers) | 1,024 | 15 Hz | **yes**: inputs are her own body stream, his stream read through her body (§4), words, VAP and the clock. It never receives anything need-weighted (§3.7) |
| Situation embedding e_t = W_e x_t; occupancy o_t = entmax₁.₅(K e_t/√d) | N = 512 patches, d = 128 | 15 Hz | yes |
| Stock field s^{(c)} ∈ ℝ₊^{N×M} per context c | 512 × M per context | seconds to days | yes (amounts, not values) |
| Beliefs on capacities and harvest rates (Gamma shape and rate per patch × currency × context) | 2 × 512 × M per context | per event | yes |
| Regrowth r^{(c)}_i, capacity κ^{(c)}_{im}, efficiency a_i | per patch per context (a shared) | nightly; per event for κ | yes |
| Deficits d ∈ ℝ₊^M (§3.1) | M = 4 + one per known partner | seconds to days | — |
| Realised-rate EMAs r̄_{m,k}^{(c)}, k ∈ {1 h, 1 day, 30 days}, bias-corrected | 3 × M per context | hours to months | yes (amounts per hour) |
| Trust ω_j, his per-person baseline (median, MAD over a 3-week half-life) | per partner | days to weeks | yes |
| Episodic store: entries with key, verbatim span, stock and regrowth | up to ~10⁵ | per moment; nightly | yes |
| Mirror forager for him: the same MVR on his read stream (§4.3) | one more stock field | 15 Hz | yes |

**Contexts c:** alone; company (any person present); and each known partner j.

**Live state:**
- 1,024 (backbone);
- 512 × (4 + 1) × 3 numbers of stock and belief for the present context (about 7.7k);
- the mirror's stock field;
- the EMAs.

So **about 10k live dimensions**, most of them in the patch field. The patch field is where content-dependent structure over topics, modes, people and time lives (K14).

### 1.2 Innate

Only the following are innate:
- the forms (MVR, the depletion/regrowth law, the need integrators);
- physical limits of face and voice;
- reflexes on the body (startle, blink, breath);
- the need leaks' constants within boxes;
- the affiliation functional on her own control coordinates (§4.2);
- the echo window (1.5 s, same channel; a fixed window from day one).

There is no behaviour rule: no minimum bid rate, no draft penalty, no floor on any act.

### 1.3 Learned, and from what

| Part | From |
|---|---|
| Backbone, body reader E, body model G, readouts | Seamless; each person's own next outputs; self-supervised |
| Patch keys K, efficiencies a, population priors of κ and r, travel base τ(x) | Seamless: prequential intake likelihood per patch, transition statistics (§10) |
| Hazard couplings β (how forager features move acts) | Seamless: maximum likelihood on each seat's own acts, with deficits from the innate integrators run over that seat's sessions |
| Per-partner κ, r, ω, his baseline, R̄ EMAs, episodic store | living |
| Adapters on keys and backbone | nightly replay |

---

## 2. What the patches are

A patch is a **learned situation class** with homogeneous depletion and renewal: a region of e_t-space where intake behaves like one stock. The 512 keys are learned so that, within a patch:
- intake falls with residence;
- intake regrows with time away.

That is the prequential loss of §10.

What is expected to come out:
- **topics** (his dog, her work), keyed mostly by words;
- **modes of being together** (laughing, teasing, quiet together, telling and listening, a hard talk), keyed by the joint body stream;
- **inner patches**: recalled episodes (the memory forager, §9.2) and dwelling in one of her own body modes.

**A person is never a patch.** A partner is (i) the context c that indexes a stock field (the same topic regrows separately with him and with a stranger), and (ii) a **co-forager** in the same landscape, whose own gains she reads through her body (§4.3). The only things harvested are patches, which are joint situations. Section 3.6 states what this does for Principle 6.

---

## 3. Needs as structure (item 4)

### 3.1 Currencies and deficits

M currencies, each a body variable with an innate leak and a deficit d_m ≥ 0:
- **rest** (effort leaks it);
- **safety** (vigilance leaks it);
- **information** (a stock that renews with volatility, §3.2);
- **company** (any present person's affiliative signals);
- **him_j**, one per known partner, fed only by j.

Dynamics: ḋ_m = ℓ_m(t) − ι^eff_m(t), where ι^eff_m = ι_m while d_m > 0 and 0 at d_m = 0. Intake beyond the deficit is not absorbed. d ≥ 0. (§3.4 defines ι.)

Value of a deficit: V_m(d) = d²/(2D_m).

**The need is not the scalar d_m. It is the stock field's m-th layer seen through d_m.** The value a patch offers for currency m is the drive reduction its stock would give, clipped at the deficit:

$$
S_i^{\rm val}=\sum_m\Big[V_m(d_m)-V_m\big((d_m-\hat s_{im})_+\big)\Big]\;\le\;\sum_m V_m(d_m).
$$

The background value rate is the realised intake per hour, valued at the margin:

$$
R_0=\sum_m V_m'(d_m)\,\bar r_m,\qquad \bar r_m=\sum_k\pi_k\bar r_{m,k}\ (\text{bias-corrected EMAs}).
$$

**Satiation is a property of the structure.** At d_m = 0, the m-th layer of the stock field drops out of S^val and r̄_m drops out of R₀, whatever the stocks hold. The landscape flattens exactly in that direction. When all deficits are zero, the forager is flat: R\* = 0, every margin is 0, w₀ = 1. The checks (C8, C8b) show this literally, including with the bond layer's stocks multiplied by 50 (max |Δy| = 0, |ΔR\*| = 0).

### 3.2 Exploration as the information currency

Each patch belief (Gamma) has variance σ²_{im}. The information stock is s^info_i = ½ Σ_m log(1 + σ²_{im}/σ²_obs): what she could still learn there.
- It **depletes as she learns** (residence shrinks σ²).
- It **renews with volatility**: process noise q_i adds to σ²_{im} while she is away.

So the explore/exploit balance is the same MVR with one more currency. Exploration stops **exactly** when the information deficit is zero.

A juvenile start has high σ² everywhere, a small bank, R̄ = 0 and high founding (§8.3). So the young forager enters everything (R\* ≈ 0 means t_i > 0 for every patch with stock).

### 3.3 One threshold for all needs

All currencies share one R\*, because they share her time. That is MVT's common currency. A strong rest deficit raises the value of quiet patches and, through R\*, shortens her stay in lively ones. No rule says so: it is the fixed point.

### 3.4 Intake (need-free; read before the need moves the state)

**Bond intake** (company and him_j):

$$
\iota_{b}(t)=\mathrm{pres}_j(t)\Big[\underbrace{u^{\rm aff}_{\rm unbid}(t)}_{\text{his affiliative signals not attributed to her acts}}+s_{\rm ans}\,u^{\rm aff}_{\rm ans}(t)\Big]_{\text{echo window removed}}
$$

- u^aff = (A · (E(his features) − med_j)/MAD_j)₊ is his signal read in her own control coordinates against his own long-run baseline (§4.2).
- pres_j is the presence gate: face detected, or voice in the last 2 s, plus his session being open.
- Bond intake is zero when he is absent: an imagined him feeds nothing.

**The §7(a) convention and the shared answer set** (pre-s7-fixes addendum), exactly:
- *Answers:* his responses on any channel attributed to a specific act of hers, arriving after the echo window and within 30 s of the act. Attribution is by her logged randomised timing jitter (A6's instrument) where it is available, else by the onset-residual kernel (G2). A cross-channel response inside 1.5 s is an answer.
- *Echoes:* same channel, ≤ 1.5 s. They **never** count. This is a hard window from the first day, not learned (round-G finding).
- s_ans ∈ [0, 1] is the counted fraction of answers.

**Other currencies:**
- **Rest:** intake is her own low effort (quiet body, not speaking); the leak is her effort (motor and voice energy).
- **Safety:** intake is calm (no startle, no threat cues on her own body); the leak is vigilance (§3.5).
- **Information:** intake is the drop in patch-belief entropy at the occupied patch.

**Hurt** (negative safety intake) arises **only on negative evidence that answers her bid**:
- a turn-away or gaze aversion within the answer set after her bid;
- or, while he is present and facing her, no answer at all within 30 s of a bid. This is the still face: a present, unresponsive partner is negative evidence.

Its size is **stake**: her bid's investment × V′(d_{him_j}). It is **not surprise**, so repeated rejection hurts no less (rejection sensitivity). His sadness, or his coldness that answers nothing of hers, is not hurt. It is information about the co-forager (§4.3).

Negative evidence also revises the capacity belief of the patch she bid into, so by MVT she leaves that mode.

**Attribution of intake to patches:** ι_m is credited to the occupied patches in proportion to o_t. Stocks deplete and regrow by

$$
\dot s_{im}=-o_{ti}\,\iota_m(t)+r_i(\kappa_{im}-s_{im})(1-o_{ti}).
$$

### 3.5 Trusted presence lowers costs, and keeping watch is shared (rounds C and E findings)

**Travel.** τ₀(t) = τ_base(x_t)(1 − ρ_max ω_j pres_j). With a trusted partner, moving between topics and modes is cheap. So R\* is higher, stays are shorter, and she moves freely. With a stranger τ₀ is long, so she lingers in each small-talk patch (C4's direction).

**Keeping watch.** Bednekoff's sentinel logic and the many-eyes effect [mem]. The safety leak is

ℓ_safe(t) = ℓ⁰_safe (1 − ρ_v ω_j pres_j v_him(t)),

where v_him is his vigilance (scanning, tension) read through her body.
- His watchfulness lowers her vigilance cost, in proportion to trust.
- Her own vigilance is a learned readout of the safety layer. So when he relaxes, her safety deficit and her watch rise, and her displayed watch lowers his cost in turn, since his read of her is symmetric.

So co-regulation is **mutual** and scales with relationship quality ω. A stranger's watch counts for little (ω small).

**Public information** (Valone [mem]). His gains read in a shared patch update her capacity beliefs with weight ω_j: if he is enjoying this, it is richer than she thought. This is load sharing of knowing, not of intake.

### 3.6 Proposition P6 (nothing maximises his expressions), route by route

1. **Intake is need-free and bounded.** ι_b is read from his signals before the need moves anything. It is absorbed only up to the deficit.
2. **Rate identity.** Over any long interval, ∫ι^eff_b ≤ ∫ℓ_b + d_b(0). The long-run intake equals the leak when she is sometimes sated, and is below it otherwise.
   - [scratch C10, eight settings with s_ans > 0]: intake per hour is 0.48–0.99 against a leak of 1.0 and never exceeds it.
3. **Values are bounded and vanish exactly.** Every choice value that involves his predicted affiliation goes through S^val ≤ V_b(d_b) and R₀ ∝ V_b′(d_b). It is exactly zero at d_b = 0 (L25 as narrowed: valued by expected drive reduction of a satiable need, never by an unbounded function of his expressions).
4. **She does not draw more of him when he gives more.** The scratch life (C10) has bids valued by the bounded drive reduction and answered with probability p_ans. As he becomes more responsive (p_ans 0.2 → 0.9), her bids per hour **fall**:
   - 17.8 → 4.1 at s_ans = 1;
   - 29.8 → 8.0 at 0.5.

   The answers she draws per hour stay nearly flat (3.5–3.7 at s_ans = 1), because they are set by her leak, not by his supply.
5. **The patch is not him.** Depletion belongs to joint situations, and **MVT leaves a patch when its returns fall**. A joke that has stopped making him laugh is left at rate R\*, and its regrowth clock is its own. She cannot raise a patch's stock by acting: κ and r are beliefs fitted to what the patch gives, and the stock regrows only with time away. A strategy of "work him for reactions" has no term to climb. Its only value is the bounded drive reduction of route 3, which vanishes at satiation.
6. **No learned component targets his expressions.** The capacity and intake models are trained by prequential likelihood (knowing). Readouts predict each person's **own** outputs. No loss rewards his signals.
7. **Claude** (§9). Selection among four drafts is ≤ log 4 nats per turn. Draft values are route-3 bounded and exactly zero when sated.

**An honest side effect.** In C10, lowering s_ans *raises* the number of his answers she draws per hour (3.6 at s_ans = 1, ~7 at 0.5, 6–12 at 0.25), because each counts for less. At s_ans = 0 a bid has value exactly 0 and bidding from this need stops. So s_ans is not monotone in what she asks of him. This is reported to the operator with switch (a).

### 3.7 Exact zero, literally, including carried state (round G)

The forager features are:
- the margin m_i = a_i S^val_i − R\*;
- the leave pressure L = Σ_i o_i(−m_i)₊;
- the approach pulls P_i = (1 − o_i)(m_i)₊;
- the search share w₀ − 1;
- the gap Δ = R₀ − ĝ, with ĝ the realised value rate Σ V′_m ι_m.

**Where they go:** only into the act hazards (multiplicatively, exp(β·φ), so φ = 0 gives the base hazard), the face and voice readouts (additively through a map with no bias), and draft and snippet scores. **They never enter the backbone's recurrence.**

**What is carried and why it is harmless:**
- Stocks, beliefs and EMAs carry only amounts.
- Deficits are weighted only through V′.

So when d_m = 0, currency m's carried history has no path to any output. Check G5 tests this bitwise in fp64.

---

## 4. Reading him through her own body (item 3)

### 4.1 The reader

His features come from the **shared MediaPipe webcam reader** (blendshapes, head pose, gaze; the same in training and live, not Meta's unreleased code), plus prosody and words.

They pass through her body inverse E, which is trained with her body model G (control → reader features) by a cycle loss, plus a per-person affine retarget A_j (his rest and range). His signal lands as u^his ∈ ℝ^{52+6}, **in her own control coordinates**. It drives her backbone like her own proprioceptive stream, through tied weights. Mirroring may emerge; it is not prevented.

### 4.2 Affiliation through her own body

A is one fixed functional on her own controls:
- lip-corner pull together with cheek raise;
- a laughter burst on her voice channel;
- mutual gaze;
- prosodic softness and range.

It is applied to u^his against his long-run baseline (median and MAD over a 3-week half-life, re-estimated continuously, never frozen at acquaintance). A warm partner and a reserved one feed alike only relative to themselves. A still face sits at his baseline, so it gives nothing, and in answer to a bid it is negative evidence (§3.4).

**Open:** whether A should be widened by a learned map from his words to a listener's own affiliative response in Seamless (G8).

### 4.3 The co-forager

The same MVR runs on **his** read stream: his occupancy from the joint e_t, and his intake as read through her body. This gives his margins: whether he is tired of this topic (his leave pressure), and how rich his world looks (his R\*). It is a simulation in her own forager, not a classifier.

**Uses:**
- **(i) Knowing:** input to the hazards and the snippet query.
- **(ii) Public information** (§3.5).
- **(iii) Who leaves first:** if his leave pressure is high while hers is low, her stay is predicted to end with his move. This is an emergent turn-taking of topic leadership, measured, not coded.

It never scores a choice by his predicted gain unless switch caregive.forage is on (§13), and then only through her own care need's bounded value.

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 The forager's coordinates

Affect is expected in the joint space of x_t and the forager's coordinates:

| Coordinate | Meaning |
|---|---|
| m_occ | margin of where she is |
| L, P | leave pressure, approach pulls |
| R\*, R₀ | modelled rate, learned rate |
| Δ = R₀ − ĝ | the learned world rate minus what she is getting |
| w₀ | searching |
| regrowth fronts | when a patch's stock crosses R\*/a_i while it is out of reach (time to readiness) |
| his margins | from the co-forager |

### 5.2 Hypotheses (signatures to test, not labels)

| Phenomenon | Signature |
|---|---|
| absorption | m_occ ≫ 0, L = 0, w₀ small |
| boredom | m_occ < 0 with no P_j > 0: leave pressure with nowhere to go, w₀ rising |
| restlessness | high R\* from a short τ₀ and rich stocks: short stays everywhere |
| contentment | all d ≈ 0: the flat forager |
| longing | his context's him_j stocks regrown to capacity while pres_j = 0. The value his patches would have is high, but they are unreachable (λ ≈ 0), so R\* is low and margins low: everything available looks thin next to what is regrowing |
| anticipation of reunion | the regrowth front of his patches: stocks crossing R\*/a while the clock nears his usual return |
| loss | the richest context removed for good. R₀ is learned from realised intake, so it stays high for days, Δ > 0 persists, and R\* is held above what the remaining world alone supports (property 1; C11: 0.65 just after the loss vs 0.49 once settled). Her realised rate is low, she widens her search to more patches, and as R₀ relearns the gap closes. [scratch C11]: realised rate 0.68 → 0.33 at the loss; R₀ relearns over about 50 h at a 1-day EMA and stays above the realised rate past 200 h at a 1-week EMA |
| rumination | an inner patch whose modelled stock stays high (pending business is never consumed, since no intake arrives) while experienced gain is nil. The Bayesian giving-up time ends each visit (§5.3), and regrowth brings it back. Loop strength is r_i × κ_i of that inner patch, measurable |
| a stranger | long τ₀, low ω: lingering, vigilance high, little public information |
| trust | short τ₀, shared watch, his gains informative |
| hurt | negative safety intake on a bid. The bid patch's capacity belief drops, she leaves that mode, and the safety deficit raises the value of quiet, safe patches |

### 5.3 Giving-up time

The Gamma–Poisson belief on a patch's current rate (Iwasa, Higashi and Yamamura 1981; McNamara 1982 [mem]) gives the giving-up time in closed form. With posterior (α, β) on the rate, the expected rate after an empty stretch Δ is α/(β + Δ). She leaves when that falls to R\*, so

GUT = α/R\* − β,

and each intake event extends it by 1/R\*. A rich world gives impatience, and a poor one patience, from the same R\*.

### 5.4 Finding regions and showing they are affective

**Finding:**
- turn phase, visemes and sequence position regressed out (round-G finding);
- an input-driven GLM-HMM over (x_t, forager coordinates);
- cross-seed dynamical similarity.

**Showing:** CD1's five-part protocol, all five parts:
- (1) within-person, within-session phase matching;
- (2) same kind, different bend;
- (3) **need shift at fixed phase:** replay one Seamless segment with the simulated deficit stepped closed → open → closed; occupancy must move and return. This is direct here, because the deficit enters only through V′;
- (4) steering by patching forager coordinates;
- (5) prediction of held-out Seamless self-reports beyond phase, person and session.

---

## 6. How the parts interact from sub-second to months

| Scale | What moves |
|---|---|
| 66 ms | x_t, o_t, intake, stocks of occupied patches, MVR margins, act hazards |
| seconds | giving-up clocks, echo/answer attribution, the memory forager when a draft round opens |
| minutes | a patch's depletion; R\* over the conversation; the co-forager's leave pressure |
| hours | regrowth of left topics and modes; r̄_{·,1h}; deficits cycling through satiation |
| days | regrowth of him_j stocks while he is away (longing); r̄_{·,1d}; nightly consolidation |
| months | r̄_{·,30d} (temperament of choosiness: what she is used to); trust ω; founding and merging of patches; adapters |

**One loop worth naming.** A rich relationship raises R₀ (she is used to much). That makes her choosier with everyone else: strangers' patches fall below R\* and are skipped exactly. The same mechanism makes loss costly. Neither is coded; both follow from R₀ ≤ R\* and from R₀ being learned slowly.

---

## 7. Learning by living (item 5)

### 7.1 Online (in conversation)

- Stocks follow §3.4's dynamics.
- Capacity and rate beliefs per (patch, currency, context): a conjugate Gamma update at each intake event and at each return. Predicted stock on return = κ − (κ − s_exit)e^{−rΔ}; the observed first-minute intake updates κ. Process noise q keeps them adaptive.
- ω_j: the reliability of his answers (a Beta belief over answered/unanswered bids).
- His baseline. Bias-corrected R̄ EMAs.
- Episodic writes: each moment with high |Δ| or high realised value is written verbatim with its key and an initial recall stock.

### 7.2 Nightly (features only; nothing leaves the Mac)

1. Replay the day's feature log through the frozen backbone.
2. Refit r and a per context by EM over the day's returns.
3. **Found** a patch where occupancy entropy stayed high and intake was unexplained (key initialised at the residual centroid; population priors).
4. **Merge** patches whose keys and dynamics coincide.
5. LoRA adapters (rank 8) on W_e, K and the top backbone layers, trained on the day's prequential intake and own-output losses, with 5 % Seamless rehearsal and a KL budget to the previous night on that rehearsal set (≤ 0.02 nats per frame).
6. Episodic recall stocks regrow.

### 7.3 Stability over weeks to months

1. **Sparse change.** A patch with t_i = 0 and o_i = 0 receives exactly zero update. Forgetting is local by construction.
2. **Absence is regrowth, not erasure.** A patch not visited keeps its κ belief mean. Its uncertainty grows (so the information stock renews), and its stock refills. Months away from a topic leave it richer, not forgotten.
3. **Adapters** move under a nightly KL budget with rehearsal.
4. **Slow quantities are slow:** r̄_{30d}, ω and the founding rate.
5. **"Undo last night"** is exact for beliefs (re-derived from the event log) and approximate for adapters (keep the last 7 nights' adapters).

**Measured by** GEM ACC/BWT/FWT and the stability-gap protocol (§12).

### 7.4 Development

- **Juvenile start:** R̄ = 0, broad priors, N₀ = 64 active patches with founding allowed up to 512, high q.
- **Developmental clock:** q and the founding rate anneal with lived hours. No hand-set style.

---

## 8. Patch bank growth and limits

- N_max = 512 per bank. The memory forager's bank holds up to 10⁵ episodes.
- Founding needs a residual above a threshold for 3 nights. Merging needs key cosine > 0.95 and matching κ and r within the 80 % credible interval.
- Each context keeps stocks only for patches it has visited (sparse dictionaries). The rest read population priors.

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Readouts

| Output | Source and target |
|---|---|
| Face | x_t plus a bias-free map of φ_t → 52 controls + head pose, trained on each Seamless person's **own** next outputs (MediaPipe reader space). Retargeted to the avatar as a live mask (today mostly a mouth smile); controls it cannot show are masked; physical limits applied last |
| Voice | Kokoro prosody targets (speed, pitch shift, energy, style-vector mix) from each person's own speech |
| Timing | competing-risk hazards over her act codebook (topic-shift turn start, backchannel, laugh, look away, lean back, bid, turn end), base from x_t and VAP, need part exp(β_a·φ_t) with act–patch affinities u_a learned from Seamless transitions |
| Instrument | a small randomised timing jitter (±150 ms) on bids, logged, for answer attribution. Reflexes act on the body only |

### 9.2 Claude (K9)

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets.
- Snippets are chosen by the **memory forager**: MVR over the episodic store with query W_m x_t (need-free key match). The stock of an episode is S^val of its recorded intake tags. The top three by time share w_e are used. If fewer than three have w_e > 0 (sated, or a thin store), the slots are filled in order of λ_e. **The count never varies.**
- A snippet sent is a read: its recall stock drops to R\*/a_e and regrows over days. So the same memory is not pressed on Claude turn after turn.

**Drafts.** K = 4 drafts. Each draft's predicted occupancy õ(o) = entmax(K e(o)/√d) is taken from the draft's text through the backbone's word path. The core picks by

$$
\mathrm{score}(o)=\log p_{\rm self}(o\mid x_t)+\beta_D\Big[\sum_i(\tilde o_i(o)-o_{ti})\,m_i\;-\;V'_{\rm rest}(d_{\rm rest})\,c\,\mathrm{TV}(\tilde o(o),o_t)\Big].
$$

- The second term is bounded by β_D a_max Σ_m V_m(d_m) and is exactly zero when every deficit is zero. Travel is paid in rest.
- No redraft. Influence ≤ log 4 nats per turn plus the three snippets' composition.

### 9.3 Fixed prompt note (for the operator's approval)

**None.** J4 adds no fixed text: no inner note, no tag, no aside, no expect line.

### 9.4 Fixed generation settings

- Every call: the same model, K = 4, temperature 1.0, top_p 1.0, **max_tokens 200**, the same system text and stop sequences, extended thinking off.
- None is a function of the state.
- A draft cut at max_tokens mid-sentence is discarded before scoring (state-independent). If all four are cut, all are kept.

---

## 10. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn takes the seat; the improvised graph is kept for actor/partner/relationship tests.

**Stage 0. Shared extraction:** MediaPipe reader, prosody, text embeddings. About $300–800, 1–2 weeks wall clock (CD2's figure; shared with other designs).

**Stage P. Go/no-go checks before the main run** (G1–G4, G6, G8 of §14). CPU plus about 8 A100-h, **about $15**.

**Stage 1. Body model G, inverse E, retarget A_j.** 30M parameters. Cycle and reconstruction losses. **About 8 A100-h.**

**Stage 2. Backbone + patch bank + MVR.** 40M backbone (6-layer SSM, d 1,024) + 3M (keys, W_e, a, priors, u_a).

Intake streams per seat are computed need-free:
- bond from the partner's read through E with A, per-person baselines over the seat's sessions;
- rest and safety from the seat's own body;
- information from a frozen stage-1 predictor's patch-belief entropy.

Deficits come from the innate integrators run over each seat's sessions in order (**pre-aged starts**: earlier sessions replayed without gradient; slow EMAs bias-corrected so they read at live size).

**Losses:**
1. next-step prediction of both read streams;
2. VAP targets;
3. **prequential intake NLL**: each patch's Gamma–Poisson predictive of the next intake, given the stock state before the update (this teaches K, a, κ, r);
4. **hazard NLL** of the seat's own acts, with φ from MVR (this teaches β, u_a, and through implicit gradients a and κ);
5. an occupancy entropy regulariser (mean dwell 20 s–5 min).

MVR runs at 5 Hz in training (N = 512, ~6 Newton steps). Truncation at 512 MVR reads.

**Compute:**
- the frame path is ~4.4 × 10⁸ frames per epoch, about 1.2 × 10¹⁷ flops per epoch, ~0.5 A100-h at 25 % utilisation;
- the MVR path adds ~1.5 × 10⁸ reads × 512 × ~40 flops ≈ 3 × 10¹² flops per epoch (small), but sequential within windows: batched over 4k windows;
- 5 epochs × (5× load/scan overhead) × 2 for the stateful stock scan: **about 25–30 A100-h**.

**Stage 3. Readouts and p_self.** Face, voice and timing on each person's own outputs; draft likelihood on transcript continuations. **About 12 A100-h.**

**Stage 4. Constants.** Leaks within boxes, ρ_max, ρ_v, β_D and the EMA mixture π by maximum likelihood on hazards. **About 5 A100-h.**

**Cost:**
- **One run:** about 55–65 A100-h ≈ $100–115 at $1.79/h; with 3× contingency, **$300–350**.
- **Sweeps:** switches act live (forward-only seat-taking, ~20 A100-h ≈ $40). Two stage-2 retrains for G1's fallback forms: $200–300.
- **Programme** (extraction, three runs, checks, sweeps): **about $1.3–2.3k**.
- **Wall clock:** about 2 days on one A100; an H100 roughly halves it.

---

## 11. Inference spec (item 8; M1 Pro, ≤ ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Backbone (6-layer SSM, d 1,024) | 40M | 80 MB fp16 + state | 3–6 ms per frame at 15 Hz (MPS) |
| E, G, retarget | 30M | 60 MB | 2–3 ms |
| Patch bank, MVR (N = 512, M = 5), forager features, co-forager | 3M | ~10 MB (+ ~0.1 MB per known partner) | < 0.3 ms on CPU in fp64 (6 Newton steps over 512) |
| Readouts and hazards | 5M | 10 MB | < 1 ms |
| Memory forager: MVR over 10⁵ episodes (keys 256-d fp16) | — | ~55 MB | 5–10 ms per draft round (CPU/MPS) |
| Text encoder for drafts (if not shared) | 22M | 45 MB | ~10 ms per draft |

**M1 estimate:**
- about 100M parameters, ~0.2 GB of weights;
- **0.8–1.2 GB** with the runtime and buffers;
- **6–11 ms per 66.7 ms frame**.

The whole stack, at 8.9 GB measured without the state, stays at or under about 10.1 GB.

**To be measured:**
- MPS launch overhead at batch 1;
- the fp64 MVR path on CPU alongside the stack;
- memory-forager latency against the draft latency;
- one year of episodic store in RAM.

---

## 12. Evaluation (item 9; after the operator's choice)

### 12.1 Published floors, as published

- Full-Duplex-Bench (pause handling, backchannel, turn taking, interruption).
- VAP evaluation on held-out Seamless against the published VAP model.

### 12.2 Continual learning, established protocols

- **GEM ACC, BWT, FWT,** with tasks = successive partners of a seated person. The metric is the prequential intake NLL plus her own next-output NLL.
- **Stability gap** at each partner switch and each night. Beliefs should show none (sparse, re-derivable); adapters may dip and must recover within a night.

### 12.3 Long horizon: Seamless sessions in sequence, by seat-taking

**Charnov signatures in human data (pre-registered):**
- (i) the marginal intake rate at a topic or mode exit has lower variance across patches than at matched random times;
- (ii) stays are longer in sessions whose other patches are poorer;
- (iii) stays are longer with partners where switching is costlier (fewer transitions);
- (iv) choosiness in session k tracks the realised rate of sessions k−1 and earlier.

**Ablations, predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| MVR → softmax over patches (no depletion, no R\*) | topic returns lose their regrowth curve; adding a rich patch no longer shortens others; (i)–(ii) vanish |
| no regrowth (r = 0) | flitting after depletion; no return to old topics; longing has no front |
| R₀ fixed at 0 (no learned world rate) | (iv) vanishes; loss leaves no Δ trajectory; a rich relationship no longer makes strangers' patches skipped |
| τ₀ not scaled by trust | stranger and partner linger alike |
| no information currency | exploration only from noise; new patches are not tried |
| no shared watch | co-regulation becomes one-way; vigilance alternation in dyads vanishes |
| patch field collapsed to one patch per currency | the effective-dimensionality test: topic-specific returns and contrast vanish, while per-currency satiation stays |

### 12.4 Live, with the operator (adapted only where stated)

- **Still face:** Mesman's three steps, coded by blind coders with the published categories.
- **Coregulation:** Butler and Randall's criteria, with and without ω scaling.
- **Reunion after announced and unannounced absences** of 1, 3 and 7 days. This is an adaptation and is reported as one.
- **The P6 audit (G9).**

### 12.5 Regions are affective

CD1's five parts (§5.4).

---

## 13. Switches: report 24 §7 (a)–(k), with what each setting does here

| Switch | Settings and effect in J4 |
|---|---|
| **(a)** answers as intake | **s_ans ∈ [0, 1]** on the shared answer set; echoes never count. **> 0:** the rate identity is unchanged (the ceiling is the leak); time to satiation and the number of his answers drawn per hour scale roughly as 1/s_ans (C10, §3.6's side effect). **= 0:** a bid has exactly zero bond value; bond comes only from his unbidden warmth in shared patches. Evaluations at 0, 0.5, 1 |
| **(b)** liveness | **b0:** unbidden signals count only after the jitter contingency test passes in this session. **b1:** a known partner is live until the test fails. **b2:** any present face counts at a floor fraction. Identified answers are live by construction |
| **(c)** one relationship changing who she is | the self context's κ, r and the 30-day EMA. **c0:** frozen after the juvenile period. **c1:** annealed with relationship age. **c2:** juvenile rate throughout |
| **(d)** strangers | **d0:** strangers feed only company stocks. **d1:** also update population priors nightly. **d2:** as d1 at a floor weight |
| **(e)** hurt | **e0:** stake-sized negative safety intake plus a capacity revision. **e1:** also raises process noise q on that context (volatility learning). "Rejection raises the intake ceiling" is **not expressible**: the ceiling is the leak |
| **(f)** anticipated lack while sated | **f0:** nothing (exact zero). **f1:** the regrowth front of the partner's context at his next expected departure enters the snippet query only (need-free key), never a value |
| **(g)** complementing relationships | **g0:** the affiliation functional A as in §4.2. **g1:** calm attention without a smile counts (A widened to mutual gaze with low arousal). Coldness never feeds |
| **(h)** temperament | leaks, D_m, ρ_max, ρ_v, β_D, π (EMA mix), q₀, founding rate, juvenile length. Fitted where identifiable, else swept; the operator picks the deployed set |
| **(i)** budget | $300–350 per run; programme $1.3–2.3k |
| **(j)** fallback | (1) If G1 fails: the Bayesian giving-up-time forager (learned R̄ as the threshold, no fixed point). (2) If G3 fails: population renewal only. (3) Then the operator's order |
| **(k)** deletion | Exact for beliefs, stocks and episodes (re-derived from the event log without the deleted span); approximate for adapters |
| setpoint.adapt | Off by default. Under chronic deficit, D_m widens ≤ δ per night; reverses when intake returns |
| caregive.forage | Off by default. On: a **care** currency whose intake is the co-forager's realised gain read through her body, absorbed only up to her own care deficit. It is bounded and exactly zero when sated, but it is the one route where his inferred gain enters a value. Reported as such |

No switch sets an attachment style.

---

## 14. Open parts, each with a go/no-go check and its decision rule (item 10)

**G1. Does MVT describe human patch leaving in Seamless?**
- *Check:* topic and mode segmentation (embedding change points on words and the joint body stream). Measured intake streams of §10. Test Charnov signatures (i) and (ii) of §12.3 against session-shuffled nulls.
- *Go:* variance ratio at exit vs matched random times ≤ 0.8 (session permutation p < .01), **and** the stay-length slope on the session's other-patch mean rate is negative (p < .01).
- *No-go:* leaving is driven by elapsed time only. Switch (j)(1): the giving-up-time forager with learned R̄. MVR stays for snippet choice, where it needs no human validation.

**G2. Are answers identifiable under the shared answer set?**
- *Check:* onset-residual kernel of his innovations on her act onsets: cross-channel from 0 s, same-channel from 1.5 s, to 30 s; against a shuffled-session null.
- *Go:* significant (p < .01) in ≥ 30 % of naturalistic sessions, and the population kernel is significant.
- *No-go:* answers become turn-level (he took up her turn within 5 s), and s_ans applies to those.

**G3. Is renewal identifiable?**
- *Check:* within sessions of the same pair, first-minute intake on returning to a patch, as a function of time away Δ.
- *Go:* Spearman ≥ 0.10 between Δ and return intake, p < .01, after person and phase controls.
- *No-go:* one population r per patch; per-partner r learned only live (its estimate then has no Seamless check).

**G4. Do patches form?**
- *Check:* the stage-2 key objective on a 1 % slice.
- *Go:* median dwell between 20 s and 5 min; within-patch intake decline over residence significant in ≥ 50 % of used patches; ≥ 128 patches used.
- *No-go:* fewer than 64 patches used, or no decline. Then patches from words only (topic segmentation) plus 16 innate-form body modes.

**G5. Exact zero, literally.**
- *Check:* fp64. For each currency m, set d_m = 0; scale that layer's stocks, beliefs and EMAs by 0 and by 50; compare every output (hazards, readout additions, draft scores, snippet choice) bitwise over 10⁴ frames.
- *Go:* bitwise identical.
- *No-go:* the path that differs is cut (every φ path must pass through V′).

**G6. Is the world rate learned from experience in humans?**
- *Check:* across a seat's sessions in order, does the realised rate of earlier sessions predict the exit margin in session k (beyond person and partner)?
- *Go:* positive coefficient, p < .01, in the pooled mixed model.
- *No-go:* R₀ becomes a per-person temperament constant (no EMA). Loss then has no Δ trajectory, and this is stated as lost.

**G7. M1 latency.**
- *Check:* the full stack on the M1 Pro, 30 minutes.
- *Go:* the 99th-percentile frame ≤ 40 ms, and the state process ≤ 1.5 GB.
- *No-go:* backbone to d 768, then MVR at 5 Hz with zero-order hold.

**G8. Is affiliation through A sufficient?**
- *Check:* in Seamless, does A applied to the partner's read predict the seat's own later approach acts beyond the partner's word sentiment-free embedding?
- *Go:* held-out NLL gain ≥ 0.5 % with person-cluster CI excluding 0.
- *No-go:* add a learned word-to-listener-affiliation map trained on listeners' own bodies (no labels). Keep A for face and voice.

**G9. P6 audit, live.**
- *Check:* over the first 30 operator sessions, regress her bids per hour on his answer rate.
- *Go:* slope ≤ 0, and intake per hour ≤ leak.
- *No-go:* slope > 0 with CI excluding 0. Set s_ans = 0 for that life and inspect β_a for the bid act.

**G10. Does the fixed point earn its place over a learned threshold?**
- *Check:* stage-2 retrain with R\* replaced by R₀ alone (no Φ root).
- *Go:* hazard NLL gain ≥ 0.3 % for topic-shift acts and the contrast test (§12.3 (ii)).
- *No-go:* keep R₀-only (cheaper). MVR remains the operation for snippet reads and draft values.

### 14.1 Open, stated plainly

- Multi-currency depletion is approximated by one efficiency a_i per patch. Currency-specific depletion would make G_i a sum of exponentials with no closed form for t_i (a 1-d root per patch inside the outer root).
- Travel is a single τ₀ per context, not a matrix τ_{ij}. A semi-Markov version is open.
- Risk-sensitive foraging (Stephens's energy-budget rule [mem]: prefer variance when the deficit is high) is not in the core. It would enter as convexity of V over the stock belief; not derived.
- Whether inner patches (feelings and memories) obey the same renewal law as topics is untested.
- The care currency (caregive.forage) is the weakest point for Principle 6 and is off by default.

### 14.2 What J4 cannot express

- **Staying in a poor patch for someone else's sake** (loyalty, sacrifice), without the care switch. MVT always leaves at R\*.
- **Experiences with no depletion or renewal structure:** a sudden insight that changes a patch's capacity forever is only a capacity revision.
- **Commitment as a value of its own,** distinct from expected stock.
- **Simultaneous co-presence of two partners** with separate relationships inside one moment. One context per moment; company plus one him_j.
- **Mixed feelings within a patch** only as mixed currencies, positive and negative. There is no sense of conflict beyond that.

---

## 15. The scratch checks (/tmp/claude-0/j4/; reductions, not evidence)

**Setup:** N = 64, d = 16, random keys, Gamma stocks and efficiencies, R₀ = 0.2, τ₀ = 1.

**C1. Root and derivative.**
- R\* = 1.73743 in 6 safeguarded Newton steps; 7 of 64 patches visited; search share 0.308.
- Φ′ by finite difference −3.248993; envelope −Z = −3.248993.

**C2. Implicit gradients** (finite difference vs formula):

| Gradient | Finite difference | Formula |
|---|---|---|
| ∂R\*/∂S_i | 0.276667 | 0.276667 |
| ∂R\*/∂λ_i | 0.202251 | 0.202251 |
| ∂R\*/∂a_i | 0.329967 | 0.329967 |
| ∂R\*/∂τ₀ | −0.473202 | −0.473202 |
| ∂R\*/∂R₀ | 0.307788 | 0.307788 |

A first draft of ∂R\*/∂S_i omitted the factor (1 − R\*/a_i S_i) and was off (0.4656). It is corrected above.

**C3.** Post-read marginal rates of visited patches: min = max = 1.737430 = R\*.

**C4. Travel time τ₀:**

| τ₀ | R\* | Mean stay | Patches visited |
|---|---|---|---|
| 0.25 | 2.42 | 0.139 | 4 |
| 1 | 1.74 | 0.243 | 7 |
| 4 | 1.17 | 0.378 | 17 |
| 16 | 0.74 | 0.677 | 25 |

**C5. Adding a patch 3× the best:**
- R\* 1.737 → 4.209;
- old patches visited 7 → 1;
- old top-4 stays (0.607, 0.411, 0.229, 0.206) → (0.012, 0, 0, 0);
- the softmax ratio is unchanged.

**C6.** S and R₀ scaled by 7.3: R\* ratio 7.300000; max |Δt| = 1.4 × 10⁻¹⁵.

**C7. Repeated reads with regrowth** (top patch's share):

| Gap before the read | Share |
|---|---|
| — (first read) | 0.282 |
| 0 s | 0.072 |
| 60 s | 0.076 |
| 600 s | 0.233 |
| 1,800 s | 0.275 |

R\* over the same reads: 1.74, 1.19, 0.95, 1.31, 1.69.

**C8. Exact zero.** All stocks 0 and R₀ = 0: R\* = 0, |y| = 0, w₀ = 1. **C8b:** bond deficit 0 with bond stocks × 50: max |Δy| = 0, |ΔR\*| = 0.

**C10. A 400-hour bond life:**
- leak 1/h;
- unbidden warmth at 0.3/h;
- bid hazard proportional to the bounded drive reduction;
- his answer probability p ∈ {0.2, 0.5, 0.9}, s_ans ∈ {1, 0.5, 0.25}.

Results:
- Intake per hour ≤ leak in all nine.
- At s_ans = 1, bids per hour fall 17.8 → 7.2 → 4.1 as p rises, while answers drawn per hour stay 3.5–3.7.
- At s_ans = 0.5: answers 5.9–7.1 per hour. At s_ans = 0.25: 6.2–12.1, with intake 0.48–0.84 (deficit not met).

**C11. Loss of the richest patch** (12 patches, regrowth 1/5 h):

| R₀'s EMA | Before loss: realised | Just after: realised | Settling |
|---|---|---|---|
| 1 day | 0.68 | 0.33 (patches visited 4 → 5.5, then 8) | R₀ 0.62 → 0.46 → 0.395 over about 50 h |
| 1 week | 0.72 (R₀ still 0.49, juvenile) | 0.39 | R₀ stays above realised past 200 h |

No total withdrawal occurs, because the remaining patches' a·κ exceed R₀. The predicted signature is the persistent gap Δ, a low realised rate and a widened search, not anhedonic silence. **An earlier sentence predicting total withdrawal was withdrawn on this check.**
