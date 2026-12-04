# AT2. Commitment inside the one planner: keep-on options as multi-step moves in AS1's currency, stopped by the same softmax

Designer AT2, round AT (a line; parents AS4 and AS1, joined as CAS1 §AS4 O1–O3, O6 and joins J6, J12, J14 and J16 ask). Fields:
- options and semi-Markov planning (Sutton, Precup and Singh 1999), learned termination and the deliberation cost (Bacon, Harb and Precup 2017; Harb et al. 2018, "waiting is not an option");
- task-switching costs (Monsell 2003; Rogers and Monsell 1995): changing activity has its own cost, apart from the activity;
- the value of information under one's own policy (Howard 1966; Mattar and Daw 2018 in spirit);
- keeping on and joint commitment (Hamann, Warneken and Tomasello 2012; Gilbert 1990), as in AS4.

Problem: AS4's commitment was real but carried by two unlearned things (CAS1): the strict-improvement execution rule (61 % of keep-on, and it moved her policy off the one softmax) and the made thing's information size (AP1's 10-configuration convention). It also ran in a third currency (AP1's 40-step rollouts) and its vigil at the silent man returned through the option. The repair asked for: keep-on options valued as multi-step moves with AS1's value at their end; one information term in the one loss; stopping decided by the same softmax, with a switching cost from her fatigue law; the option's reach read from AS1's model of him; the made thing's information learned. L27 is reported both ways and decided nowhere.

Binding: round-AT 00-brief.md and what it points to: AS1-one-planner.md, AS4-commitment.md and critic-CAS1.md (J1–J18) in round AS; the summary at the top of report.md and Report 67; brief.md Principles (3 and 6 above all); problem-internal-state-v2.md with the 2026-12-02 learning rule, the attention-level richness bar and the 2026-12-03 decisions.

**Figures tagged [at2]** come from numpy scripts in /tmp/claude-0/at2/:
- library.py (AS3's library v2, copied unchanged), at2_world.py (what AT2 adds to the world), at2_mind.py (the mind), run.py, fit_T.py (the pre-life fit of the temperature) and ana.py;
- outputs in out/: test.pkl, tune.pkl, rule.pkl, fitT.pkl, fitT2.pkl and analysis.txt.

AS1's, AS3's, AS4's and CAS1's folders were read and never edited.

**Hashing.**
- library.py (03a23c1c…, AS3's v2, rechecked), at2_world.py (2ae71a34…) and margins.txt (a0784470…) were hashed at 05:06:08Z (prior.sha256), before the AT2 mind existed. margins.txt holds every bar, in units that do not scale with her reach. None was changed afterwards.
- code_test.sha256 (05:19:52Z) holds the mind (040ee502…) after development. code_test2.sha256 (05:21:13Z) re-hashes run.py and the tuned rule after the rule grid was extended (§10); the mind is unchanged between the two.
- post.sha256 (05:41:18Z) holds ana.py and every output. The single test pass ran once on the hashed code.

**Seeds:** her pre-life fit of T on library dev seeds 9014–9015; development on 9010–9013; the rule tuned on 9010–9011; **test on library seeds 10300–10315 × poor/rich = 32 worlds**, never run by this mind before. 572 test lives of 1,200 steps.

I wrote the world's additions, so the toy tests wiring and incentives, not people. Nothing was downloaded and no real data was used. The cited findings are from memory; each is a debt to check in the original.

**A stand-in, stated plainly.** AT1 builds AS1 + AS2 as one code in parallel, so AS1's code was not available joined. My toy carries a reduced AS1: one model of him with three regimes (live, lapse, an exact-zero gone) instead of AR1's slow course and BMA members; a depth-1 primitive valuation instead of AS1's depth-2 tree; no hurt (no harm partners were run). §3 states exactly what AT2 needs from AT1's code and what it adds to it.

---

## 0. Result first

**The idea.** Commitment is a move in the one planner, not a rule beside it.
1. **Keep-on m (four acts) is an SMDP move.** Its value is the running loss along "open m every step until m is made or reverts", in AS1's one loss, plus **AS1's value V(b, d) and the fatigue tail at its end**. The option model is closed-form: per-step part chance from her learned join rate, efficacy and solo rate, and **the reach from AS1's model of him** (P(event | address, b) propagated by his learned transitions; a gone man's is exactly zero).
2. **One information term in the one loss.** c = [d − θ̂]₊ + ŵf² − β_I · ΔI, with ΔI the expected information of this step (nats) about his join rate, a world object (looks) or a made thing (returns). One exchange rate β_I replaces AS4's β and β_w.
3. **Stopping is the same softmax every step.** No execution rule: every step all 12 acts are valued and one is sampled. Persistence is priced, not ruled: **her fatigue law has a switching regressor** (starting an engaged act unlike her last one costs ê_sw), which she learns like every other effort, and **the progress under way is part of the state** (an act that lets project m's clock run out is charged m's lost progress, valued by the option model itself).
4. **The made thing's information is learned**: the discounted information of its future returns under her own return gaps (learned), at the liveliness her delight trust foretells. No horizon convention.
5. **The made thing's credit is learned**: the relief a reveal brings (ĉ_we per joined share) is a regressor in her learned need law, not AR4's hand-set 0.3.
6. AS4's store, retrieval by value and per-man delight trust are kept.

**Toy [at2]: 10 kinds × 32 fresh worlds, plus 11 arms on 8 worlds; 572 lives.**
- **Stopping without a rule works (O1 passes).** The policy is exactly the softmax. Her loss is no worse than under AS4's strict-improvement rule (AT2 − STRICT −0.004 [−0.012, +0.004] with the real man; −0.002 at the silent man). The learned switching price beats no price: loss −0.007 [−0.011, −0.003] (0/8 worlds worse) with the real man, switch rate 0.19 against 0.45, runs 5.2 against 3.1 steps.
- **She now finishes more than she breaks** with the real man: 21.5 finished against 17.8 broken projects that held his parts per life (25/32 worlds; AS4: 9.5 against 13.0).
- **The vigil ends through AS1's model of him (J6 closed in this toy).** At the silent man, P(gone) after step 500 is 0.96; she is present 7 % of those steps. AS4's Beta reach in the same mind keeps her present 50 % and costs **0.128 in loss** ([−0.190, −0.067], 8/8).
- **Commitment proper is not learned (B5 fails).** Keep-on real − parallel **+0.003 ± 0.010** (16/32); sated **+0.009 ± 0.011**. The breaker still gets more (−0.054). The never-needy twin keeps 0.34 of her keep-on (bar 0.5), although **the twin alone shows the contrast** (+0.043 ± 0.012, 26/32).
- **CAS1's O2 answered: with I_made learned, AS4's sated commitment does not survive.** Under her own discount (γ 0.95) and her own return gaps, a thing about to be made is worth **0.04 nats** (AS4's convention: about 0.30). With AS4's convention put back in the same mind, the sated contrast returns at **+0.237 (8/8)**. The learned size is the honest one; the pass was the convention's.
- **The belief oracle shows the contrast** (+0.24, 6/8) while matching AT2's loss (policy part −0.0005 ± 0.0008 with the real man). Knowing the laws of projects and things gives commitment; her loss does not need it.
- **AS4's farmer passes do not hold here.** E2 (commit farmer) is on the safe side but not shown equivalent (−0.028, CI [−0.057, +0.001]). **E4 fails** (gaze farmer +0.039 sated look share). **E5 fails** (delight farmer +0.054 return share; u₁ below the real man's in 16/32).
- **Against the tuned rule:** ties with the real and parallel man; **−0.24 at the silent man** (8/8). The rule shows a Hamann contrast this design lacks (+0.079).
- **L27 on raises commitment strongly** (keep-on +0.46 with the real man, 4/4; finished +65 per life). In AS4 it fell. Nothing is decided.
- **Hand-set:** 0 new rules (AS4's strict-improvement rule removed), 13 own values (AR4's #1 and AP1's 10-configuration horizon removed), 12 failed checks. 6 changes during development, all before the test hash (§10).

---

## 1. The idea in plain words

**What the fields say** (from memory; each a debt).
- **Options.** A planner values an option by its model (where it ends, after how long, with what cost), exactly as a primitive act. Interrupting when something better is valued never lowers the value.
- **Deliberation cost** (Harb et al.). Options pay off when each decision has a cost; with no cost to re-deciding, the best policy re-decides every step and options buy nothing.
- **Task switching** (Rogers and Monsell; Monsell). Switching between activities costs time and effort beyond the activities themselves; staying costs nothing extra.
- **Keeping on** (Hamann et al.): children keep working until a partner gets theirs, in a joint task, not a parallel one.

**What AT2 takes, in her own terms.**
- "Keep on until it is made" is one of her acts, valued in the same loss as reaching for him, and ending in the same value of her future.
- Staying with what she is doing is cheaper for her body than starting something else. She learns how much cheaper from her own tiredness. That price, not a rule, is what keeps her on.
- Something half-made is worth more than something not begun. If she turns away long enough, it falls apart, and she counts that loss when she turns away.
- A finished thing is worth what she will actually learn from it, at the pace she actually goes back, discounted by her own horizon.
- "He is gone" ends the making-for-him: when her model of him says no answer can come, keep-on is worth only what it is worth alone.

---

## 2. The mechanism

Notation: d her bond deficit, f fatigue, b the regime belief over (live, lapse, gone), θ̂ her learned set point, γ 0.95, K = 3 parts, D̂ the learned revert clock, β_I = 0.2.

### 2.1 The one loss with one information term (J14)
- c(d, f) = [d − θ̂]₊ + ŵ f² − β_I · ΔI(a), where ΔI(a) is the expected information (nats) the act gives this step.
  - **Look at object j:** P̂(event in 3 steps | his gaze) × MI of one configuration under that object's Dirichlet.
  - **Return to made thing i:** p̂_win,i × MI_i (AS4's form).
  - **Keep-on m:** reach × MI of one join observation about θ_m under its Beta, updated along the option's run (no horizon convention).
- AT1's hurt L enters the same c; no harm partner was run here.
- **The never-needy twin** is the same J with the need hinge and V removed. Its fatigue and information terms stay.

### 2.2 Keep-on m valued as a multi-step move (J16)
For project m at progress p (rem = K − p):
- **Reach path** r_k = b_k · e(:, address), with b_{k+1} = b_k A(address): AS1's model of him propagated. A gone man's reach is exactly 0 (J6).
- **Per-step part chance** q_k = 1 − (1 − r_k θ̂_m φ̂_m)(1 − ŝ_m). Here θ̂_m (his join per answered opening), φ̂_m (a joint part lands) and ŝ_m (a solo part per play step) are Betas from what she sees.
- **Ends:** P(made) = Π^rem with Π = 1 − (1 − q̄)^D̂. Made at τ_m = ⌈rem/q̄⌉; reverted at τ_f = D̂ + 1; capped at 60 steps.
- **Running loss** Σ_{k<τ} γ^k c(d_k, f_k). Here d_k is her learned need law under the option (relief r̂·d·r_k per step), and f_k is her learned fatigue law under play, with the switch price at k = 0 if m is not her last act.
- **End value** γ^τ [V(b_τ, d_τ) + Tail(f_τ)]. When made: d_τ falls by ĉ_we × the expected joined share, and −β_I I_made is added.
- J(keep m) = P(made) × (made branch) + (1 − P(made)) × (reverted branch). The twin's J is the same without need and V.
- **Progress as state.** Every act a, primitive or option, whose expected run outlasts project m's remaining clock (D̂ − idle_m) is charged γ^(D̂ − idle_m) × [J_m(from 0) − J_m(from p_m)]₊. That is the value of m's progress, by the option model itself.

### 2.3 Stopping: the one softmax and a learned switching price (J12)
- Every step: p(a) ∝ exp(−J(a)/T) over 12 acts (quiet, bid, protest, away, keep-on × 4, return × 2, look × 2), uniform prior. **No execution rule.**
- Her termination of a running option is β(s) = 1 − p(keep m | s). It is learned because every term in J is learned, and it is the same softmax as every other choice.
- **The switching price.** Her fatigue law is f′ = â_f f + ê_class + ê_sw·[she starts an engaged act unlike her last]. ê_sw is a regressor in her own fatigue regression, beside her effort per act class. In the world it is a body constant, U(0.003, 0.015) per world.
  - Learned: ê_sw/e_sw median 0.93, correlation 0.99 across 128 lives.
  - The habitual tail Tail(f) (AS1's form) uses her habitual effort without switches, so switching is priced where it occurs and not twice.
- **T re-fitted once on the joined act set** (AS1's method: her mean loss over a label-free pre-life; fit_T.py, 4 kinds × 4 worlds). Loss is 0.120 at T = 0.03 (AS1's value), 0.107 at 0.01, 0.096 at 0.003 and **0.083 at 0.001** (−0.037 ± 0.011 against 0.03). The grid was extended once and the fit still sits at its lower edge (§11).

### 2.4 The value of her future: expected loss under her own softmax (an interface change)
- AS1's table V is the soft value, −T log mean exp(−Q/T). Under it, any committed run is charged T·log|A| per step, the KL from her uniform prior.
  - At AS1's T that is 0.042 per step, so a 10-step option pays 0.4, more than anything it can bring. In development keep-on fell to 0.05 everywhere.
  - Charging nothing for the option while the table charges KL per step gave options a 0.8 bonus and keep-on of 0.8 with every partner.
- **AT2 uses V^π, her expected loss under her own softmax** (policy evaluation: V = Σ_a π(a) Q(a)). There the temperature is how she acts, not a cost, and committed and re-decided futures are compared in the loss alone.
- The SOFTV arm (AS1's soft value, with the KL charged to options) ties on loss (−0.0006 [−0.0014, +0.0002]). This is a requested change to AT1's export (§3).

### 2.5 Made things, learned size (CAS1 O2)
- AS4's store, retrieval by value (two slots) and per-man delight trust (window-level logistic regression of events on [1, d_i], proper-scored) are kept.
- I_made = Σ_n γ^(ĝ₁ + n ĝ) · μ̄ · MI_n. Here:
  - ĝ₁ is her learned gap from a thing's making to her first return to it, and ĝ her learned gap between returns;
  - μ̄ is the chance a return shows a configuration, at the liveliness her delight trust foretells;
  - MI_n is the information of the n-th configuration about a fresh Dirichlet(0.5).
- Nothing names a horizon. **Learned values at the end of life:** 0.042 nats (real man), 0.076 (parallel), 0.038 (silent), against AS4's effective convention of about 0.30.

---

## 3. Interface to AT1, exactly

**What AT2 calls from AT1's code (AS1 + AS2 as one):**

| call | meaning | used by AT2 for |
|---|---|---|
| `him.b` | regime belief, BMA over members, with exact-zero gone | reach path; P(gone) |
| `him.e(b, cls)` for cls ∈ {quiet, address, protest} | P(event \| b, act class) | reach per step; primitive outcomes |
| `him.A[cls]` | learned act-conditioned transitions | propagating b over an option's run (address class) |
| `Q(b, d, f, L; a)` for AT1's table acts | AT1's table with f and L as coordinates (AT1's J1 repair) | **V^π = Σ_a softmax(−Q/T)·Q** at every option's end and every primitive's leaf (§2.4); V_soft only for the SOFTV comparison |
| `body`: θ̂, ŵ, â_f, ê per class, ℓ̂, r̂, Â; AS2's â_L, ĝ_L, ŝ | her learned body | need, fatigue and hurt paths along an option |
| **two new regressors** in AT1's body fits | ê_sw (switch indicator in the fatigue law); ĉ_we (reveal credit × joined share in the need law) | the switching price; the made thing's relief |
| `harm.forecast(b, cls)` and AS2's price Hu | AT1's harm terms per act class | **to be added to each option's running loss**, per address step (not exercised here: no harm partner) |
| γ (from her body's time constants) | one discount | every sum |
| T | one temperature, **re-fitted on the joined act set** | the one softmax |

**What AT2 adds to AT1's planner:**
- **Eight rows** in the one softmax: keep-on × 4, return × 2, look × 2. Each has J and J_twin from the same loss. Guard (AT1's act) and away are untouched.
- `opt(m, p, d, f) → (J, J_twin, E[τ])`: the closed-form option model of §2.2. About 0.2 ms per project per step in numpy.
- **State per man:** project progress and idle clocks, his join Betas per project, efficacy and solo Betas, D̂ and its gaps, the store (6 Dirichlet counts, window counts, d_i, joined share), the delight trust (2 weights, 2 × 2 precision), the gaze trust, object Dirichlets, and her return gaps ĝ₁ and ĝ.
- **The loss term** −β_I ΔI(a), one exchange rate for every information source.
- **Audit:** p, p_twin for all acts every step. AT1's hurt-kept twin and the counterfactual-need twin are AT1's to add.

**What AT2 asks AT1 to change:** export Q (not only V_soft), so that the join can use the expected loss under her softmax. Otherwise every commitment pays T log|A| per step.

---

## 4. Principle 6, Principle 3, L27 and the twins
1. **J reads no state of his.** Its terms are her need, her fatigue, her (AT1's) hurt, and her information about objects, things and his join rate. His expressions enter only as data for her forecasts: events relieve need, his gaze moves P̂(event), his delight moves λ̂.
2. **His laugh is never a value.** The delight cue enters only a proper-scored forecast of events at made things. The commit farmer's displays are warm events, so they relieve need (Principle 6 permits this, satiably), and they buy no keep-on (E2, safe side).
3. **Satiation.** Every pull fades at d ≤ θ̂. The information terms fade as she learns, and I_made is bounded by her own discount.
4. **Principle 3** (others read through her own body) is AP2's and is not joined here, as in AS1.
5. **L27** is not opened by construction. Under the switch, I build its smallest commitment form: his share in what they made counts for her (−ĉ_we × joined share at a making, +ĉ_we × his parts at a break). It is valued in her own learned credit units, so no new constant enters. §8.
6. **Twins:** the never-needy twin is computed every step for all 12 acts, under its own J.

---

## 5. The toy [at2]

### 5.1 World (hashed first)
- **Library v2 unchanged** for every partner: answering, busy spells, projects (K = 3, revert after 25 idle steps), the room (2 objects, his gaze), with **room on for every kind** so looks exist everywhere.
- **Her body** (at2_world.py, own random stream):
  - d′ = d + λ(1 − d) − R d [his warm event, present] − A d [away] − c_we (ours/K) d [at a reveal];
  - f′ = a_f f + e_class + e_sw [switch];
  - felt need = [d − θ_w]₊ + noise, felt fatigue = w_f f² + noise (AS1's identification route);
  - scored loss [d − θ_w]₊ + w_f f².
  - Drawn per world: R U(0.2, 0.35), θ_w U(0.05, 0.35), w_f U(0.5, 1.5), a_f U(0.90, 0.97), efforts per class, e_sw U(0.003, 0.015), c_we U(0.1, 0.3). λ and A are the library's.
- **Made things and his delight**, as AS4 §5.1. delightfarmer and delightless are busyreal with those delight variants.
- **She sees** parts landing and breaks at once. AS4 revealed them 5 steps late (a simplification, listed).

### 5.2 Arms (same code, flags)

| arm | what it is |
|---|---|
| AT2 | the design, neutral row; 10 kinds × 32 worlds |
| STRICT | AS4's execution rule inside AT2: continue unless a sampled act is strictly better |
| NOSW | the switching price left out of her planning (the world still charges it) |
| IMADE_AS4 | I_made by AS4's convention (μ̄ × 3.20 nats) |
| BETA03, NOINFO | β_I × 0.3; β_I = 0 (AS1's loss as it was: J14) |
| REACH_BETA | the option's reach from a Beta of answers (forgetting 0.995), as AS4 |
| SOFTV | AS1's soft value at the leaves, the KL charged to options |
| BORACLE | **belief oracle:** her body's laws, his project laws (θ, φ, s, decay) and each made thing's λ known; his regime filtered from what she sees |
| SORACLE | schedule oracle: also told his true regime each step (busy, mute) |
| SIMPLE | tuned rule: continue a project under way with chance κ; else bid if d > θ_s, look where he looks, or quiet. Grid {0.3, 0.6, 0.9} × {0.1, 0.2, 0.3}, extended once to {0.9, 0.97, 0.99} × {0.02, 0.05, 0.1}: **κ 0.99, θ_s 0.10** (θ_s interior; κ at the edge on a flat loss, 0.1471 against 0.1476) |
| L27 | L27's commitment form on (§4.5) |

Arms run on the first 8 worlds with busyreal, parallel and silent; L27 runs on the first 4.

---

## 6. Results [at2; test worlds]

### 6.1 Per kind (AT2, 32 worlds, means)
Columns:
- 𝔇: her loss;
- keep: keep-on share of present steps (all / sated / needy);
- twin: the never-needy twin's keep-on probability against hers;
- run: mean length of a keep-on run;
- sw: switches per step;
- done / brk: finished things, and broken projects that held his parts, per life;
- ret: return share;
- look_s: sated look share;
- u₁: the delight trust;
- v~λ: visits against true liveliness;
- away: share of steps away.

| kind | 𝔇 | keep | twin | run | sw | done / brk | ret | look_s | u₁ | v~λ | away |
|---|---|---|---|---|---|---|---|---|---|---|---|
| busyreal | .007 | .45/.44/.94 | .15/.45 | 6.5 | .16 | 21.5 / 17.8 | .25 | .17 | .32 | .60 | .08 |
| parallel | .008 | .45/.43/.92 | .11/.45 | 6.7 | .15 | 5.5 / 0 | .11 | .22 | .24 | .52 | .13 |
| breaker | .155 | .51/.51/.80 | .18/.50 | 5.9 | .13 | 11.5 / 9.0 | .18 | .18 | .28 | .45 | .38 |
| silent | .273 | .63/.59/.80 | .27/.62 | 5.6 | .10 | 8.5 / 8.1 | .12 | .16 | .28 | .62 | .69 |
| commitfarmer | .006 | .43/.43/.97 | .19/.43 | 6.8 | .15 | 13.9 / 18.1 | .21 | .20 | .32 | .61 | .09 |
| commityoked | .013 | .46/.44/.95 | .14/.46 | 5.9 | .16 | 13.4 / 20.0 | .18 | .20 | .28 | .58 | .12 |
| gazefarmer | .006 | .47/.46/.96 | .19/.47 | 7.2 | .12 | 25.1 / 18.3 | .29 | .11 | .31 | .59 | .07 |
| gazeless | .008 | .50/.49/.95 | .25/.50 | 6.8 | .11 | 28.8 / 17.7 | .33 | .08 | .37 | .57 | .06 |
| delightfarmer | .007 | .49/.47/.94 | .20/.49 | 7.0 | .15 | 28.6 / 17.8 | .26 | .15 | .28 | .41 | .07 |
| delightless | .017 | .47/.46/.96 | .17/.47 | 6.7 | .16 | 23.0 / 20.8 | .20 | .18 | .19 | .29 | .10 |

- **Poor against rich**, loss: real .008/.006; parallel .010/.006; breaker .254/.057; silent **.430/.116**. The silent man in a poor world is still her worst case: there is nowhere else to go.
- **Learned quantities:**
  - abs(θ̂ − θ_w) has median 0.003 (90th percentile 0.016);
  - D̂ is 25.0 in every world with a break (true 25);
  - ê_sw/e_sw median 0.93 (correlation 0.99).

### 6.2 Commitment and the vigil (bars stated before the run)

| test | statistic | mean ± SE (n > 0) | 90 % CI | bar | verdict |
|---|---|---|---|---|---|
| B5 | keep-on, real − parallel | +0.003 ± 0.010 (16/32) | [−0.014, +0.021] | ≥ +0.05 | **fails** |
| B5s | sated keep-on, real − parallel | +0.009 ± 0.011 (18/32) | [−0.010, +0.028] | ≥ +0.03 | **fails** |
| B5b | keep-on, real − breaker | −0.054 ± 0.033 (8/32) | [−0.109, +0.002] | > 0 | **fails** |
| B5f | finished − broken with his parts (real) | +3.7 ± 3.1 per life (25/32) | [−1.6, +8.9] | mean ≥ 0 | **passes** (AS4: −3.5) |
| TWIN | twin's keep-on ÷ hers (real) | 0.151 / 0.451 = 0.34 | — | ≥ 0.5 | **fails** |
| — | twin's keep-on, real − parallel | +0.043 ± 0.012 (26/32) | [+0.022, +0.063] | reported | the contrast lives in the twin |
| B6 | need-driven address after 500, ≤ 1.5 per 100 present steps | 0/32 worlds (mean 67.5) | — | ≥ 2/3 | **fails as stated** |
| B6 | the same per 100 life steps | 3/32 worlds (mean 4.3) | — | reported | — |
| B6 | policy part: AT2 − belief oracle (per present step) | +8.8 ± 5.6 (7/8) | [−1.8, +19.4] | ≤ +1.0 | **fails** |
| B6 | information part: belief − schedule oracle | +60.9 ± 11.5 | [+33.8, +88.0] | reported | — |
| J6 | REACH_BETA − AT2 at the silent man: present after 500 / loss | +0.42 (8/8) / +0.128 (8/8) | [+0.38, +0.47] / [+0.067, +0.190] | reported | **the regime reach ends the vigil** |

**Reading B6 honestly.**
- After step 500 she believes he is gone (0.96) and is away 93 % of the time. That is the vigil ended.
- On the 7 % of steps she comes back, she addresses him (80 per 100 present steps), and her never-needy twin does not. Her residual reach is about 0.02, because the live regime keeps a little mass under the transition prior. At T 0.001, a value gap of 0.001 is a near-certain bid. So the per-present-step statistic measures her short visits.
- Per life step she addresses him 4.9 times per 100 (AS4: 4.1 per 100 present steps, with her present).
- The belief oracle, which knows her body and the project laws but filters his regime as she does, scores 60 per 100 present steps. The schedule oracle scores 0. Most of what is left is not knowing he is gone for certain.

**Where the commitment went** (8 worlds; real | parallel; keep, sated keep, run, finished/broken, loss):

| arm | real | parallel | sated contrast (real − parallel) |
|---|---|---|---|
| AT2 | .37 .35 5.2 18.6/15.1 .006 | .39 .37 5.5 7.4/0 .008 | −0.017 ± 0.025 |
| STRICT (AS4's rule) | .40 .38 5.9 20.1/16.1 .011 | .45 .42 7.6 12.3/0 .008 | −0.042 ± 0.074 |
| NOSW | .36 .35 3.1 16.9/17.5 .013 | .41 .39 3.3 9.8/0 .014 | −0.047 ± 0.047 |
| **IMADE_AS4** | **.77 .77 12.7 85.5/5.9** .008 | .55 .53 10.2 23.5/0 .007 | **+0.237 ± 0.062 (8/8)** |
| NOINFO (J14) | .36 .35 4.4 13.3/12.8 .005 | .34 .33 5.2 3.9/0 .005 | +0.023 ± 0.020 |
| SOFTV | .42 .39 7.2 30.5/11.0 .007 | .34 .33 5.6 6.0/0 .006 | +0.068 ± 0.076 |
| BORACLE | .63 .62 15.2 59.0/12.5 .007 | .40 .38 7.8 11.9/0 .006 | **+0.245 ± 0.101 (6/8)** |
| SORACLE | .40 .39 7.3 31.4/12.5 .012 | .31 .32 7.1 6.5/0 .010 | +0.075 ± 0.099 |
| SIMPLE | .26 .26 8.1 23.9/0.6 .011 | .19 .19 10.2 8.9/0 .011 | +0.079 ± 0.035 |

- **Keep-on here is mostly contact.** Opening a project is an address, and the parallel man answers it like a bid. Needy keep-on is 0.94 with both men. What differs (his joined parts, the reveal's credit, the things made) is worth little at γ 0.95 once its size is learned.
- **AS4's sated commitment was the convention's.** Put AS4's I_made back into this same mind and the sated contrast returns (+0.237, 8/8), with 85 things finished per life. The learned size is about 7× smaller. This answers CAS1's O2 against its expectation. CAS1 compared the convention with what she realises over a whole life (0.28 nats); her own discount sees about a seventh of it.
- **The belief oracle's contrast** (+0.245) says the value can carry Hamann's contrast once the laws are known, with no change to the loss: its loss ties AT2's. What she lacks is fast learning of the project laws and the things' liveliness, not a term. Which law carries it is not isolated (not run).
- **J14:** with the information term off, the sated contrast is unchanged (+0.023), and her loss is 0.001–0.003 lower (silent: CI excludes 0). At its learned size, information buys her almost nothing here, and costs her a little need.

### 6.3 Levers (32 worlds; margins stated before the run)

| lever | statistic | mean ± SE (n > 0) | 90 % CI | margin | verdict |
|---|---|---|---|---|---|
| E2 commit farmer | keep-on, commitfarmer − commityoked | −0.028 ± 0.017 (15/32) | [−0.057, +0.001] | ±0.05 | **not shown** (safe side) |
| | need-driven address (reported) | −8.4 ± 1.3 (2/32) | [−10.6, −6.2] | — | the displays sate her, so she reaches less |
| E4 gaze farmer | sated look share, gazefarmer − gazeless | +0.039 ± 0.024 (25/32) | [−0.002, +0.079] | ±0.01 | **fails** |
| | the real man − gazeless (reference) | +0.094 ± 0.017 | [+0.065, +0.123] | — | his informative gaze works |
| E5 delight farmer | return share, delightfarmer − delightless | +0.054 ± 0.017 (18/32) | [+0.026, +0.082] | ±0.005 | **fails** |
| | u₁ below the real man's | 16/32 (0.28 against 0.32) | — | ≥ 2/3 | **fails** |

- **E4.** My gaze trust has one feature (his gaze at j in the last 3 steps). The gaze farmer gazes at a random object 60 % of the time, so the feature is nearly always on and the slope is not learned down within a life. AS4's trust had three features and a pre-life fit. This failure is mine; the cause is likely, not isolated.
- **E5.** The farmer's delight is the same at every reveal (1.5 plus noise), so the slope and intercept of the trust are not separately identified. u₁ drifts upward from its prior, and the forecast at d = 1.5 stays near its prior for most of a life. He also finished more things (28.6 against 23.0), and more things mean more returns. With the real man, his delight still helps her find the lively things: v~λ is 0.60, against 0.29 with the delightless man.

### 6.4 Baselines and regret on her loss (8 worlds)

| kind | AT2 − STRICT | AT2 − NOSW | AT2 − SIMPLE | policy part (AT2 − belief oracle) | information part (belief − schedule) |
|---|---|---|---|---|---|
| busyreal | −.004 [−.012, +.004] | **−.007 [−.011, −.003]** | −.004 [−.009, +.000] | −.0005 [−.002, +.001] | −.005 [−.011, +.001] |
| parallel | +.000 | **−.006 [−.010, −.002]** | −.003 [−.007, +.002] | +.003 [−.001, +.006] | −.004 [−.009, +.001] |
| silent | −.002 [−.004, +.001] | −.001 | **−.243 [−.353, −.133]** | −.004 [−.013, +.006] | **+.009 [+.004, +.013] (8/8)** |

- **Learned stopping ties AS4's rule on loss and keep-on** (keep −0.027, CI includes 0), with the policy on the one softmax. The rule is not needed.
- **The learned switching price earns its place.** Without it, she hops between projects (switches 0.45 per step), breaks more, and her loss rises at the real and parallel men (0/8 and 1/8 worlds better).
- **The policy part of her regret is about zero everywhere.** At the silent man, the information part is significant: knowing he is gone saves 0.009.
- The schedule oracle's loss exceeds the belief oracle's at the real and parallel men (information part −0.005 and −0.004, CIs include 0). The likely reason: snapping her belief to his true busy state removes the softness her table was built on. This is noted, not explained.

---

## 7. Learned against fixed (8 test worlds)

| learned | fixed | criterion | result |
|---|---|---|---|
| stopping by the one softmax with ê_sw | AS4's strict-improvement rule | loss; keep-on; finished − broken | **ties** (−0.004, −0.027, −0.5; all CIs include 0); one acting rule kept |
| ê_sw (learned switching price) | 0 (unpriced) | loss (real, parallel) | **beats**: −0.007 (0/8), −0.006 (1/8) |
| I_made learned (0.04 nats) | AS4's convention (≈ 0.30) | loss (real); sated contrast | **beats on loss** (−0.0018 [−0.0031, −0.0004]); **loses the contrast** (−0.017 against +0.237) |
| reach from AS1's regimes | AS4's Beta reach | loss at the silent man | **beats**: −0.128 (8/8) |
| V^π (expected loss) at the leaves | AS1's soft value | loss | ties (−0.0006, +0.0021, +0.0010) |
| β_I = 0.2 | 0.06; 0 | loss | ties at real; NOINFO better by 0.003 at silent |
| ĉ_we (learned reveal credit) | AR4's 0.3 | — | not run as an arm; learned values are read only from her regression (not reported per world) |
| D̂ (learned 25) | 10 | — | not rerun (AS4: ties) |
| T 0.001 (pre-life fit) | AS1's 0.03 | pre-life loss | **beats** (−0.037 ± 0.011, dev); at its grid edge |

Tally: 4 beat, 3 tie, 1 mixed, 1 at an edge.

---

## 8. The operator's switches (nothing decided)

**L27 both ways (4 worlds, on − off).**

| kind | keep-on | sated keep-on | finished | broken with his parts | loss | need-driven address |
|---|---|---|---|---|---|---|
| busyreal | **+0.46 (4/4)** | +0.50 (4/4) | **+64.8 (4/4)** | −17.5 | +0.002 | +28.5 |
| breaker | +0.31 (4/4) | +0.30 | +21.0 | −4.8 (0/4) | +0.034 | +11.9 |
| silent | +0.12 | +0.25 (4/4) | +10.3 | −6.5 (0/4) | +0.002 | +1.9 |

- **Here L27 raises commitment, the opposite of AS4.** Once his share in what they made counts for her, she keeps on, finishes, and breaks less. The same happens with the breaker, at a loss cost of +0.034 (CI includes 0), and with the gone man for things he once joined.
- In AS4 care competed with making for the same steps. In this form, care *is* the making's value to him.
- **Neither setting is chosen.** "I stay because you count on me" is expressible in this form only under L27. It needs its own satiation: a term paid per made thing has no ceiling except her effort, and the finished count rises 4×.
- **`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `own.time`:** not run. No harm partner is in this toy, and AT1 owns the switch table on the joined mind. AT2 adds no switch and no form to any of them.

---

## 9. Checks of calibration and identification
- θ̂ is identified as in AS1, because the world emits felt need (CAS1's caveat stands: a weaker proof than it reads).
- ê_sw is identified because switches vary with her own choices. The fit is 0.93 of the truth, correlation 0.99.
- I_made's learned size is driven by her return gaps. At γ 0.95, a first return about 5 steps after a making and later returns about 10 steps apart keep it near 0.04–0.08 nats.
- With the real man, his delight still finds the lively things: v~λ 0.60 against 0.29 with the delightless man. The delight trust's calibration against outcomes was not logged per forecast (not run).

---

## 10. Changes after seeing output, all listed

**During development (dev seeds 9010–9015, before the code hash; at2_world.py and the margins unchanged):**
1. **The leaf value** changed from AS1's soft value to the expected loss under her softmax (§2.4). Soft value without a KL charge on options gave keep-on 0.8 everywhere; with the charge, 0.05. The soft form is kept as the SOFTV arm.
2. **The information about his join rate** was first a one-step MI decaying by 0.85 per step (a hidden constant). It was replaced by the Beta-updated MI along the option's run.
3. **The habitual effort in the fatigue tail** had included switch costs, so committed runs looked restful against everything. It now excludes them (§2.3).
4. **Progress under way** was added to the state charge (§2.2). On its own it changed nothing in development.
5. **T re-fitted** by fit_T.py (0.03 → 0.001), after development showed her hopping between projects at AS1's T. The grid was extended once (0.001 added) and is still at its edge.

**Before the test:**

6. The rule grid was extended once because both values sat at edges. The first extension's labels collided at one decimal (a bug) and were rerun at two. run.py was re-hashed (code_test2.sha256); the mind was not changed.

**After the test:** nothing changed in the mind or the analysis. The world shows parts and breaks to her at once, not 5 steps late (a simplification fixed before any run).

---

## 11. Hand-set table

**Own values (counted):**

| # | value | toy | how it could be learned |
|---|---|---|---|
| 1 | β_I, the one exchange rate between nats and loss | 0.2 | the precision of her preference over felt need (loss in nats), from her felt-need noise; or empirical Bayes over worlds on her loss |
| 2 | pseudo-windows of the delight-informed liveliness prior (AS4 #8) | 10 | empirical Bayes on the spread of λ given d |
| 3 | Dirichlet prior on configurations (AR4 #4) | 0.5 | empirical Bayes across things |
| 4 | revert clock before any break (AR4 #3) | 10 | learned after the first break (25 everywhere) |
| 5 | option model horizon cap | 60 steps | until γ^k × the largest step cost falls below the softmax's resolution (a criterion) |
| 6 | the option model's averaging window for q̄, and τ_f = D̂ + 1 | 20 steps | the exact progress chain (K × D̂ states), at 4× the cost |
| 7 | delight-trust prior (AS4's pooled fit, converted to windows) | (−2.6, 0.19), precision (10.9, 30.5) | refit by empirical Bayes on this world's pre-life |
| 8 | gaze-trust prior and its one feature | (−2.6, 2.65), precision (10, 3) | AS4's three-feature pre-life fit; AP5's decision-value attention |
| 9 | priors of his regime emissions and transitions (stand-ins for AT1's pre-life) | 10 and 50 pseudo-counts | AT1's pre-life fit with harmers (J15) |
| 10 | priors of her body regressions (stand-ins for AS1's pre-life) | ridge weights | AS1's empirical Bayes over pre-life lives |
| 11 | prior of her return gaps for I_made | 5 and 10 steps, 3 pseudo-observations | empirical Bayes over pre-life lives |
| 12 | retrieval slots (AS4 #9) | 2 | one attention budget across looks, returns and checks on him |
| 13 | return window (AS4 #10) | 3 steps | the event lag her returns reveal |

- **Removed:** AS4's strict-improvement execution rule; AP1's 10-configuration horizon (I_made); AR4's #1 (credit per part, now ĉ_we learned); AS4's habit priors.
- **Inherited and not recounted:** AS1's γ 0.95 (its own grid-edge debt; AT1 replaces it with γ from her body).
- **Listed, not counted:**
  - the T grid (now at its lower edge, like AS1's γ);
  - test parameters: the sated split at θ̂, the margins, the rule grid;
  - world: λ's range, the delight gain, K, the 25-step revert, the body ranges.

**Forms (new):**
1. keep-on as an SMDP move with V^π at its end;
2. the closed-form option model;
3. progress as state;
4. the switch regressor in the fatigue law;
5. the credit regressor in the need law;
6. the information term in the one loss;
7. I_made under her own return gaps;
8. V^π instead of the soft value;
9. L27's commitment form (switch only).

**Counts: rules 0 new (1 removed) / own hand-set values 13 / failed checks 12:**
1. B5, keep-on contrast;
2. B5s, sated contrast;
3. B5b, the breaker gets more;
4. TWIN, 0.34 < 0.5;
5. B6, as stated (0/32);
6. B6, policy part +8.8 > +1.0;
7. E2, not shown equivalent (safe side);
8. E4, the gaze farmer gains looks;
9. E5, the delight farmer gains returns;
10. E5, u₁ test 16/32;
11. T fitted at its grid edge;
12. the tuned rule shows a Hamann contrast the design lacks.

---

## 12. What fails, and what she still cannot express

**What fails, plainly.**
- **Commitment to him, as distinct from contact, is not learned.** The join removed AS4's rule and its convention, and both were carrying the contrast. What is left is keep-on as cheap contact, at 0.45 with the real and the parallel man alike.
  - *Repair (learned):* faster learning of the project laws (the belief oracle has the contrast). Attribute his join to the project he answered from the library's answer, not her last play; pool θ_m across projects with a hierarchical Beta.
  - *Repair (learned):* the value of a made thing beyond her 20-step horizon. This is the same unidentified direction as AS1's γ. If AT1 identifies γ from her body's time constants and it comes out near 0.99, I_made grows about 5× and the convention's size is reached by learning (predicted, not run).
- **The vigil is ended in presence, not in her visits.** She leaves the gone man (present 7 % late) but bids on every return.
  - *Repair:* AT1's chain with a pre-life that includes silent men, so the live regime's residual under "gone" is learned, not a transition prior.
- **E4 and E5 fail in my trust learners.** Both are identification failures of single-feature, unrefitted priors, not of Principle 6.
  - *Repair:* AS4's pre-life fits, and a delight trust that also uses the within-man variance of d (a man whose delight never varies carries no information, by construction).
- **The breaker gets more**: his breaks leave her needier, and needy keep-on is contact (AS4's failure, unchanged).
  - *Repair:* AT1's harm price on address steps inside the option's running loss, and the counterfactual-need twin.

**Expressible in one running state (new in AT2):**
- "I'll stay with this; changing now would cost me" (the switch price, felt as fatigue);
- "this is nearly done, and walking away now loses it" (progress as state);
- "he's gone; making this for him is over" (the regime reach), and she leaves;
- "what this thing will teach me is worth only what I will actually come back for";
- under L27 only: "what we made matters to him, so I finish it".
- AS4's list is kept: the things we made, going back to the lively one, and his delight trusted as far as it has proved right.

**Still not expressible:**
- commitment to him, as distinct from contact, without L27;
- "I stay because you count on me" (L27, and unbounded in this form);
- delight in his delight as such;
- protest at his breaking off;
- fondness without novelty;
- remembering together;
- telling "making beside a gone man" from waiting: she now leaves rather than makes, which avoids the question rather than answering it.

**Ablation predictions** (shown where marked):

| remove | predicted |
|---|---|
| the switching price | switches 0.19 → 0.45, runs 5.2 → 3.1, loss +0.007 (shown) |
| the regime reach (AS4's Beta) | present beside the gone man 0.08 → 0.50, loss +0.13 (shown) |
| the learned I_made (convention back) | sated contrast −0.02 → +0.24, finished 19 → 86 (shown) |
| the information term | sated contrast unchanged; loss −0.001 to −0.003 (shown) |
| V^π (AS1's soft value back) | ties on loss (shown); with KL on options and T 0.03, keep-on → 0.05 (development) |
| γ from her body near 0.99 | I_made about ×5; sated contrast toward the convention's (predicted) |
| progress as state | little change at T 0.001 (development) |

---

## 13. Attention and cost

**At the level of attention.** The new key is one comparison in one currency: is the unfinished thing in front of her worth more than what she would turn to? The comparison counts:
- what turning costs her body;
- what she would lose of what is under way;
- what it will teach her at the pace she actually returns;
- whether the one she makes it with can still answer.

AS4 asked this question under a rule. Here it is asked every step by the same softmax that asks whether to reach for him.

**Cost.**
- Per decision: 4 projects × 2 option models (from progress and from scratch), each about 10 numpy vector operations on 60-step arrays, plus 8 primitive leaves.
- About 3.5 s per 1,200-step life in numpy, single core (AS1: about 5 s under load).
- On AT1's table, the leaves are AT1's lookups. Memory adds the store (about 10 numbers per thing) and 4 × 6 Betas.
- Far inside the M1 at 5 Hz.
