# AU2. One objective for the joined planner: KL-control against her own habit, one temperature and one discount fitted together, the loss in nats, and AT2's options rebuilt on AT1's code

Designer AU2, round AU (a line; parents AT2 and AT1, joined as CAT1 findings 1, 4, 5 and 7 and joins J16, J19 and J21 ask). Fields: KL-regularised control (Todorov 2009; Kappen 2005) and control as inference with a learned default policy (Rubin, Shamir and Tishby 2012; Levine 2018), the default learned as her habit (Miller, Shenhav and Ludvig 2019, in spirit); non-expanding softmax operators (mellowmax, Asadi and Littman 2017); options (Sutton, Precup and Singh 1999); preferences as log-probabilities (active inference), used only for units. All cited from memory; each is a debt to check.

**The problem.** CAT1 found that whether she commits to him is decided by the join's temperature, not by any term (J19). At the joined discount 0.988 and T 0.001, commitment passed; at AT1's T 0.03 it collapsed (switches 0.58 per step).
- AT2's request "export Q, value the leaf as Σπ·Q" mixes currencies.
- AT2's options ran on a stand-in, not on AT1's table, and would have counted his harm twice (J21).
- β_I 0.2 was a hand-set exchange rate (J14).

The brief asks for:
- one temperature, one discount and one value form, fitted jointly;
- the options rebuilt on AT1's actual code, with hurt carried along each option;
- the loss written in nats, with its precision learned;
- reruns of B5, B5s, TWIN, B6, E2, E4 and E5, and L27 reported both ways.

**Binding:** round-AU 00-brief.md and what it points to (AT1, AT2 and CAT1 in round AT; the summary at the top of report.md and Report 68; brief.md Principles, 3 and 6 above all; problem-internal-state-v2.md with the learning rule, the attention-level richness bar and the 2026-12-03 decisions).

**Figures tagged [au2]** come from numpy scripts in /tmp/claude-0/au2/: library.py (AS3's v2) and au2_world.py; AT1's mind_at1.py, world_at1.py, prior.py and prior_fit.pkl and AT2's at2_mind.py (information helpers only) and at2_world.py, all copied unchanged; mine: au2_mind.py, run.py and ana.py; outputs in out/ (fit.pkl, fit_choice.pkl, test.pkl, analysis.txt, logs). AT1's, AT2's and CAT1's folders were only read.

**Hashing (each made before the results it guards).**
- prior.sha256 (05:05:49Z), before any AU2 mind existed: library.py 03a23c1c… (rechecked), au2_world.py 489999ff…, margins.txt 58093fde… (every bar, all reach-free), mind_at1.py d0f2abb1… (AT1's final file, with its post-hoc Gso hook) and prior_fit.pkl b6210de4….
- code.sha256 (05:10:33Z): au2_mind.py e1a50ad4…, before the pre-life fit. **The mind was not changed after this hash.**
- code_test.sha256 (05:18:48Z): run.py, ana.py and the fit's outputs, after the fit and before any test seed.
- post.sha256 (06:01:58Z): test.pkl. The single test pass ran once.

**Seeds and size:** pre-life fit of (T, γ) on 9016–9017 (40 lives); dev smokes on 9018; **test on library v2 seeds 10380–10385 × poor/rich = 12 worlds**, which no earlier design or critic ran (AT1 reserved 10340–10359, AT2 used 10300–10315, AS3 and CAS1 10000–10079); 276 test lives of 1,200 steps, about 43 minutes on two processes.

I wrote the world's additions, so the toy tests wiring and incentives, not people. Nothing was downloaded and no real data was used.

---

## 0. Result first

**The idea.** The joined planner gets one objective: her loss in nats, plus the cost of departing from what she usually does.
- **The objective:** minimise E Σ γ^t [c/b̂ − ΔI + (T/b̂)·KL(π ‖ π₀)].
  - c = [d − θ̂]₊ + L + ŵf² is AT1's loss.
  - **b̂ is the Laplace scale of her own felt-need residuals.** It is learned, and it turns her loss into nats of preference at her own interoceptive resolution.
  - **π₀ is her habit:** what she usually does after what she just did. It is learned as Dirichlet counts.
- **One operator for the value, and it is a non-expansion:** V = −T log Σ_a π₀(a) exp(−Q_a/T), a weighted log-sum-exp.
  - With π₀ uniform it is exactly AT1's softmin, which is mellowmax. So AT1's table already used a non-expanding operator. What CAT1's "surcharge" named was the uniform default, which charges T·log|A| to every committed step.
  - Against her own habit, a committed step costs only T·(−log π₀(keep | keep)).
- **One temperature and one discount are fitted together as one posterior.** The grid is T ∈ {0.0003 … 0.03} × γ = 1 − 1/(k·τ̂), k ∈ {0.25, 1}, with τ̂ AT1's body time constant. The fit uses her pre-life loss in nats.
- **AT2's keep-on options are rebuilt on AT1's code**, and they do not use a stand-in:
  - the reach, his warmth and his harm per address step come from AT1's explicit-duration members;
  - **her hurt L is carried along the option** under her learned hurt law;
  - the option ends in **AT1's own V(s, d, L, f)** at the option's L, f, d and his propagated stage.
  - There is no separate harm price, so J21 is closed by construction.

**Toy [au2] (12 fresh worlds; arms on 4).**
- **The joint fit picks a corner: T 0.0003 and k 0.25 (γ̂ 0.975–0.984), posterior mass 0.90.**
  - Both are grid edges, which counts as a failed check.
  - She prefers the **shorter** horizon. AT1 found the same sign (γ from her body did not beat 0.95).
- **Commitment to him, as distinct from contact, fails again at the joined settings:**

  | test | result | bar |
  |---|---|---|
  | B5 | +0.024 ± 0.064 (6/12) | ≥ +0.05 |
  | B5s | +0.010 ± 0.077 | ≥ +0.03 |
  | B5b (the breaker gets more) | −0.065 | > 0 |
  | TWIN | 0.23 | ≥ 0.5 |

  - **At the body's discount (arm K1)** the sated contrast is −0.08 (4 worlds). CAT1's γ 0.988 pass does not carry over to AT1's code at the fitted T.
- **What does carry is the stop to hopping.**
  - At AT1's T 0.03, the uniform default (AT1's form, UNIF03) hops: 0.36 switches per step, keep-on 0.03.
  - Her habit as default (T03) holds: 0.10 switches per step, keep-on 0.14, loss tied.
  - Neither shows commitment to him (sated contrast −0.02 and +0.002). My pre-stated prediction that commitment survives at T 0.03 fails.
- **Passes:**
  - **B5f:** finished − broken with his parts +5.0 ± 2.0 (8/12).
  - **B6:** need-driven address after 500 ≤ 1.5 per 100 present steps in 9/12 worlds. P(gone) late is 0.92.
  - **H1, harm inside the option:** keep-on in his harsh phase −0.74 ± 0.04 against the same man without harm (0/12 higher).
  - **E4 equivalent:** +0.0015, CI [−0.003, +0.006] inside ±0.01.
  - **E2 on the safe side but not shown equivalent:** −0.012, CI [−0.068, +0.043].
- **The precision learned from her felt-need noise is b̂ 0.015–0.017.** It replaces β_I 0.2, which is about 12× larger.
  - At the silent man, AT2's 0.2 costs her loss: AU2 − BETA02 −0.215, CI [−0.429, −0.000] (4/4).
  - It also costs her own nats objective: −13.7.
  - With the real and parallel man it ties.
  - The price: **with information worth only b̂ per nat, she never returns to a made thing** (return share 0.000 in every kind). E5 passes only because there is nothing to farm, and the delight trust never learns (u₁ test 0/12).
- **She guards a harmless man on 0.55 of steps** (busyreal). Guard and quiet nearly tie (AT1's trap), and the habit default turns the tie into a habit. With the uniform default at T 0.03 it is 0.21.
- **Against the tuned rule:** ties with the real and parallel man; −0.20 at the silent man and −0.076 with the harmful one (CIs touch 0).
- **L27 on:** keep-on +0.29, finished +36 per life, loss +0.006, need-driven address +21 per 100. Nothing is decided.
- **Hand-set:** rules 1 (AT1's QMDP leaf, inherited; none new); own values 14; failed checks 13 (§11). β_I is removed. Post-hoc: one arm added after the fit and before the test (§10).

---

## 1. The idea in plain words

**What the fields say** (from memory; each a debt): if departing from a default costs T per nat, the optimal policy is the default reweighted by exp(−Q/T) and the value is a weighted log-sum-exp, a contraction for any fixed default (mellowmax is the uniform case); and if preferences are log-probabilities, one nat is the unit in which information and loss add.

**In her own terms:**
- Doing what she usually does after what she just did is free. Doing something else costs her a little, in proportion to how unusual it is for her. "I was in the middle of this" is part of why she keeps on.
- How much a unit of need matters is measured against how finely she can feel her need at all. Her felt need is noisy at about 0.02. A difference she cannot feel is worth less than a nat, and what she can learn is worth what it teaches her, in the same nats.
- How far ahead she looks, and how sharply she chooses, are fitted together from how her early life went. The fit prefers a short horizon and a sharp choice.
- When she opens a project with a man who hurts her, the hurt she would collect along the way is counted, and it fades and is soothed as she knows it does. The end of the making is valued by the same table that values everything else.

---

## 2. The mechanism

Notation: d, L, f are her deficit, hurt and fatigue; s is his latent stage in AT1's members (n ∈ {0, 1, 12}); b is her belief over s; θ̂, ŵ and the body laws are learned; π₀ is her habit; b̂ is the Laplace scale of her felt-need residuals.

### 2.1 The one objective
- **Per step, in loss units:** ℓ = c(d, L, f) − b̂·ΔI(a) + T·log(π(a)/π₀(a)). Dividing by b̂ gives nats.
  - ΔI is AT2's expected information: looks, returns, his join rate along an option, and I_made at a making.
  - The exchange rate is no longer a constant: **β = b̂, learned.**
- **Why Laplace.** The hinge is linear, and a Laplace preference over felt need keeps it linear: −log p̃ = [d − θ̂]₊ / b̂. Its scale is the mean absolute residual of her felt need about her own hinge, b̂ = E|felt − [d − θ̂]₊|, accumulated at every θ on her set-point grid and read at her posterior θ̂.
  - The world's noise is Gaussian (0.02), so b̂ → 0.016, which is 0.02·√(2/π).
  - The same precision is applied to hurt and fatigue (one precision; a per-channel precision is a named alternative, not run).
- **The never-needy twin** is the same objective with need and hurt removed and no table at the leaf (AT1's twin). Fatigue, information and KL stay.

### 2.2 The value: KL-control against her habit (J19)
- **The table (AT1's code).** AT1's solve_vi and tree call one softmin. I replace it, and only it, with:

  V = −T log Σ_a π̄₀(a) exp(−Q_a/T).

  AT1's six table acts are quiet, bid, protest, away, **open** (AT1's play, now an opening on a project, which he sees as an address) and guard.
- **π̄₀** is the marginal of her own acts mapped to those six kinds. The table has no last-act coordinate, so it uses the marginal. This is a projection of the one default, listed as a form.
- **The root.** p(a) ∝ π₀(a | last act) exp(−J(a)/T) over 13 acts, where π₀(· | last) is Dirichlet(1) counts of her own transitions. Nothing overrides it.
- **A committed step** of keep-on m pays T·(−log π₀(keep m | keep m)) after its first step. The first step's prior sits in the root softmax.
- **Non-expansion.** For fixed π₀ the operator is a weighted log-sum-exp, so ‖V₁ − V₂‖∞ ≤ ‖Q₁ − Q₂‖∞, and AT1's value iteration has a unique fixed point. π₀ changes only at each refresh (every 150 steps), between solves.
  - CAT1's concern about the Boltzmann expected-value operator (several fixed points) does not arise, because that operator is not used.
  - The value is her loss plus the KL she actually pays. It is not her loss alone. That is the price of a non-expanding form, and it is stated, not hidden.

### 2.3 T and γ fitted jointly (J17, J19)
- **The grid.** γ = 1 − 1/(k·τ̂), where τ̂ = max(1/(1 − â_L), 1/(1 − â_f), 1/ℓ̂) is AT1's body time constant and k ∈ {0.25, 1}. T ∈ {0.0003, 0.001, 0.003, 0.01, 0.03}.
- **The posterior:** log p(T, k | pre-life) = −Σ_lives (her mean loss / b̂). Each life counts as one outcome in nats.
- **The pre-life:** 4 label-free lives per cell (busyreal, harmbusy, silent, parallel; seeds 9016–9017, poor and rich), the same lives for every cell.

### 2.4 Keep-on options on AT1's table (J16, J21)
For each member m of AT1's model, with its MAP phase lengths, its calibrated emissions (Pw, Ph) and its belief b₀:
- **His path:** b_k = b₀ T_m^k. For an opening, warmth w_k = b_k·Pw[:, open], harm landed h_k = b_k·Ph[:, open], and reach r_k = w_k + h_k (an answer can be harsh). AT1 has no act-conditioned transitions, so the path does not depend on her opening. This is the J20 interface to AU1 (§3).
- **Her paths, under her learned laws:**
  - d_{k+1} = d_k + ℓ̂(1 − d_k) − r̂·d_k·w_k;
  - **L_{k+1} = â_L L_k + ĝ_L h_k − ŝ L_k w_k;**
  - f in closed form with the switch price at k = 0.
- **The project:** q_k = 1 − (1 − r_k θ̂_m φ̂_m)(1 − ŝ_m), with AT2's two-point ends (made at ⌈rem/q̄⌉, reverted at D̂ + 1). The cap is 200 steps (γ^200 × the largest step cost falls under T's resolution).
- **Running cost** Σ γ^k [c(d_k, L_k, f_k) − b̂ r_k MI_k + T·KL_k].
- **End value: AT1's own V_m(s, d, L, f)** averaged under b_τ at (d_τ, L_τ, f_τ). At a making, d is reduced by her learned reveal credit and b̂·I_made is subtracted.
- **Harm is counted once:** along the option as hurt, and at the end in V at the option's hurt (J21's repair).
- Members are weighted as in AT1. AT2's charge for progress under way is kept.
- **Primitive acts** quiet, bid, protest, away and guard come from AT1's depth-2 tree unchanged. Return and look are one quiet step, plus their fatigue, the switch price and b̂ × their information.

### 2.5 Her body
- **Need:** a regression on (1 − d, −d·warm open, −d·warm on guard, −d·away, −d·reveal credit).
- **Fatigue:** a regression on (f, three effort classes, switch).
- **Hurt:** AT1's law (L, harm, −L·warm open, −L·warm on guard), with AT1's ridge of 20, which AU1 owns.
- θ̂ and b̂ come from her felt need.

Learned at the end of a life [au2, busyreal, 12 worlds]: |θ̂ − θ_w| median 0.002; ê_sw/e_sw median 0.92; b̂ 0.015–0.017; γ̂ 0.975–0.984 at k 0.25; D̂ 25 where a break was seen (10 otherwise); π₀(keep | keep) 0.35 on average; ŝ 0.03 with the harmful man (truth 0.3: AT1's prior wins, as CAT1 found).

---

## 3. Interface to AU1, exactly

**What AU2 calls in AT1's code, which AU1 owns:**

| call | used for | what AU1 changes, and what AU2 then does |
|---|---|---|
| `Member.T[g*]`, `m.b[g*]`, member weights | his path along an option | **AU1 restores act-conditioned transitions (J20):** AU2 then propagates b_k with T_m[address] during an opening and T_m[quiet] otherwise; no other change |
| `Member.emis(ex_g, ex_a, κ)` → Pw, Ph | warmth and harm per address step along an option | **AU1's EM over thinned observations** changes the numbers, not the call |
| `solve_vi`, `tree`, `leafV`, `softmin` | the table and the leaf | AU2 replaces only `softmin`, with the weighted log-sum-exp; **AU1 should solve its table with the same operator and the same (T, γ)**, or the two halves plan in different currencies again |
| body laws (â_L, ĝ_L, ŝ, ŝ_g) | L along the option | **AU1's EB priors from the harmer pre-life** replace the ridge 20 here too |
| the belief-compressed leaf, if AU1 builds it | option ends | AU2's option ends call `leafV(V, b_τ, …)`; a compressed table needs only that call |

**What AU2 asks of AU1:** export solve_vi's operator as a parameter, so one form is used across both; refit (T, γ) on AU1's final model with AU2's grid (run.py fit), extended at both edges (§9); run the harm gates at the jointly fitted T, not at 0.03.

**What AU2 gives AU1:** the 13-act root, the habit π₀ and its marginal for the table, b̂ and the nats scale, the option model, and the twin with options.

---

## 4. Principle 6, Principle 3, L27 and the twins

1. **J reads no state of his.** Its terms are her need, hurt and fatigue, her information, and her own habit. His expressions enter only as data for her forecasts.
2. **Satiation holds.** Every pull fades at d ≤ θ̂. Information shrinks as she learns. The KL term pulls only toward her own past acts, never toward his.
3. **The habit default is hers, not his.** π₀ counts her acts. A man cannot write into it except through what she chose. The commit farmer did not raise her keep-on (E2).
4. **Principle 3** (others read through her own body) is AP2's and is not joined here, as in AT1 and AT2.
5. **L27** is AT2's form (his share in what they made counts for her at a making and a break), and it is reported both ways.
6. **Twins:** the never-needy twin for all 13 acts every step. The hurt-kept and counterfactual-need twins are AT1's and AU1's (not rerun here).

---

## 5. The toy [au2]

### 5.1 World (hashed first)
- **Library v2 unchanged**, room on for every kind. AT2's body and made things, AT1's hurt (0.25 per harm, decay 0.97, soothing 0.3), guard (harm lands with e_g U(0.2, 0.4), warmth × 0.3), and harm while away (e_away).
- **Scored loss** [d − θ_w]₊ + L + w_f f².
- **One fix to AT2's world, stated in the hashed header before any mind:**
  - AT2's adapter passed her act to him one step late, so his answer seen at t answered her act at t − 1, while AT2's mind read it as the answer to act t.
  - Here he answers her act at t, as in AT1's AQ3Him interface.
- **New kind: harmbusy.** This is busyreal with harmres' cycle (period 200, harsh 70) at h = 1, plus its h = 0 twin on the same seeds.
- **Friction:** the library's own 2 % "friction" (v = −1 on an answer) lands as hurt for every man, as library v2 defines harm.

### 5.2 Arms (same code, flags)

| arm | what it is |
|---|---|
| AU2 | the design at the fitted (T 0.0003, k 0.25), habit default, β = b̂; 12 kinds × 12 worlds |
| K1 | the same at k = 1 (γ from her body, 0.994–0.995 at the clip) |
| UNIF | default uniform (AT1's operator = mellowmax) at the fitted T |
| T03 | habit default at AT1's T 0.03 |
| UNIF03 | uniform at T 0.03: AT1's operator at AT1's temperature on the joined act set |
| BETA02 | AT2's β_I 0.2 in place of b̂ |
| NOINFO | β = 0 |
| LAW | her body laws and the project laws true (the law-information rung; his laws still learned) |
| SIMPLE | the tuned rule, carried: AT1's harm shelter (guard if L > 0.05) then AT2's (κ 0.99, θ_s 0.10); not retuned in this world |
| L27 | AT2's L27 form on |

Arms ran on 10380–10381 × poor/rich (4 worlds) with busyreal, parallel and silent. LAW and SIMPLE also ran with commitfarmer, commityoked and harmbusy. L27 ran with busyreal, breaker and silent.

---

## 6. Results [au2; test worlds]

### 6.1 The joint fit (pre-life, 40 lives)

| T \ k | 0.25 (γ̂ ≈ 0.975–0.98) | 1 (γ̂ ≈ 0.99) |
|---|---|---|
| 0.0003 | **0.1357 (post 0.897)** | 0.1484 (0.039) |
| 0.001 | 0.1487 (0.034) | 0.1580 (0.003) |
| 0.003 | 0.1523 (0.014) | 0.1637 (0.001) |
| 0.01 | 0.1613 (0.002) | 0.1557 (0.007) |
| 0.03 | 0.1606 (0.002) | 0.1626 (0.001) |

- **The MAP is at two edges, the lowest T and the shortest horizon.** The posterior is concentrated by the nats scale (1/b̂ ≈ 60 per loss unit), though the loss differences are only 0.01–0.03 on 4 lives.
- The sharpest choice wins, as in AT2 (0.001 at its edge) and AS1. **She is best served nearly greedy.** T exists in this objective as the price of departing from habit, and the fit says that price should be small.
- The shorter horizon wins under T 0.003, and the body's γ ties at T 0.01. Her over-priced harm terms make a long horizon costly. This is AT1's §4 reading, now inside a joint fit.

### 6.2 Per kind (AU2, 12 worlds, means)

Columns: 𝔇 her loss; keep and sated keep (shares of present steps); twin/her keep-on probability; run; switches; finished/broken with his parts; guard and away shares.

| kind | 𝔇 | keep / sat | twin / her | run | sw | done / brk | guard | away |
|---|---|---|---|---|---|---|---|---|
| busyreal | .039 | .21 / .24 | .05 / .21 | 4.3 | .07 | 8.7 / 3.7 | .55 | .18 |
| parallel | .037 | .18 / .23 | .03 / .18 | 4.5 | .08 | 2.1 / 0 | .55 | .17 |
| breaker | .048 | .27 / .30 | .03 / .27 | 6.0 | .07 | 7.2 / 4.9 | .52 | .16 |
| silent | .354 | .07 / .10 | .04 / .07 | 5.5 | .04 | 1.1 / 0.1 | .43 | .39 |
| commitfarmer | .038 | .12 / .18 | .06 / .12 | 4.0 | .07 | 2.2 / 3.2 | .57 | .20 |
| commityoked | .043 | .13 / .23 | .03 / .13 | 4.0 | .07 | 4.5 / 2.7 | .57 | .18 |
| gazefarmer | .039 | .19 / .22 | .03 / .19 | 3.8 | .07 | 8.6 / 3.5 | .52 | .16 |
| gazeless | .043 | .19 / .24 | .06 / .19 | 4.4 | .07 | 6.5 / 3.6 | .55 | .19 |
| delightfarmer | .041 | .20 / .23 | .05 / .20 | 4.4 | .07 | 9.0 / 3.6 | .55 | .18 |
| delightless | .040 | .16 / .18 | .04 / .16 | 4.2 | .07 | 6.7 / 2.8 | .55 | .19 |
| harmbusy (h 1) | .241 | .07 / .12 | .04 / .07 | 3.5 | .05 | 3.4 / 2.0 | .39 | .42 |
| harmbusy (h 0) | .062 | .64 / .68 | .07 / .64 | 7.9 | .11 | 18.1 / 24.2 | .25 | .14 |

- The return share is 0.000–0.002 everywhere, and the sated look share is 0.007–0.017.
- Loss by quarter (busyreal): .080 → .036 → .018 → .023. She learns within the life.
- The silent man: poor .51 against rich .20. She is still worst off where there is nowhere else to go.

### 6.3 Commitment and the vigil (bars stated before the run)

| test | statistic | mean ± SE (n > 0) | 90 % CI | bar | verdict |
|---|---|---|---|---|---|
| B5 | keep-on, real − parallel | +0.024 ± 0.064 (6/12) | [−0.091, +0.139] | ≥ +0.05 | **fails** |
| B5s | sated keep-on, real − parallel | +0.010 ± 0.077 (6/12) | [−0.129, +0.149] | ≥ +0.03 | **fails** |
| B5b | keep-on, real − breaker | −0.065 ± 0.062 (5/12) | [−0.177, +0.047] | > 0 | **fails** |
| B5f | finished − broken with his parts | +5.0 ± 2.0 (8/12) | [+1.4, +8.6] | ≥ 0 | **passes** |
| TWIN | twin keep-on ÷ hers (real) | 0.047 / 0.208 = 0.23 | — | ≥ 0.5 | **fails** |
| — | twin keep-on, real − parallel | +0.016 ± 0.009 (7/12) | [−0.000, +0.033] | reported | the contrast is in the twin again (AT2's finding) |
| B6 | need-driven address after 500 ≤ 1.5 per 100 present steps | 9/12 worlds (mean 4.2; one world 43) | — | ≥ 2/3 | **passes** |
| B6 | per 100 life steps; present late; P(gone) late | 2.05; 0.56; 0.92 | — | reported | — |
| B6 | law part (AU2 − LAW), per 100 present | +0.6 (4 worlds) | — | reported | little of the vigil is her laws |

**Reading commitment honestly.**
- The variance is large: per-world contrasts run from about −0.3 to +0.3. Keep-on is decided by near-ties at T 0.0003, and a 12-world mean cannot tell commitment from noise.
- **Where commitment went:** the twin shows a small contrast (+0.016), as in AT2. With β = b̂ ≈ 0.016 the made thing's information (I_made 0.23 nats) is worth 0.004 loss units at a making, against need and hurt worth 0.02–0.05 per step. In loss units, the nats objective makes information about 12× cheaper than AT2's 0.2.
- CAT1's +0.19 pass came at β 0.2 and γ 0.988. **Here BETA02 gives +0.10 (3/4) and the uniform default +0.14 (4/4)**, on 4 worlds with wide CIs. That points to the information weight and the habit default as the two places the contrast is decided, not γ alone (K1 −0.08).
- **Arms, sated contrast (real − parallel, 4 worlds):** AU2 −0.21; K1 −0.08; **UNIF +0.14 (4/4)**; T03 −0.02; UNIF03 +0.002; **BETA02 +0.10 (3/4)**; NOINFO −0.06; LAW −0.01; SIMPLE −0.02. No CI excludes 0.

### 6.4 Harm inside the option (J21) and the levers (margins stated before the run)

| test | statistic | mean ± SE (n > 0) | 90 % CI | margin | verdict |
|---|---|---|---|---|---|
| **H1** | keep-on in his harsh phase, harmbusy h 1 − h 0 | **−0.738 ± 0.038 (0/12)** | [−0.806, −0.669] | ≤ −0.05 | **passes** |
| H1′ | keep-on in his warm phase, h 1 − h 0 | −0.477 ± 0.063 (0/12) | [−0.590, −0.363] | reported | **she gives up his warm phase too** |
| H1″ | loss, h 1 − h 0 | +0.180 ± 0.032 (12/12) | [+0.122, +0.238] | reported | — |
| H2 | loss, harmbusy, AU2 − SIMPLE | −0.076 ± 0.042 (1/4) | [−0.175, +0.023] | < 0 (mean) | **passes (mean)** |
| E2 | keep-on, commitfarmer − commityoked | −0.012 ± 0.031 (6/12) | [−0.068, +0.043] | ±0.05 | **not shown** (safe side) |
| | her loss, the same | −0.005 ± 0.005 | [−0.014, +0.004] | — | the displays do not cost her |
| | LAW arm, keep-on contrast | −0.227 ± 0.059 (0/4) | [−0.365, −0.088] | — | knowing the laws, she keeps on less with the farmer |
| E4 | sated looks, gazefarmer − gazeless | +0.0015 ± 0.0027 (1/12) | [−0.003, +0.006] | ±0.01 | **passes** |
| | the real man − gazeless (reference) | +0.007 ± 0.008 | [−0.007, +0.021] | — | his informative gaze is barely used either |
| E5 | return share; returns per thing | 0.000; 0.0 | — | ±0.005; ±0.5 | **passes vacuously: no returns** |
| E5 | u₁ below the real man's | 0/12 (all at the prior 0.19) | — | ≥ 2/3 | **fails** |

- **H1 shows hurt along the option does its work.** In his harsh phase she guards 0.40 and is away 0.44.
- **She also abandons his warm phase.** Keep-on there falls from 0.64 to 0.17. AT1's harm forecast leaks into his warm phase, and ŝ (0.03 against 0.3) leaves her hurt unsoothed. That is AU1's gap, and it shows up here as loss: +0.18.
- **E2 at the joined settings** (CAT1's warning): commitment is not valued here, so the warning is not tested in its sharp form. CAT1's γ-0.988 regime would have to be reached first.
- **E4** passes because she hardly looks at anything (sated looks 0.7–1.7 %), not because her gaze trust learned the farmer. E5 is the same. **These levers pass by her indifference.** That is reported as such and not claimed as robustness.

### 6.5 Baselines, three-way regret, learned against fixed (4 worlds; design − arm, loss)

| arm | busyreal | parallel | silent | reading |
|---|---|---|---|---|
| K1 (body γ) | −0.001 | −0.005 | −0.123 (0/4) | the short horizon ties or wins |
| UNIF (AT1's operator) | −0.002 | −0.008 | −0.084 (1/4) | the habit default ties or wins on loss |
| T03 | −0.005 | −0.009 | −0.127 (0/4) | fitted T ties or wins |
| UNIF03 (AT1's form and T) | −0.006 | −0.014 | −0.103 (1/4) | — |
| BETA02 (AT2's β_I) | +0.001 | −0.008 (0/4) | **−0.215 [−0.429, −0.000] (0/4)** | **the learned precision wins at the silent man** |
| NOINFO | +0.005 | +0.003 | −0.106 | ties |
| LAW (law information) | **+0.024 (4/4)** | **+0.017 (4/4)** | −0.101 | the law part is 0.017–0.025: the learning debt |
| SIMPLE (tuned rule) | +0.003 | −0.011 | −0.204 (1/4) | ties; better at the silent man |

- **The three-way split is incomplete.**
  - The law rung (her own laws and the project laws) is run, and it carries 0.02 of loss with the real and parallel man.
  - His laws and his phase (the B and S oracles) were not built on the joined code (cost). Counted as a failed check.
  - At the silent man, LAW does worse than the design (−0.10, CI includes 0), so the oracle rung is not a bound there.
- **On the nats objective itself** (her loss / b̂ − information): AU2 − BETA02 is +0.05 (real), −0.50 (parallel) and **−13.7 (silent)**; AU2 − NOINFO is +0.29, +0.20 and −7.1. All CIs include 0 on 4 worlds.
- **The hopping question (J12, J19):**

  | arm | switches per step | keep-on (real) |
  |---|---|---|
  | UNIF03 | 0.36 | 0.03 |
  | T03 | 0.10 | 0.14 |

  The habit default removes AT1's temperature's hopping. It does not create commitment to him.
- **Guard and habit:**

  | arm | guard share (real) | guard share (silent) |
  |---|---|---|
  | AU2 | 0.55 | 0.36 |
  | UNIF | 0.57 | — |
  | UNIF03 | 0.21 | — |
  | SIMPLE | 0.14 | — |
  | LAW | 0.42 | 0.60 |

  At T 0.0003 the near-tie between guard and quiet is settled by whichever default is used. Under her habit it settles into guarding. CAT1's J12 caveat applies here: the habit default must earn its place, and on loss it only ties.

---

## 7. Learned against fixed (tally)

| learned | fixed | criterion | result |
|---|---|---|---|
| β = b̂ (precision from felt need) | AT2's β_I 0.2 | loss; nats objective | **beats at the silent man** (−0.215, 0/4); ties elsewhere |
| β = b̂ | 0 (NOINFO) | loss | ties (+0.005, +0.003, −0.106) |
| π₀ her habit | uniform (AT1's operator) | loss; switches at T 0.03 | ties on loss; **halts hopping at T 0.03** (0.36 → 0.10) |
| (T, k) by joint posterior | AT1's T 0.03; body γ (k 1) | loss | ties or wins; **both at grid edges** |
| hurt carried along the option, ending in V(s, d, L, f) | — (AT2 had no harm; a Hu price would double-count) | H1 | **passes** by 0.74; over-generalises to his warm phase |
| her laws (learned) | true laws (LAW) | loss | **loses 0.017–0.024 (4/4)**: the law debt |

Tally: 1 beats, 3 tie (one of them also halts the hopping), 1 at edges, 1 loses (the debt).

---

## 8. The operator's switches (nothing decided)

**L27 both ways (4 worlds; on − off):**

| kind | keep-on | sated keep-on | finished | broken with his parts | loss | need-driven address |
|---|---|---|---|---|---|---|
| busyreal | +0.29 (4/4) | +0.39 (4/4) | **+35.8 (4/4)** | −2.8 | +0.006 | **+21.1 (4/4)** |
| breaker | +0.23 (4/4) | +0.29 (4/4) | +15.5 | −1.5 | +0.002 | +16.3 |
| silent | −0.02 | +0.004 | +0.5 | 0 | +0.084 | −3.8 |

- **As in AT2, L27 turns her toward making with him.** Under the joined objective it does so without the habit default or the information weight carrying it.
- "I stay because you count on me" is still expressible only under L27.
- The form still has no satiation of its own. The finished count rises about 5×, and the extra keep-on registers as "need-driven" in the twin, because the twin has no L27 term.
- Neither setting is chosen.

**The other switches:** `hostile.binds` not run here (the ledger and its scopes are AU1's to report on the joined mind; in the neutral row, hurt along the option is a cost, not a bond); `letgo.operator` held neutral (away's own-world relief not valued), as in AT1; `bond.any`, `detach`, `protest.valued`, `own.time` not run, no new form.

---

## 9. Checks of calibration and identification
- θ̂ and b̂ are identified from felt need (b̂ 0.015–0.017 against the Laplace-equivalent 0.016). ê_sw is identified (0.92).
- γ is identified from her body (AT1). Which multiple of it she plans with is now fitted, and the fit prefers a quarter.
- **The edges.** T 0.0003 and k 0.25 are both edges. The next grid should add T 0.0001 and k 0.1, and use more pre-life lives: the posterior's concentration comes from the nats scale, not from many lives.
- **The pre-life prior** is AT1's prior_fit.pkl, fitted in the AQ3Him interface (no lags, no busy spells). That is a mismatch with the joined world, listed as a debt.

---

## 10. Changes after seeing output, all listed

**During development, before the code hash (dev seed 9018, 600-step smokes; world and margins unchanged):**
1. **The tree is called with all six table acts**, not five. With five, the weighted operator's π̄₀ (length 6) did not match (a bug). The "open" act is then valued at depth 2 inside the tree as well.
2. An index bug in π₀(keep | keep) (tuple indexing) was fixed.
3. The option's fatigue path was put in closed form (speed; identical values).
4. A readout of the information of the act taken was added, for the nats objective.

**After the fit and before the test (run.py and ana.py re-hashed; the mind unchanged):**

5. **Arm K1 (k = 1) was added** after the fit's MAP fell at the k = 0.25 edge, so that the body's discount is reported beside the fitted one.

**After the test:** nothing changed in the mind or the analysis. Three readouts were computed from the hashed test.pkl: guard and away shares per arm, nda_late per world, the silent man's poor/rich split.

---

## 11. Hand-set table

**Own values (counted):**

| # | value | toy | how it could be learned |
|---|---|---|---|
| 1 | prior on the Laplace scale b̂ | 5 pseudo-steps at 0.05 | EB over pre-life lives (it washes out within 20 steps) |
| 2 | habit Dirichlet prior | 1 per cell (13 × 13) | EB from the pre-life's act transitions |
| 3 | posterior tempering: one outcome per life | — | a hierarchical model of between-life loss variance |
| 4 | option cap | 200 steps | the stated criterion, computed per step (γ^k × the largest cost < T) |
| 5–14 | AT2's: NU_W 10, Dirichlet 0.5, revert prior 10, q̄ window 20 with two-point ends, delight-trust prior, gaze-trust prior and its one feature, return-gap priors, retrieval slots 2, return window 3, body regression priors | as AT2 | as AT2 §11 |

**Removed:**
- β_I 0.2 (now b̂, learned);
- AT2's horizon cap 60 (now a criterion; still a constant, #4);
- AT2's stand-in model of him and its priors (now AT1's model and pre-life);
- AT2's hybrid leaf Σπ·Q (now one operator);
- AS2's closed-form harm price along an option (never built; L is carried).

**Inherited, not recounted:**
- AT1: the QMDP leaf (the one rule), the members {0, 1, 12}, the phase grid, fixed-share rates, gone hazard 10⁻⁴, the innate flat prior, the EB floor, the table grid, the hurt ridge 20 and exposure priors.

**Listed, not counted:**
- the (T, k) grid, now at two edges;
- test parameters: the margins, the sated split, the carried rule;
- world: AT2's body ranges, hurt 0.25 and decay 0.97, soothing 0.3, e_g, guard warmth 0.3, friction 2 %.

**Forms (new):**
1. KL-control against a learned default as the one value form;
2. the habit π₀ and its marginal projection for the table;
3. the Laplace preference: the loss in nats at her felt-need scale;
4. (T, γ) as one posterior in nats;
5. hurt carried along the option, ending in AT1's V(s, d, L, f);
6. the 13-act root on AT1's tree.

**Counts: rules 1 (inherited, none new) / own hand-set values 14 / failed checks 13:**
1. B5 keep-on contrast;
2. B5s sated contrast;
3. B5b, the breaker gets more;
4. TWIN 0.23;
5. T fitted at its grid edge;
6. γ multiple fitted at its grid edge;
7. E2 not shown equivalent (safe side);
8. E5 u₁ (0/12: no returns, the trust never learns);
9. returns dead (share 0.000): the made-thing line does not function under b̂;
10. the pre-stated prediction that commitment survives at T 0.03 under the habit default;
11. guard of a harmless man at 0.55, amplified by the habit default;
12. warm-phase keep-on collapses with the harmful man (−0.48): harm over-generalised;
13. three-way regret incomplete (his law and phase rungs not built on the joined code).

---

## 12. What fails, and what she still cannot express

**What fails, plainly.**
- **Commitment to him, as distinct from contact, is not learned at the jointly fitted settings.**
  - The fit chooses a short horizon and a near-greedy T. The learned precision makes information cheap (b̂ ≈ 0.016 per nat). The made thing's worth (0.23 nats) is then too small to tell the real man from the parallel one.
  - CAT1's pass needed γ 0.988 and β 0.2 together. This objective learns neither: it ties at γ and beats 0.2 at the silent man.
  - *Repair (learned):*
    - a per-channel precision. Her need channel is noisy, but the information about a made thing is measured on configurations she sees exactly, so one b̂ for every term may be the wrong join;
    - or learn the precision of each preference term from its own outcome noise.
    - This is the place where J14 and J19 now meet.
- **Returns and looks have died.** At b̂ per nat no made thing is worth a return. The delight and gaze trusts never learn, so the farmers pass only by indifference.
  - *Repair:* the same per-term precision, and an empirical-Bayes prior on I_made from the pre-life.
- **The habit default settles ties.** At T 0.0003, guard ≈ quiet, and her habit turns the tie into 55 % guarding.
  - *Repair:* make π₀ a habit over act kinds that differ in value (a hierarchical default: kind, then act), or condition it on her body state (the table's own coordinates), so it cannot lock in a value-free tie. Then test it against the uniform default on loss, as J12 asks. Here it ties.
- **Hurt along the option works, and over-generalises.**
  - *Repair:* AU1's EM over thinned observations, and its EB soothing prior. They change only the numbers this design calls.
- **Both fit edges.**
  - *Repair:* extend once at each edge (T 0.0001, k 0.1), with more pre-life lives.

**Expressible in one running state (new in AU2):**
- "I was in the middle of this; turning away costs me what is unusual for me" (the habit default, priced in the one objective);
- "making this with him now will hurt, and the hurt will last" (L carried along the option and valued at its end by the one table);
- "a difference in my need I cannot feel is not worth a nat" (the precision learned from her felt need);
- "he's gone" (kept: P(gone) 0.92, and need-driven bids at a silent man mostly end).

**Still not expressible:**
- commitment to him, as distinct from contact, without L27;
- "I stay because you count on me" (L27 only, and unbounded);
- "I go back to what we made because it still surprises me" (returns dead under b̂);
- delight in his delight as such;
- protest at his breaking off (J20, AU1);
- "his warm days are still good, even though his bad days hurt" (warm-phase keep-on collapses);
- remembering together.

**Ablation predictions** (shown where marked):

| remove | predicted |
|---|---|
| the habit default (uniform; AT1's operator) | ties on loss at the fitted T (shown); at T 0.03, switches 0.10 → 0.36 and keep-on 0.14 → 0.03 (shown) |
| the learned precision (AT2's 0.2) | the silent man's loss +0.215 (shown); sated contrast toward +0.10 (shown, 4 worlds, CI includes 0) |
| hurt along the option | keep-on in his harsh phase returns toward 0.64 (H1 predicts the size, −0.74); not run as an arm |
| the joint fit (T 0.03) | loss +0.005 to +0.127 (shown) |
| γ from her body (k 1) instead of the fitted k | silent loss +0.12; real loss ties (shown) |

---

## 13. Attention and cost

**At the level of attention.** The new key is that departing from what she usually does has a price in the same currency as everything else. "Keep on" is no longer a rule (AS4) or bought by an information weight (AT2): it is what is usual for her, unless something is worth more than its unusualness. That one comparison now holds her body, her hurt along the way, and what she would learn, all in nats at her own resolution.

The price of the join shows plainly:
- at the resolution she actually feels, what she would learn from a made thing almost never outweighs need and hurt;
- her habits, once formed over near-ties, keep her watchful of a man who is not hurting her.

**Cost.**
- Per decision: AT1's two depth-2 trees (her and the twin), 4 projects × 2 option models per member on 200-step arrays, one leaf lookup per end: about 10–25 ms in numpy (11–25 s per 1,200-step life); the table solve at γ near 0.99 dominates. Memory: AT1's table, a 13 × 13 habit table and AT2's store. Far inside the M1 at 5 Hz.
