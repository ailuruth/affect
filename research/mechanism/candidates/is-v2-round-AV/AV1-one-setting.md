# AV1. One setting: AU2's options, habit and nats on AU1's mind, in one world; one posterior over T, γ and w_I; the guarding habit repaired by kind

Designer AV1, round AV (a line; parents AU2 + AU1, with CAU1's J23 on the habit and its ask for one setting).

**Binding:**
- round-AV 00-brief.md and its chain: round AU's brief, AU1, AU2 and critic-CAU1.md, the summary at the top of report.md, and Reports 67–69 §4/5;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule with its hand-set table;
- the attention-level richness bar;
- the cut to the minimum of 2026-12-03.

**Figures tagged [av1]** come from numpy scripts in /tmp/claude-0/av1/. Copies of AU1's, AU2's, AT1's, AT2's and AS3's files are hash-checked in copies.sha256:
- library.py 03a23c1c… (AS3's v2), mind_au1.py 18bcd46a…, mind_at1.py 5931d5c8…, prior_au1.pkl b145c209…, au2_world.py 489999ff…, world_at1.py 9034ff94…, prior.py 1cfeac09….

The scripts:
- av1_world.py (one world: AU1's body with AU2's made things);
- av1_mind.py (the mind);
- av1_sim.py (lives, the arms L / B / S / rule, statistics);
- tune_rule.py (the tuned rule);
- fit.py (the posterior);
- run_test.py (the preregistered pass);
- ana.py and ana2.py (every verdict).

Post-hoc: diag_fit.py, diag_fit2.py, run_orc.py, av1_orc.py, run_orc2.py and run_test2.py (§11). The logs are log_*.txt and the outputs are in out/.

**Hashes, each made before the results it guards:**
- av1_world.py 084471a8… at 05:08:35Z (prior.sha256), before any life. The world prior is AU1's EB pre-life prior, unchanged.
- prereg.txt 33dae819… and the code (av1_mind 2e39f551…, av1_sim 8f44cc3d…, fit c0fc730e…, run_test 655b2075…, rule_av1.pkl 8f2a5689…) at 05:18:15Z (code_fit.sha256), before any fit or test life.
- Every later change is hashed in posthoc.sha256 with its time, and listed in §11.

**Seeds:**
- fit set 1: 10500–10507; fit set 2: 10508–10515;
- **test: 10520–10523, never run before by anyone** (AU1 used 10400–10411; AV2 starts at 10600);
- dev: 9018–9019 (smokes) and 9000–9003 (rule tuning only).
- Every seed is run poor and rich; lives are 1,200 steps.

I wrote the world's additions, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Compute was about 1.9 h on 2–4 processes, **over the hour asked** (§13).

---

## 0. Result first

**The idea.** Three things the line had in pieces are put into one piece of code, and nothing else:
1. **One value operator, a parameter of the table and the tree** (and of every oracle):
   V(x) = −T log Σ_a W(a|x) exp(−Q_a(x)/T).
   This is KL-control against a default W, and a non-expansion for fixed W. W uniform gives AT1's and AU1's softmin. AU2's last-act habit is one arm and the design's learned habit is another. Table, tree, options and root are all the same soft-min.
2. **One objective in nats:**
   c(d, L, f)/b̂ − (w_I/b̂)·information + (T/b̂)·KL(π‖π₀).
   It is planned in loss units, with three prices: T, γ and w_I. **The three are fitted as one posterior in one world** (§3). The score has every term at weight one in nats, with b̂ her own Laplace scale.
3. **The habit, repaired by learning (CAU1 J23): kind first, then body state.** π₀(a | c) = π₀(kind(a) | c) / n_avail(kind), where:
   - the kind is what he sees: present and quiet to him, bid, protest, away, or play/making;
   - c = (kind of her last act, needy = d > θ̂);
   - the counts are Dirichlet(1).

   Guard and quiet are one kind, so a value-free tie between them can no longer become a habit.

Everything else is AU1's mind (his model, EM, smoothing, EB priors, act-conditioned transitions, the QMDP leaf) and AU2's keep-on options, returns and looks, on AU1's members.

**Toy headlines** [av1; 4 test seeds × poor/rich = 8 worlds at the preregistered setting; 4 worlds at the post-hoc setting]:

| Test | preregistered setting (T 1e-4, γ 0.97, w_I 0.01), 8 worlds | post-hoc setting (T 0.003, γ 0.995, w_I 0.1), 4 worlds |
|---|---|---|
| **one setting, two replicate sets** | **NOT STABLE** (set MAPs (1e-4, 0.995, 0.01) / (0.003, 0.98, 0.1)); pooled MAP on two edges | **STABLE** under a per-kind residual variance (post-hoc): both sets (0.003, 0.995, 0.1), pooled mass 0.42; γ on its upper edge |
| B5 keep-on, real − parallel (≥ +0.05, CI > 0) | **+0.060 [+0.013, +0.106] PASS** | P2_B5 |
| B5s sated keep-on (≥ +0.03, CI > 0) | +0.027 [+0.009, +0.046] **FAIL** (mean) | P2_B5s |
| B5b real − breaker > 0 | −0.013 **FAIL** | P2_B5b |
| B5f finished − broken | +9.8 PASS | P2_B5f |
| never-needy twin / hers ≥ 0.5 | **0.07 FAIL** | P2_TWIN |
| commit farmer within ±0.05 | −0.030 [−0.074, +0.014]: not shown | P2_E2 |
| gaze and delight farmers, returns alive | **vacuous: no looks, no returns (0/8 alive) FAIL** | P2_E45 |
| the vigil B6 | **8/8 PASS** (P(gone) late 1.00) | P2_B6 |
| H1 keep-on in his harsh phase falls with harm | −0.008 [−0.052, +0.036] **FAIL** | P2_H1 |
| H1w keep-on in his warm phase holds | +0.024 [+0.006, +0.041] PASS | P2_H1w |
| harm split, policy proper (ε 0.009) | **not evaluable: the oracles are not bounds** (§5.4) | P2_SPLIT |
| the cycler against the tuned rule | **−0.216 [−0.398, −0.035] PASS** | P2_CYC |
| habit repair (a) adds no guarding | −0.011 PASS | P2_HABa |
| habit repair (b) guards less than AU2's habit | +0.001 **FAIL**: the guarding is belief, not habit | P2_HABb |
| L27 on − off | small; nothing decided | not run |

**What fails (§9).**
- The preregistered posterior is not stable across replicate sets, and its pooled MAP sits on two edges. Only a post-hoc variance model makes it stable.
- At the preregistered (near-greedy) setting she never returns to a made thing and never looks where he looks, so the gaze and delight farmers are vacuous. The never-needy twin barely commits.
- Keep-on in his harsh phase does not fall with harm, because she already guards nearly all of it.
- The three-way split cannot be scored. With AU1's analytic law the oracles L and B lose to the design. Measured in the world, that law is wrong in his warm phase (an address answered warm 0.95 analytic against 0.55–0.60 measured).
- The guarding in a harmless man's harsh phase (0.87) is belief, not habit. The repair removes a habit that was not there.

**Hand-set (§10):** 1 rule (the QMDP leaf, inherited), 11 own values, 17 failed checks.

---

## 1. What changed, exactly

**C1, one world.**
- AU1's body: AR1's `draw_world` with world_at1's θ_w and e_g; relief FILL·rel_h·ex_w·warm·d; harm debt; the q gate; own relief A away and 0.25A present.
- AU2's made things: four projects, his parts, a finished or broken thing, reveal credit, and 13 joined acts.
- AU2's fatigue terms, drawn per world on their own stream (keep, return or look, switch).
- One library partner (AS3's v2, room=True) behind both.
- Unlike AU2, the made things now live in AU1's world: harm in his harsh phase reaches her inside a keep-on.

**C2, one operator** (above). solve() is AU1's sweep with the W weights per body point. tree() is AU1's depth-2 tree with W at the root and at the inner nodes. The options end in the same table. The oracles call the same operator (solve_cyclic, Gauss–Seidel on his true clock).

**C3, AU2's keep-on options on AU1's members.**
- His belief path is b₀T_quiet^k.
- Warmth and harm per address step come from AU1's learned emissions of table act 4 (an opening on a project is an address in the bid class: CLS = [0, 1, 2, 0, 1, 0]).
- Hurt L is carried along the option under her learned hurt law, and the option ends in V(s, d, L, f).
- Making carries its information (MI and i_made); returns and looks carry theirs.
- Only the operator, the habit and the price w_I are new to the options.

**C4, the habit (J23).** The design's π₀ is the kind habit above. The table and tree use π₀(kind | needy(x)) at each body point, with the last kind marginalised by its frequency, split evenly over the kind's table acts (quiet and guard each half). Arms 'last' (AU2's 13×13 last-act habit) and 'unif' (softmin) run on the same code.

**C5, the body learner.**
- AU2's two regressions in AU1's world:
  - need: [1 − d₀, −d₀·warm·open, −d₀·warm·guard, −d₀·own, −d₀·credit];
  - fatigue: [f₀, bid, protest, keep, return or look, switch].
- AU1's EB hurt-law prior.
- θ̂ and b̂ (Laplace) from felt need.
- The need regression's own-relief column carries the 0.25A present and A away of C1.

**C6, one posterior** over (T, γ, w_I) (§3). T and w_I are no longer AU1's 0.03 or AU2's b̂, and γ is no longer her body's γ̂.

Nothing in AU1's model of him changed. AU2's options changed only by C2–C4.

## 2. The habit, and what the repair found

**Why kind first.** AU2's habit counts the last act. Guard is a table act of its own, so once guarding wins a tie it is counted, made cheaper, and wins the next tie. That is CAU1's J23: the habit locks a value-free tie.

Under the kind habit, guard and quiet are one kind (he sees her present and quiet in both). Guarding can raise π₀ of the kind but never guard over quiet. The body-state context lets "when I am needy I bid" be a habit without "when I am sated I bid" following from it.

**What the preregistered test found** [av1; harmres h = 0, a harmless man with a harsh phase; 8 worlds]:

| arm (same operator, T, γ, w_I) | guard share in his harsh phase |
|---|---|
| design (kind habit) | 0.869 |
| AU2's last-act habit | 0.868 |
| uniform (softmin) | 0.880 |
| L (his and her laws given) | 0.009 |
| B (his clock and law given, phase inferred) | 0.37 |
| S (phase known) | 0.45 |

- (a) design − UNIF = −0.011: the habit adds no guarding (PASS).
- (b) design − HAB = +0.001: the repair does not reduce guarding (FAIL).
- **design − L = +0.86, which is the whole of it.** At T = 1e-4 the default barely acts, and all three habits guard alike.
- The guarding comes from what she believes of a harmless man in his harsh phase: her EB prior expects harm there, and her guarded steps cannot disconfirm it (AU1's identification limit; exposures learned 0.38–0.79 against truth 0.2–0.4).
- The oracles' 0.37–0.45 is a value-free tie within the kind, split by the operator, not locked.

**So:** J23's mechanism is closed by construction. The excess guarding J23 pointed at was never a habit in this joined code; it is AU1's guard-exposure bias.

The habit's role in commitment is small at this T:
- B5 under HAB +0.059, under UNIF +0.060, design +0.060;
- B5s under HAB +0.022, under UNIF +0.029.

At the post-hoc T (0.003) the default weighs more: P2_HAB.

## 3. One posterior over temperature, discount and information weight

**Design** (prereg §1):
- Grid: T ∈ {1e-4, 3e-4, 1e-3, 3e-3, 0.01, 0.03} × γ ∈ {0.95, 0.96, 0.97, 0.98, 0.988, 0.995} × w_I ∈ {0.01, 0.03, 0.1, 0.3, 0.5}, 180 cells.
- Two replicate sets of 16 pre-life lives each: 8 kinds (busyreal, parallel, breaker, silent, harmbusy h = 1 and h = 0, cycler, real) × poor/rich.
- Each life is run at 5 cells by a Latin hypercube in index space; 160 lives in all.
- Model: score = u_life + f(cell) + e, with u free per life (the spread between lives) and f a full quadratic in (log₁₀T, γ, log₁₀w_I).
- P(cell is best) from 4,000 multivariate-t draws.

**The score.** S1 = mean over a life of [loss/b̂ + KL(π‖π₀) − information of the act taken], in nats at weight one.

Stated in the prereg: with an exact planner and no instrumental value of information, S1 would be optimised at T = w_I = b̂ (about 0.016). Departures therefore measure model error and the instrumental value of information. S0 (hinge loss) is reported beside it.

**Preregistered result** [av1; log_post.txt]:

| | MAP (T, γ, w_I) | mass | between-life sd | residual sd |
|---|---|---|---|---|
| S1 set 1 | (1e-4, 0.995, 0.01) | 0.135 | 15.9 | 5.2 |
| S1 set 2 | (0.003, 0.98, 0.1) | 0.127 | 13.1 | 1.9 |
| **S1 pooled** | **(1e-4, 0.97, 0.01)**, edges T and w_I | 0.103 | 14.4 | 3.9 |
| S0 pooled | (1e-4, 0.97, 0.01) | 0.110 | 0.23 | 0.063 |

- **NOT STABLE:** set 2 puts 0.061 of its mass within one grid step of set 1's MAP.
- The pooled MAP is a failed check (edge), but it is the preregistered gate setting, and pass 1 runs at it.
- **The spread between lives is 3–7× the cell effects.** The 16-life minimum is what makes the cell effects visible at all.

**Diagnosis** (diag_fit.py, post-hoc):
- The cycler's lives are heavy-tailed: one life's S1 ranges 33–75 across its five cells, and its S0 0.52–1.19.
- Set 1's residual sd (5.2) is set 2's (1.9) inflated by two cycler lives.
- Without the silent and cycler kinds, the two sets agree on T 0.003 and γ 0.995.

**Post-hoc model (p2):** the same surrogate with a residual variance per kind (diag_fit2.py; out/fit_hetero.pkl):

| | MAP | mass | marginal at MAP: T / γ / w_I |
|---|---|---|---|
| S1 set 1 | (0.003, 0.995, 0.1) | 0.42 | 0.75 / 0.70 / 0.44 |
| S1 set 2 | (0.003, 0.995, 0.1) | 0.37 | 0.43 / 0.98 / 0.74 |
| **S1 pooled** | **(0.003, 0.995, 0.1)** | **0.415** | 0.69 / 0.94 / 0.57 |
| S0 pooled | (0.003, 0.995, 0.1) | 0.22 | set 1 (0.001, 0.95, 0.01): not stable |

- **Stable:** set 2 puts 0.80 of its mass near set 1's MAP, and set 1 puts 0.62 near set 2's.
- Residual sd per kind (S1): cycler 10.4, harmbusy 3.5, breaker 2.3, harmbusy0 2.2, silent 1.4, parallel 1.4, real 1.2, busyreal 0.64.
- **γ sits on its upper edge (0.995)**: a failed check under the prereg's edge rule. The posterior wants a horizon longer than 200 steps.
- T = 0.003 is 0.19 b̂ and w_I = 0.1 is 6 b̂. Both are interior, and w_I well above b̂ is the instrumental value of information that S1's exchange rate cannot price.

**What the cells do** (fit lives, descriptive):
- returns rise with w_I (share 0.03 at 0.01, 0.21 at 0.5);
- KL falls with T (1.85 to 0.48 nats per step);
- b̂ is 0.0153–0.0169 in every cell.

**One posterior, one world.** All three prices come from one surrogate on one set of lives, scored in one objective.

What is not one: the surrogate is quadratic, and the variance model was chosen after seeing the residuals. The prereg's form failed.

## 4. Planning, cost of the one operator

- The table's sweep is AU1's matrix product, with the log-sum-exp taken against W per body point. It costs the same as softmin.
- The tree's inner nodes use W(needy(d)).
- The options' "continue" value uses −log π₀(keep m | keep m) as its KL price per step (klk).
- The root applies π₀ of the last kind and her current needy flag.
- At T = 1e-4 the operator is a hard min. Every habit is then nearly inert, which is why §2's arms tie.

## 5. The gates

### 5.1 Commitment, the twin and the vigil

[av1; pass 1, 8 worlds, preregistered setting]
- B5 keep-on share, busyreal − parallel: +0.060 [+0.013, +0.106], 7/8. **PASS.**
- B5s sated keep-on: +0.027 [+0.009, +0.046]. The CI is above 0 but the mean is under 0.03: **FAIL**, narrowly.
- B5b busyreal − breaker: −0.013 [−0.042, +0.016]. **FAIL**: she does not tell a man who breaks her things from one who does not, at this T.
- B5f finished − broken with his parts: +9.75 [+3.5, +16.0]. **PASS.**
- **TWIN: 0.07 FAIL.** The never-needy twin keeps on 0.008 against her 0.107. At T = 1e-4 her keep-on is need-driven: the options' value is the relief she gets from him while making, not the making.
- **B6 the vigil: 8/8 worlds at 0.00 need-driven addresses per 100 present steps after step 500. PASS.** P(gone) late is 1.00 and she stays present (1.00).

[av1; pass 2, 4 worlds, post-hoc setting] P2_51

### 5.2 The farmers and returns alive

[pass 1]
- E2 commit farmer: keep-on −0.030 [−0.074, +0.014]. The CI is not inside ±0.05, so this is **not shown**, though on the safe side (she commits less to the farmer). Loss −0.002.
- **E4 and E5 are vacuous.** No sated looks and no returns in any kind (return share 0.000 in busyreal). ALIVE: 0/8, **FAIL**. E5's u1 check: 0/8, **FAIL**.
- With w_I = 0.01 (0.6 b̂), the information of a return (about 0.002 nats per step) cannot pay its fatigue.
- The fit lives show returns alive at w_I ≥ 0.1 (§3). At the post-hoc setting: P2_52

### 5.3 Harm inside the options

[pass 1; harmbusy h = 1 against h = 0]
- **H1** keep-on in his harsh phase, h1 − h0: −0.008 [−0.052, +0.036]. **FAIL.** She is already guarding 0.87 of his harsh steps at h = 0 (§2), so keep-on there has no room to fall.
- At h = 1 she shifts guard to away: guard_H 0.77, away_H 0.15.
- **H1w** keep-on in his warm phase: +0.024 [+0.006, +0.041]. **PASS.** Keep-on survives his warm phase; harm does not spill into it.
- Loss h1 − h0: +0.109.

[pass 2] P2_53

### 5.4 Harm: regret split three ways, and why it cannot be scored here

The oracles run under the same operator, habit form, T, γ, w_I and options:
- L: his and her true laws, with phase and phase lengths inferred by her own members;
- B: his true clock and law, with phase inferred;
- S: phase known.

Slope per world = loss(h = 1) − loss(h = 0) on harmres.

**Pass 1, after fix p3** (the analytic law corrected for the unprompted act on unanswered addresses) [av1; 8 worlds; one-sided 95 %]:

| contrast | slope difference | |
|---|---|---|
| policy proper (design − L) | −0.075 [−0.129, −0.020] | formally PASS (ε 0.009), **not credited** |
| law information (L − B) | +0.092 | |
| phase information (B − S) | +0.035 | |
| design − B | +0.017 [−0.039, +0.074] | |
| total (design − S) | **+0.053 [+0.024, +0.081]** | AU1's total +0.055 |

Levels:

| | design | L | B | S |
|---|---|---|---|---|
| h0 loss | 0.119 | 0.114 | 0.097 | 0.090 |
| h1 loss | 0.237 | 0.307 | 0.198 | 0.155 |

**Why it is not credited.** An oracle that knows more cannot lose to the design. L at h1 does lose (0.307 against 0.237): it addresses 28 times per 100 harsh steps, and keeps on 0.26 of them.

I tested lagged warm answers as the cause and refuted it: with constant bidding, warm events in his harsh phase are 0.0000 per step.

I then measured the law the oracles are given against the world itself (av1_orc.py; 8 copies × 1,200 steps, her table act drawn uniformly, per regime). It differs badly in his **warm** phase:

| table act (harmres, his warm phase) | warm, analytic | warm, measured |
|---|---|---|
| quiet | 0.05 | 0.16–0.17 |
| bid, protest, opening | 0.95 | 0.55–0.61 |
| guard | 0.05 | 0.15–0.17 |

In his harsh phase, harm agrees within about 0.02, except away (0.009 analytic against 0.037 measured in one rich world).

- The analytic law (AU1's, written for the AQ3Him interface) puts every answer on the address step.
- The library answers with a lag and misses 10 % of answers, so 40 % of an address's warmth lands later, on quiet or guard steps.
- An oracle told that addresses are answered 95 % of the time over-addresses. Its credit for his warm phase is a law the world does not have.
- B's phase inference is fed the same wrong law.

**Fix p4** (post-hoc): the oracles L, B and S get the measured law instead. Results: P2_P4

Even the measured law is the law under a uniformly random policy. With lags, no per-step law is policy-free, so "the oracle knows the law" has no exact meaning in this library. AU1's split carried the same mismatch, and its L − B half (+0.027) should be read with it.

### 5.5 The cycler against the tuned rule

The tuned rule is AU2's form: guard if L > L_thr, keep on with chance κ, bid if d > θ_s, else look or quiet. It was tuned on dev 9000–9003 to (κ 0.99, θ_s 0.3, L_thr 0.15).

[pass 1]
- design − rule, cycler: **−0.216 [−0.398, −0.035] PASS** (poor −0.205, rich −0.228, each inconclusive on 4 worlds).
- Addresses per 100 present steps in his warm phase: design 31.7, rule 59.9. Guard in his harsh phase: design 0.60, rule 0.91.
- She also beats the rule on harmbusy (−0.127), busyreal (−0.036) and harmres (−0.107), 0/8 worlds worse in each.
- AU1's poor-world cycler failure (a temperature tie at T 0.03) does not recur at T 1e-4.

[pass 2] P2_55

### 5.6 L27, reported both ways (decides nothing)

[pass 1, 4 worlds, L27 on − off]
- busyreal: keep −0.010, loss +0.0024 (4/4).
- breaker: keep +0.028, need-driven addresses +3.5 per 100 (4/4).
- silent: nil.

Small. The breaker's extra addressing under L27 is the only effect whose CI excludes 0. **Nothing is decided.**

### 5.7 Learned against fixed

- **w_I fitted (0.01) against w_I = b̂ (AU2's identification), pass 1, 4 worlds:** loss −0.003 (busyreal), −0.009 (parallel), −0.000 (silent); none excludes 0. B5 under b̂ is +0.025 against the design's +0.032 on the same worlds. Returns are zero in both.
- The habit: kind against last against uniform (§2).
- γ fitted against γ̂ from her body: not run as an arm. The fitted γ replaces γ̂.
- Body learner: b̂ 0.016–0.017; θ error median 0.0025; decay D̂ 25 (the prior; never moved).
- Learning curve, busyreal loss by quarter of life: 0.120, 0.069, 0.060, 0.047.

## 6. The switches (neutral row; nothing decided)

All lives ran the neutral row:
- ledger on (hostile.binds off);
- the q gate on;
- away's own relief not valued (letgo.operator neutral);
- soothing on;
- L27 off except in its own arm (§5.6).

bond.any, detach, protest.valued and own.time are untouched. **No operator switch was decided or argued for.**

## 7. Pass 2 at the post-hoc setting

P2_TABLE

## 8. The joins after AV1

- **One operator:** done. Table, tree, options, root and oracles share it, and the habit is its parameter.
- **One objective:** done in form. The fitted prices depart from S1's exchange rate b̂ (T 0.19 b̂, w_I 6 b̂ post-hoc): the instrumental value the planner cannot see beyond its depth-2 tree and its QMDP leaf.
- **One setting:** not shown under the prereg; shown post-hoc with γ on its edge.
- **One habit:** the kind habit closes J23's mechanism. What remains is guard-exposure identification (AU1's), which is AV2's belief-compressed leaf's job.
- **One model of him:** unchanged (AU1's). AV2 learns his rhythm.

## 9. Plain failures

1. The preregistered posterior is not stable across replicate sets (S1 and S0).
2. Its pooled MAP sits on two edges (T, w_I).
3. The post-hoc posterior is stable, but γ sits on its upper edge.
4. B5s misses its mean by 0.003.
5. B5b: she does not distinguish the breaker.
6. The never-needy twin: 0.07.
7. Returns dead and looks dead at the preregistered setting. E4 and E5 are vacuous; ALIVE and u1 fail.
8. E2 not shown (safe side).
9. H1: keep-on in his harsh phase does not fall with harm.
10. Habit (b): the repair does not reduce guarding, because the guarding is belief.
11. The three-way split cannot be scored: the analytic oracle law was wrong (fixed post-hoc twice, p3 and p4).
12. Guard exposure is still biased high (0.38–0.79 against truth 0.2–0.4), AU1's identification limit.
13. Decay D̂ never moves from its prior.
14. Compute: about 1.9 h, against the hour asked.
15. P2_FAILS

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| the QMDP leaf | **rule** (AT1's, via AU1) | — | yes: AV2's belief-compressed leaf |
| kind partition of acts | own value | quiet-to-him-present {quiet, guard, returns, looks}, bid, protest, away, play/keep | partly: kinds could be clustered by his responses (acts he cannot tell apart are one kind). Here the library's encoding is used |
| within-kind default uniform | own value | 1/n_avail | yes, but that is J23's lock; uniform is the repair |
| habit context | own value | (last kind, d > θ̂) | yes: a finer body grid chosen by evidence |
| habit prior | own value | Dirichlet(1) | yes: from the pre-life's habits |
| grid supports | own value | T 1e-4–0.03 (6), γ 0.95–0.995 (6), w_I 0.01–0.5 (5) | γ and T support from the brief; w_I's range is mine; γ's edge is hit |
| surrogate form | own value | full quadratic in (log T, γ, log w_I) | yes: a GP over the grid |
| residual variance model | own value | per kind (post-hoc) | yes: a hierarchical scale |
| lives per set and cells per life | own value | 16 × 5 (LHS) | — (the brief's minimum) |
| score's exchange rate | own value | b̂ (her own Laplace scale) | it is learned; using it as the rate is the choice |
| body-learner priors for keep, return or look and switch effort | own value | AU2's | from the pre-life |
| oracle law (p4) | own value | measured under a uniform policy | — (an audit, not her mind) |
| inherited | inherited | AU1's (members, grid, κ_p, lag 30, EB settings), AU2's (option horizon 200, MI, D prior, u and g priors), AT1's (table grid, tree depth 2, refresh 150) | as in CAU1 |
| learned | — | his emissions, phase lengths, κ_p, member posteriors, exposures, hurt law, relief, fatigue law, θ̂, b̂, habit counts, u, g; **and, once per population, T, γ, w_I** | — |

- Removed from AU1 and AU2: T 0.03 fixed, γ̂ as the planner's discount, w_I = b̂, the last-act habit.
- **Count: rules 1, own values 11, failed checks 17** (§9's fourteen, plus the γ edge, the S0 instability and the vacuous E4/E5 counted separately).

## 11. Post-hoc changes, all listed

**Before the prereg hash (05:18:15Z), on dev seeds only:**
- p0. One edit to av1_mind before its hash: w_I may be 'bhat' (for the BHAT arm).
- p1. The rule grid was extended once: θ_s had its best at the grid edge 0.2; it now runs to 0.7, best 0.3.

**After the prereg hash:**
- p2. **The per-kind residual variance posterior** (diag_fit.py, diag_fit2.py; hashes 05:48:06Z), and a **second pass at its MAP (0.003, 0.995, 0.1)** on 4 of the 8 test worlds (run_test2.py, 124 lives, without L27 and BHAT). Every pass-2 figure is post-hoc.
- p3. **Oracle law fix 1** (av1_sim.true_model6): the room library's unprompted act also fires on an unanswered address step. Harm per address in his harsh phase is 0.234, not 0.15. The pass-1 oracles were rerun (run_orc.py, 48 lives), and pass 2 was killed and restarted with the fix (06:28:50Z).
- p4. **Oracle law fix 2** (av1_orc.py, run_orc2.py; 06:37:19Z): the oracles' law is measured in the world (the analytic law misses lagged and missed answers in his warm phase). The pass-1 oracles were rerun.
- p5. ana.py was written after pass 1 finished, from the prereg's margins. ana2.py adapts it to pass 2 (4 worlds, n − 1 = 3).
- Diagnostics: the world-only check of warm events in his harsh phase (refuted the lag hypothesis), and the analytic-versus-measured law table (§5.4).
- The mind was not changed after its hash. The world was not changed after its hash.

## 12. Interface: to AV2 (who learns his rhythm)

| slot | AV1 |
|---|---|
| model of him | AU1's, unchanged; AV2 replaces it |
| value | one operator V = −T log Σ W exp(−Q/T), parameter `cfg['habit']` ∈ {kind, last, unif}; the same in `solve`, `tree`, options, root and oracles |
| habit | `Mind.hk[last kind, needy, kind]`; `table_w()` gives W per needy flag for the table; `pi0_root(J, d)` for the root |
| objective | c − w_I·info + T·KL in loss units; `stats()` returns S1 (nats) and S0 |
| setting | T, γ, w_I in `cfg`. The posterior in out/fit.pkl (prereg) and out/fit_hetero.pkl (per-kind variance) |

**What AV2 needs from AV1:**
- One setting for its gates: (T 0.003, γ 0.995, w_I 0.1) is the best this round has. It is post-hoc and on γ's edge. AV2's leaf changes what γ and w_I buy, so the posterior should be **refitted** on AV2's mind (fit.py takes any mind with `cfg`), with γ's grid extended past 0.995.
- **The oracles' law.** AU1's analytic `true_model` is wrong for the library v2 in his warm phase. AV2's model-class gap and policy-proper gates need a measured law (av1_orc.py) or, better, oracles defined by what she could learn from unlimited lives of the same man.
- At T = 1e-4 the habit is inert. Any gate AV2 scores on the habit must use T ≥ 0.003.

**What AV1 takes from AV2:**
- A belief-compressed leaf would let the planner value guard-step information. That is the remaining cause of §2's excess guarding.

**No term conflicts.** AV2 changes his model; AV1 changes the operator, the habit and the prices.

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** She now acts from one kind of thing: what she expects to lose, in her own units, plus how far an act is from what she usually does in that state of herself, minus what the act would teach her.

"What she usually does" is now about how she shows herself to him (present and quiet, asking, protesting, gone, making), not which of her own inner stances she took. She has no habit of guarding, only a habit of being quietly there. Need has its own habits: when she is needy, asking is familiar; when she is sated, it is not.

**What she now has:**
- "when I need him, I ask; when I don't, I don't think of it" (habit by body state);
- "I keep making with him, but not while he is harsh" (H1w; harm inside the option);
- "he does not answer, so I stop asking" (the vigil, 8/8; the cycler beaten);
- "I tend what we make together, and finish more than he breaks" (B5f).

**What she cannot express:**
- "I made this for its own sake" (the twin: 0.07);
- "I come back to what we made" (no returns at the preregistered setting);
- "this man breaks things" (B5b);
- "he is harmless when harsh" (guard 0.87 at h = 0: guard-step information unvalued);
- "my guard keeps out more than I think";
- "he answers late" (his model has no lag, and neither had the oracles' law);
- any one setting of patience and curiosity that holds across lives without a per-kind spread.

**Principles 3 and 6.**
- Every pull fades at d ≤ θ̂.
- The habit is over what he sees, not over his expressions as targets.
- KL and information are priced in the one objective, and nothing overrides the one softmax.
- Principle 3 remains AP2's.

**Cost.**
- Table and tree as AU1. The operator adds one log-sum-exp with weights; the habit is 50 counts.
- Toy timing: about 43 s per life under load 4 (AU1 15 s at load 2; AU2's options and the 13-act root account for the rest). That is about 35 ms per decision, still inside the M1 at 5 Hz.
- **Compute used:**

  | run | time |
  |---|---|
  | fit (160 lives) | 1,721 s |
  | pass 1 (272 lives) | 2,444 s |
  | oracle reruns | 343 s + P2_ORC2 |
  | pass 2 (124 lives) | P2_T2 |

  **About 1.9 h, over the hour asked**, mostly because the preregistered setting was unstable and a second pass was needed.
