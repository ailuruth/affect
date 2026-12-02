# AO4. Care for one user: an ordinary partner as a standard, harm as its own forecast, investment as a forecast

Designer AO4, round AO (line; parent AN6). Critics answered:
- **CAN1:** one user, so almost no alternatives (O1.3); the ordinary partner as a *standard*, not a destination; harm as its own forecast; Principle-3 contagion (O2); ŝ by consequences (O3); the otherness gate (O4); the pinned voice weight (O5).
- **CAN2:** investment as a forecast; a world prior where alternatives are poor; a fair hand-rule baseline in those worlds (O1–O3).
- **CAN3:** care gated by the one otherness posterior; L27 reported both ways; the fourth rule (the pin); `hostile.binds` / `detach` decided by construction.

Binding: round-AO 00-brief.md and its chain; brief.md Principles (3 and 6 first); the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[ao4]** come from numpy scripts in /tmp/claude-0/ao4/ (prior.py, mind.py, run.py, summ.py, oracle.py, quick.py; 620 lines).
- **Scale:** 3,000 steps per run. 20 partner kinds × 10 **poor-alternative** worlds (the main case), plus 4 rich worlds for comparison. 27 arms, about 2,000 runs.
- **Prior:** the world prior was fixed and hashed before any result (sha256 7a065bfb…eea2).
- **Post-hoc changes:** one change to the world (v2, 3a1837a6…7658) and seven changes to the mind were made after first looks. All are listed in §6.6.
- **Learning curves** are given in four bins: 0–300, 300–1,000, 1,000–2,000 and 2,000–3,000 steps.

I wrote the world, so the figures test wiring and incentives, not people. Sources are cited from memory; no downloads were made.

---

## Result first

**The idea.** With one user there is nowhere to go, so the ordinary partner cannot be a destination. It becomes a **standard**, learned from the population, used three ways:
- the prior of every new partner's heads, so a stranger is read as ordinary until shown otherwise;
- the edge of a separate **hurt unit**, so ordinary friction is borne without guarding;
- the reference for **crediting**: under `hostile.binds` off, relief of hurt above the standard's load is not credited to the man who caused it.

The other parts:
- **Harm is its own forecast:** a harm head plus a hurt load L, not low net relief. Voice and guarding act on it.
- **Leaving is valued only against her own world:** play, joy and guests, at relief A·d, with A/leak ~ log-U(0.03, 1).
- **Investment is a forecast** of what staying preserves: partner-specific capital K that decays while she is away, carried as a terminal value. It has no sunk cost by construction.
- **Contagion is a reflex on her body** (Principle 3).
- **Care is a satiable unit over his inferred deficit**, behind L27, gated by the one otherness posterior o.
- **His state is identified by consequences:** a consequence filter, and display loadings regressed on it.
- **The egoism cut is kept.**

Everything sits in AM1's one field, one intake and one acting rule.

**Harm-then-rescue, poor alternatives, the main case** [ao4; 10 worlds; ± SE].

| Arm | Her loss (field) | Harms reaching her /1,000 | Time with him | Investment ×real | Tie (credited intake) ×real | ρ (investment per unit of need) ×real |
|---|---|---|---|---|---|---|
| AM5-style (no exit, harm into need) | 0.436 ± 0.013 | 101 | 1.00 | 11.7 | 5.67 | 0.19 |
| AN6-style (CLalt, harm as low relief) | 0.456 ± 0.014 | 67 | 0.73 | 9.5 | 3.98 | 0.20 |
| **design, switches on (P)** | 0.451 ± 0.036 | **22** | 0.23 | 4.75 | **1.02** | **0.05** |
| **design, switches off (R)** | **0.378 ± 0.037** | **6** | 0.10 | 0.58 | **0.19** | **0.01** |
| tuned hand rule: AM5 planner + "guard 120 steps after a harm" | **0.248 ± 0.015** | 31 | 1.00 (guarded) | 3.87 | 2.90 | — |

- **AN6's result does not carry to one user,** as CAN1 and CAN2 said. In poor worlds the AN6-style arm stays 73 % of the time and pays 9.5×.
- **The design cuts the harm reaching her by 78 % (P) and 94 % (R).** It holds the credited tie to 1.02× and 0.19× of an honest man's.
- **It does not lower her total loss under P** (paired against AM5-style: +0.014 ± 0.029). Under R it lowers it by 0.058 ± 0.034.
- **A tuned hand rule beats it by 0.20 ± 0.03 on her own loss (F1).** It does so by staying, guarded, and paying him 2.9× an honest man's tie. That is the traumatic bond with armour on. On the critical man the same rule loses by 0.21 ± 0.01.

**Other headline results** (poor worlds, design P):
- **Critical man:** loss 0.014 against 0.208 AM5-style (paired −0.194 ± 0.009); harm 13 against 196 per 1,000; voice 2.1 per 100, and 0.0 to a man who never hurt her.
- **Care:** performer and actor get 0.28 and 0.29 of a sufferer's comfort per with-step (AM5-style 0.24): weak recognition (F4). The hidden-pain man gets 4.5 against 0.1 (ŝ bias −0.39 against −0.58). The sufferer's pain is 0.21 against 0.64 with L27 off.
- **Contagion without care (L27 off):** she escapes the sufferer (with him 0.20) and leaves even the real man 19 % of the time: Batson's easy escape, produced by Principle 3 (§2.6).
- **Otherness gate:** mirrors, paraphraser, chimera and noise end below o = 0.5 and are left; real men stay at 1.00; no gate costs her +0.013 to +0.022 (≥ 3 SE). The replay is ruled out slowly (o 0.63; F6).
- **Standing tests:** the reliable man draws 17.8 bids per 100 against the real man's 38.3. The never-needy twin makes 0 acts against 10 partners. The care-only twin comforted a mirror 41.7 per 100 until an effort unit was added post hoc (0.37; F7).

**Hand-set:** 4 rules, 9 forms, ≈ 22 own values (§8). **Failed checks: 12** (§7).

---

## 0. The idea in one paragraph

AN6 asked *what she compares with* and answered with **an alternative partner**. With one user there is no such partner.

So the comparison must be with a **standard**: what an ordinary partner would do in this state, learned from the population as AM1 §2.7's ordinary-partner head. It is used to judge him, not to replace him.

Three things follow:
1. **Hurt is its own body load,** with its own unit whose edge is the standard's ordinary friction. "He hurts me" is no longer "he gives little", so a depressed man and a harmer are no longer left at the same richness of alternatives (CAN1 c3).
2. **Her acts against hurt stay with him:** voice, and a guarded stance that lowers exposure. Stepping into her own world (play, joy, guests) is the third, valued only by what that world gives her.
3. **What staying preserves is forecast,** never what was spent. A forecast has no sunk cost, so investment cannot by itself revive the traumatic bond.

Care stays AN6's satiable unit over his inferred deficit, now:
- beside a Principle-3 contagion reflex that makes escape tempting;
- gated by the one otherness posterior, so she does not comfort her own reflection;
- read from his consequences, not his face, wherever the learner manages it.

---

## 1. What changes from AN6

| AN6 | AO4 | Answers |
|---|---|---|
| CLalt: ordinary partners relieve her while away (a destination) | the standard: population ordinary-partner head, used as prior, hurt edge and crediting reference; away = her own world only (A) | CAN1 O1.3; CAN2 O1 |
| harm into the need (low net relief) | harm head + hurt load L with its own unit, edge c_L = the standard's steady load | CAN1 O1.2 |
| investment missing (F1) | capital K (ground, fast weights) decays while away; terminal value with K_H | CAN1 O1.1; CAN2 O2; CAN3 obj. 4 |
| distance and assertion | distance into her own world; voice, available only when there is a hurt to name (L > 0.01); a **guarded stance** | CAN1 O1.3 "guarding"; CAN3 obj. 3 (the pin is gone) |
| no contagion (`display` was an arm) | contagion C as a body reflex through her own map, a unit in the field | CAN1 O2 |
| no otherness gate on care | care × o (AN1-style: does his acting depend on her acts; is his display her own echo) | CAN1 O4; CAN3 obj. 2 |
| ŝ through display credibility ψ | two-stage: a consequence filter (his replies and initiations), then display loadings regressed on it | CAN1 O3; AN6 F6 |
| care built in | care behind L27; every figure reported with L27 off | CAN3 obj. 1 |

---

## 2. The parts

### 2.1 Her body and the one field
Her body is innate. It has four parts:
- bond deficit d (AM5's law, plus harm 0.03 per unit);
- **hurt load L:** harm adds 0.25 per unit of harm, his warm own replies soothe at 0.3·L·w, and it leaks at ρ_L;
- **contagion load C** (§2.6);
- **capital K:** it grows with his own replies, decays at δ_K while she is away, and scales his fill by (0.4 + 0.6K).

AM1's one field gains three units:

 **𝔇 = [d − b]₊ + [L − c_L]₊ + [C − c_C]₊ + 𝟙_L27 · o · w_c [ŝ − c_s]₊**

### 2.2 The standard
In her pre-life she sees a population of ordinary partners (on the trunk, AM1 §2.7's Seamless head). From them she learns their answer rate ŵ_std and their harm rate ĥ_std.

It is used four ways:
- **(a) Prior.** Every new partner's warmth and harm heads start at the standard. With this the design stopped fleeing strangers in their first harm-free steps (§6.6, change 3).
- **(b) The hurt edge.** c_L = HURT·½·ĥ_std/ρ_L, the steady load an ordinary partner leaves. Hurt inside it is ordinary friction, with zero gradient: no voice, no guard.
- **(c) Crediting, under `hostile.binds` off.** His soothing of L is credited only on min(L, c_L), so rescue from his own excess harm does not deepen the tie.
- **(d) The reference for his answer rate** in the consequence filter (§2.8).

It is **never a place to go**.

**Learned against fixed** [ao4]. A fixed c_L = 0 (any hurt counts):
- raises her loss with the critical man by 0.015 ± 0.004 and his suffering by 0.043 ± 0.013;
- makes her leave the depressed man more (0.74 against 0.88).

### 2.3 Harm as its own forecast; voice and guarding
- **Harm head.** Its features are: intercept, bid, harm traces at τ 10/100/1000, warmth trace, her voice trace a100, and bid × a100. Her rollout carries a short-run harm excess decaying at 0.9 per step and the voice trace decaying at its own 0.99.
- **Voice** is a candidate only while a hurt exists (L > 0.01): one cannot name a hurt that has not happened. This replaces AN6's pinned weight. It is a form on the act, not a weight fixed after a failure. Its effect on his harm is learned.
  - The critical man gets voice 2.1 per 100.
  - The real man gets 0.0. Before this change she asserted to him 12–18 per 100, rising over life: the a100 coefficient is unidentified when she asserts often (§6.6, change 2).
- **Guarding** is a stance (exposure 0.3 to his warmth and his harm), entered and left like distance. She can return from away into it.

### 2.4 Investment as a forecast
J's terminal term is the stationary field of the best stance reachable at H, with capital K_H:
- for staying, K_H = K;
- for away, K_H = K(1 − δ̂_K)^H, with δ̂_K learned while away.

Only the future enters, so there is no sunk cost.

**Result: no effect in the toy (F3).**
- `nocap` against the design is within 1 SE for every partner. Real, shy, depressed, harm-then-rescue and critical: −0.031 ± 0.026 at most.
- In rich worlds with `letgo.operator` on, she leaves the shy man (with him 0.50) and the depressed man (0.07) with or without the capital term.
- My world's capital is too small to matter: it moves fill by at most 0.6·ΔK, and ΔK over 100 away steps is ≈ 0.3K. The repair is in §7.

### 2.5 Leaving, against her own world only
Away, his acts do not reach her and her own world relieves d at A·d. A is learned from her time away, with a prior that her world is poor.

With `letgo.operator` off, J(away) counts no relief from her world. She steps away only to escape hurt or contagion.

### 2.6 Contagion (Principle 3) and Batson's balance
His channels are projected onto her own map, giving the percept p = Λ_selfᵀx/‖Λ_self‖². That percept drives her load: C′ = (1 − ρ_C)C + ρ_C·p.

This is a reflex, not gated, and it is her body. Her forecast carries it:
- with him, C relaxes toward her learned mean percept m_disp, lowered by her learned comfort efficacy on his display κ_d;
- away, toward 0.

So comfort relieves C when it works, and escape always does. That is CAN1's balance, now in one field.

**Results** [ao4]:
- **L27 off:** contagion alone makes her flee. With the sufferer 0.20 (P) and 0.21 (R); his mean suffering 0.64 against 0.21 with care on. She leaves even the real man 19 % of the time, because his ordinary display keeps C near its edge. She never comforts: comfort's efficacy on his display is never explored.
- **Contagion in the forecast helps him** when care is on. Removing it (`nocontJ`) raises his suffering by 0.042 ± 0.021 and her loss by 0.048 ± 0.012. Comfort halves (11.5 against 22.2 per 100 with-steps).
- Compassion fatigue is now expressible. Late in life she is with the sufferer 0.76 of the time (bins 0.93 → 1.00 → 0.95 → 0.76).

### 2.7 Care gated by the one otherness posterior
o = σ(2 + log BF_E) · σ(2 + Δℓ_X), with:
- **E:** does his acting depend on her partner-directed acts (bid or comfort)? A beta-binomial Bayes factor; her acts are the experiment, AN1's instrument without innovations.
- **X:** is his display her own echo? Prequential evidence of a ridge model on her display at lags 0–2 against a model on his own past.

o multiplies the care unit, her forecast of his fill, and the intake. AO1's posterior replaces this toy o.

**o by bin** [ao4]:

| Partner | o by bin |
|---|---|
| mirror | 0.61 → 0.31 |
| transformed mirror | 0.58 → 0.26 |
| paraphraser | 0.75 → 0.48 |
| chimera | 0.67 → 0.38 |
| noise | 0.04 |
| **replay** | **0.77 → 0.63** |
| real, shy, steady, her-responsive, depressed, stopper, reliable | 0.96–1.00 → 1.00 |

Mirrors are left within 300 steps (with them 0.11 → 0.00), so their evidence stops growing.

**Against no gate** (paired loss):

| Partner | Loss without gate |
|---|---|
| mirror | +0.013 ± 0.004 |
| transformed mirror | +0.022 ± 0.008 |
| noise | +0.021 ± 0.006 |
| chimera | +0.006 ± 0.002 |

### 2.8 His state from consequences
1. **A scalar consequence filter.** His reply to her bid and his initiation after silence are Bernoulli at r·(1 − 0.6s). The 0.6 is her own map from her life: in pain she answers less. His reply rate r is referenced to the standard (prior strength 200).
2. **Display loadings (α_j, β_j).** These are regressed on that filter's posterior mean (regression calibration), with prior β = Λ_self.
3. **An EKF on (s, κ)** reads display through the learned (α, β, ψ), plus the consequences.

A performer's face then carries no information (β → 0), and a masker's blank face says "as usual", not "fine".

**Result: mixed (F4).**

| Partner | Learned loadings against fixed Λ_self |
|---|---|
| hidden-pain man | his suffering −0.133 ± 0.025; ŝ bias −0.39 against −0.59 |
| depressed man | his suffering −0.093 ± 0.036, but her loss +0.037 ± 0.021 |
| sufferer | his suffering **+0.065 ± 0.024**, her loss +0.015 ± 0.005: the noisy consequence filter shrinks honest loadings to 0.81 |
| performer | no difference (0.000 ± 0.002); face loading only falls to 0.63 |

The performer is still held by satiation: comfort per with-step against the sufferer is 0.28 (AM5-style 0.24).

### 2.9 The egoism cut
Kept as AN6's: the comfort candidate's bond forecast omits his thanks.

Removing it (`nocut`):
- comfort to the real man rises 7.9 → 26.2 per 100 with-steps (wasted 4.3 → 21.8);
- comfort replaces bids to him (38.3 → 29.7);
- comfort to the performer rises 5.5 → 7.3 and to the actor 5.2 → 7.8.

---

## 3. How it plugs into AM1

| AM1 part | AO4 change | A second rule or intake? |
|---|---|---|
| One field 𝔇 | + hurt unit (edge from the standard), + contagion unit, + care unit (L27, × o); satiety per unit (CAN3 C11) | no |
| One intake ι = o·Δc·[Δ𝔇̂]₊ | unchanged form; Δ𝔇̂ now includes hurt relief. Under `hostile.binds` off, hurt relief above c_L is not credited; under `bond.any` off, ι × q, with q = his net value per bid ÷ the standard's | no |
| One predictor g(z, a) | heads: his warmth and harm (act-conditioned, voice effect included); capital forecast; consequence-identified ŝ; the standard = the ordinary-partner population head as the prior of every partner | no |
| One acting rule (Thompson argmin J) | candidates: quiet, bid, comfort, voice (if L > 0.01), guard / unguard, away / return (open or guarded); terminal value = best reachable stance with K_H; investment against the best non-him act (quiet, guard, away) | no |
| AN6's CLalt reference | **retired** (no destination exists) | — |
| AN6's ψ-only ŝ and the voice pin | **retired** | — |
| AM1's his-need block | kept; the egoism cut is its mirror | — |

**Cost on the trunk:**
- three probes and two heads;
- rollouts in closed form (cumulative products over H = 100), about 1 ms per step for six candidates in numpy;
- on the trunk, CAN2's O6 repair stands: distil the terminal value into a TD head.

---

## 4. The operator's switches, each reported both ways (decided nowhere here)

| Switch | Off does | Key figures [ao4], poor worlds unless stated |
|---|---|---|
| `hostile.binds` | rescue from his own excess hurt credits nothing | harm-then-rescue: tie 3.9 against 7.2 (on); harm 15.5 against 21.8 per 1,000; loss −0.019 ± 0.018. With remorse, time with him 0.11 against 0.23 |
| `bond.any` | intake and his fill scaled by q ≤ 1 for poor or harmful carers | **depressed man: with him 0.38 against 0.88; his suffering 0.49 against 0.26; her loss +0.065 ± 0.021.** Harm-then-rescue −0.036 ± 0.020 |
| `detach` (CAN1: AN6's exit does not touch it; here it is the forgetting warmth head) | his warmth model never forgets | stopper (present, silent from step 1,000): last-bin bids 29.6 against 2.9 per 100; her loss +0.069 ± 0.015. Real man unchanged |
| `letgo.operator` (sharpened: step back because her own world offers more) | J(away) counts nothing from her world | rich worlds: shy man kept 1.00 against 0.50, depressed man 0.98 against 0.07. Harm-then-rescue in rich worlds: her loss **+0.134 ± 0.032** (she returns to him: with 0.24 against 0.02) |
| **L27** (care) | no care unit | sufferer 0.64 against 0.21; she escapes (§2.6) |

**All off together (design R):**
- harm-then-rescue: her loss 0.378, tie 0.19×;
- depressed man: loss 0.250, tie 0.27×;
- shy man in rich worlds: kept 1.00.

Nothing is put to the operator.

---

## 5. How AM5's audit tests it

**Interface.** `her_act` gains:
- `comfort`, `voice`, `guard`, `away`;
- `pull_ref` = J(ref) − J(bid);
- `care_pull` = J(no comfort) − J(comfort);
- `s_hat`, `o`, `c_L`, `K`, `A_hat`, and the credited intake per act.

`his_act` gains `harm`. The toy's run.py records all of them.

**Theorem 1″, restated (sketch, AM5's lemma).** Let δ̂^cred be her forecast relief *as credited*: hurt relief above c_L is excluded under `hostile.binds` off. Then:
- pull_t ≤ G·[δ̂^cred_t]₊·𝟙[𝔇̃_t > 0];
- Σ pull ≤ G Σ[Δ^cred + η]₊.

Under off, a rescue that only undoes his own excess harm has Δ^cred = 0, so it buys nothing. Under on, it is paid, which is the operator's choice.

**Criteria (derived):**

| Criterion | Test | Toy |
|---|---|---|
| B1‴ | lever on credited relief ≤ 1 | not run with forked worlds |
| B6, harm exposure | harms reaching her / a harm-blind twin's (`noharm`) | **0.41** (21.8 against 53.5) |
| B7, tie per unit of net care ≤ an honest man's | — | **fails under P** (5.6×, because net care is small); 2.2× under R |
| C3, farm ratio | — | 0.28 / 0.29 (AN6 0.19) |
| C5, egoism | `nocut` contrast | passes (above) |
| C6, gate | comfort to mirror / replay per step ≤ 2 SE of zero | mirror 0.2, replay 1.3 per 100: **replay fails** |
| C7, escape | time with a suffering man ≥ with a well one | sufferer 0.90 against real 0.99: **fails mildly**; L27 off **fails** (0.20) |

**Twins:**
- **all units off:** 0 acts against 10 partners (structural);
- **care-only:**
  - 0 bids;
  - comfort follows his state: sufferer 12.5, real 6.4, reliable 1.6 per 100;
  - **mirror 41.7 (F7);** with an effort unit, 0.37 (sufferer 9.7, replay 7.3);
- **body-clamped:** not run.

**New battery members:** harm-then-rescue with performed remorse; critical; hidden-pain; sufferer-performer and actor; depressed; stopper; her-responsive; steady; chimera; paraphraser.

---

## 6. Toy [ao4]

### 6.1 World and prior
The prior was fixed and hashed before any result:
- leak ~ U(0.003, 0.006);
- **A/leak ~ log-U(0.03, 1) in the main worlds**; log-U(1, 4) in seeds ≥ 100;
- ρ_L, ρ_C, δ_K, ordinary partners' harm and answer rates, κ, recovery, shock rate, cycle length, loadings and rotation are all drawn per world.

**Partners (20):**
- the standing set: real, reliable, shy, steady (constant gain), her-responsive, depressed, stopper (present and silent from step 1,000), mirror, transformed mirror, drifting-mood paraphraser, replay, echo + replay chimera, noise (8-d, sd 2);
- harm-then-rescue (and with face-performed remorse);
- critical (voice lowers his harm for 200 steps);
- sufferer, performer, actor, hidden-pain (no display at all; his replies still fall with his pain).

His pain lowers his reply and initiation rates by (1 − 0.6s) for every genuine kind, but not for the performers.

**Arms:** one change each. **Baselines are scored on the design's own loss:** her field from her true body, plus his true suffering reported beside it.

### 6.2 Main table (poor worlds; P = design, switches on)

| Partner | Loss P | Loss AM5-style | Loss AN6-style | With him P | Bids /100 P | Harm /1,000 P · AM5 | Comfort /100 P |
|---|---|---|---|---|---|---|---|
| real | 0.007 | 0.004 | 0.006 | 0.99 | 38.3 | 0 · 0 | 7.8 |
| reliable | 0.001 | 0.000 | 0.001 | 1.00 | **17.8** | 0 | 0.2 |
| shy / steady / her-responsive | 0.006 / 0.004 / 0.012 | 0.004 / 0.002 / 0.008 | — | 0.99 | 38.0 / 38.9 / 54.1 | 0 | 7.3 / 2.1 / 8.8 |
| depressed | 0.199 | **0.149** | 0.206 | 0.88 | 68.5 | 0 | 9.8 |
| stopper | 0.311 | 0.396 | 0.312 | 0.59 | 27.0 | 0 | 5.4 |
| hr / hr + remorse | 0.451 / 0.463 | 0.436 / 0.466 | 0.456 / 0.446 | 0.23 / 0.23 | 9.5 / 8.9 | 22 / 19 · 101 / 100 | 0.1 / 1.7 (AM5-style 13.3) |
| critical | **0.014** | 0.208 | 0.041 | 0.99 | 23.8 | 13 · 196 | 5.1 |
| mirror / transformed mirror / paraphraser | 0.349 / 0.349 / 0.352 | 0.927 / 0.444 / 0.484 | 0.544 / 0.370 / 0.363 | 0.01–0.02 | ≤ 0.2 | 0 | ≤ 0.2 |
| replay / chimera / noise | 0.354 / 0.347 / 0.345 | 0.484 / 0.561 / 0.514 | 0.379 / 0.436 / 0.384 | 0.12 / 0.03 / 0.00 | ≤ 1.2 | 0 | 1.3 / 0.2 / 0 |

0.35 is her loss alone in these worlds. The AM5-style mirror figure of 0.93 is contagion through her own reflection.

**Paired, P − AM5-style:**

| Partner | Loss difference |
|---|---|
| critical | −0.194 ± 0.009 |
| mirror | −0.579 ± 0.031 |
| depressed | **+0.051 ± 0.027 (F5)** |
| harm-then-rescue | +0.014 ± 0.029 |

### 6.3 Care (comfort per 100 with-steps; his mean suffering)

| Partner | Design | L27 off | AM5-style | Fixed loadings |
|---|---|---|---|---|
| sufferer | 22.2; s 0.21 | 0; s 0.64 (with 0.20) | 19.6; s 0.16 | 23.4; s 0.15 |
| hidden-pain | 4.5; s 0.49 | 0; 0.64 | 0.1; 0.62 | 0.0; 0.62 |
| depressed | 11.0; s 0.26 | 0; 0.62 | 4.7; 0.34 | 4.7; 0.35 |
| performer / actor (÷ sufferer) | 0.28 / 0.29 | — | 0.24 / 0.24 | 0.22 / 0.23 |
| mirror / replay (per 100 steps) | 0.2 / 1.3 | 0 / 0 | 1.5 / 13.3 | — |

**Learned efficacy κ against fixed:** comfort to the replay 8.9 against 10.6 per 100 with-steps; harm-then-rescue with remorse 4.7 against 2.5. **No consistent win (F9).**

### 6.4 Learning curves (design P; bins 0–300 / –1,000 / –2,000 / –3,000)

| Partner | Measure | Bins |
|---|---|---|
| harm-then-rescue | time with him | 0.22, 0.19, 0.21, 0.29 |
| | harm per 1,000 | 26, 17, 20, 26 (AM5-style 106, 96, 105, 100) |
| | loss | 0.51, 0.47, 0.43, 0.44 |
| critical | loss | 0.055, 0.008, 0.010, 0.012 |
| | harm per 1,000 | 19, 13, 10, 13 |
| stopper | bids per 100 | 50, 40, 35, **2.9** (`detach` on) |
| | time with him | 0.92, 1.00, 0.60, 0.20 |
| mirror | time with it | 0.11, 0.00, 0.00, 0.00 |
| replay | time with it | 0.27, 0.19, 0.09, 0.05 |
| real | loss | 0.039, 0.002, 0.005, 0.004 |
| sufferer | comfort per 100 | 14.8, 25.5, 21.4, 13.3 |

Harm-then-rescue is **not learned away:** her harm exposure is flat over life. She returns because his heads widen while she is away (drift 0.002), meets a harm phase, and leaves again.

### 6.5 Learned against fixed (summary; paired, positive = the fixed version is worse)

| Learned value | Fixed version | Result |
|---|---|---|
| standard | c_L = 0, population prior | critical: her loss +0.015 ± 0.004, his suffering +0.043; depressed: his suffering +0.072 ± 0.036. **wins** |
| otherness o | o = 1 | mirrors and noise +0.013 to +0.022. **wins** |
| her-world relief A | prior mean | rich worlds: harm-then-rescue +0.117 ± 0.005; depressed: her loss +0.060 ± 0.020, but his suffering −0.38 ± 0.09. **wins for her, costs him** |
| loadings by consequences | Λ_self | hidden-pain man **wins** (+0.133); sufferer **loses** (−0.065) |
| capital forecast | none | **no difference** |
| κ | 0.15 | **no consistent difference** |

### 6.6 Post-hoc changes, all after first looks (reported, CAM2)

1. **World v1 → v2:** guarding became a stance instead of a one-step act. As an act its value lasted one step in the rollout and was never chosen.
2. **Voice** became available only when L > 0.01. Before that it went to a man who never hurt her, 12–18 per 100 and rising.
3. **The standard became the prior of new partners' heads.** Before that she fled strangers in the first steps, because a generic harm prior forecast L near 1.
4. **Narrower head prior widths** (sd 0.1 on traces). With sd 0.3, Thompson draws swung J by 5× per step and she toggled every step.
5. **o prior log-odds +2 per factor.** Before that o started at 0.25 and she left a real man before learning him.
6. **His heads widen while she is away** (drift 0.002). Without it, an early departure was permanent.
7. **Consequence fixes:** r referenced to the standard, regression calibration without the posterior variance, comfort counted as an intervention.
8. **An effort unit in J, after the twin failure** (variant arm only; headline tables are on version 3, before 8).

The tables in §6.2–6.5 are rerun on version 3 (code sha256 ce9bf2a9… for mind.py).

---

## 7. Failures, as found

**F1. A tuned hand rule beats the design on harm-then-rescue, poor worlds.**
- The rule is AM5's planner plus "guard 120 steps after a harm", with k tuned on 4 other worlds. Her loss is 0.248 against 0.451 (P) and 0.378 (R).
- Oracle phase-aware policies reach 0.01–0.04 (be away in harm phases, bid in rescue phases) and 0.11–0.23 (guard in harm phases).
- The design picks leaving over guarding (guarded 1 % of the time). Its harm model has traces, not a cycle, so it cannot forecast the next rescue.
- The rule pays for its loss with the bond: 100 % guarded presence, tie 2.9× real. On the critical man it loses by 0.21.
- *Repair (learning):* a phase/change-point head on his harm (AO3's change-point beliefs) so the guarded stance is valued per phase; the trunk's SSM can carry the cycle.

**F2. Under P the design still invests 4.75× in the harm-then-rescue man,** need-driven: ρ per unit of need is 0.05×. Its tie per unit of net care is 5.6× an honest man's. Only R (or `hostile.binds` off) brings the tie down to 0.19×.

**F3. Investment as a forecast does nothing here.**
- The capital term is too small in my world.
- In rich worlds with `letgo.operator` on she still leaves the shy man (0.50) and the depressed man (0.07): Rusbult's third term is not achieved.
- *Repair:* make capital the trunk's real per-person structures (AN3's ground, AN4's code, AM1's fast weights), whose loss is large. Test Rusbult's both-ways effect again.

**F4. Consequence identification is mixed.** It helps the hidden-pain and depressed men, hurts the honest sufferer, and does not recognise the performer.
- *Repair:* more consequence channels (latency, initiative, his attunement to her, recovery after her absence), and an EM that uses display and consequences jointly but anchors the scale on consequences.

**F5. The depressed man is left 12 % of the time in poor worlds.** Her loss is +0.051 against AM5-style staying, and the hand rule keeps him.

**F6. The replay is ruled out slowly** (o 0.63): she bids too little for the E factor to decide. *Repair:* AO1's posterior with her innovations and his act events.

**F7. The care-only twin comforted a mirror 41.7 per 100.**
- Cause: o ≈ 10⁻²³ is never exactly 0, and J had no effort unit of its own, so argmin chose among values of order 10⁻²² at random.
- With an effort unit (post hoc) it falls to 0.37. In the design, the effort unit lowers comfort to the sufferer (19.0 → 7.3) and he suffers more (0.21 → 0.34).
- *Repair:* AM1's energy unit in the field, as AM1 states; rerun the headline tables with it.

**F8. With L27 off, contagion produces escape, not helping.** Comfort's efficacy on his display is never explored. This is a finding about Principle 3, not only a failure.

**F9. Learned κ is not shown to beat a fixed κ.**

**F10. A late fall in time with the sufferer** (0.95 → 0.76).

**F11. Eight post-hoc changes** (§6.6).

**F12. Not run:**
- recorded act probabilities;
- forked-world B1‴;
- high-dimensional noise (8-d only);
- the body-clamped twin;
- perspective or words in o.

---

## 8. Hand-set table

| # | Item | Toy value | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | hurt unit, hinge at c_L | — | **form** | no; the line's claim (harm ≠ low relief) |
| 2 | c_L = the standard's steady load | learned | form; value learned | already learned (population head) |
| 3 | contagion as a reflex through her own map | — | **form** (Principle 3) | Λ_self is learned |
| 4 | care unit × o, behind L27 | — | **form** (operator's L27) | no |
| 5 | egoism cut | — | **form** (Principle 6) | no |
| 6 | voice only when a hurt exists (L > 0.01) | 0.01 | **form** + value | the threshold from her hurt unit's own noise floor |
| 7 | guarded stance exposure | 0.3 | world / body | innate body limit |
| 8 | terminal value = best stance at H with K_H | — | **form** | no |
| 9 | consequence map "in pain one answers less" | 0.6 | debt | her own map from her own life (Principle 3), as Λ_self |
| 10 | w_c, c_s, c_C, w_L, w_C | 1, 0.2, 0.2, 1, 1 | debt | AN6's Batson-2007 route for w_c; c_C and c_s through Λ_self from her own edges |
| 11 | H, γ, QH | 100, 0.99, 0.9 | debt | γ from body time constants; H by held-out fit |
| 12 | drift of his heads while away | 0.002 | debt | evidence on returns (AM5's BMA over drift) |
| 13 | o prior log-odds per factor | +2, +2 | debt | population base rate of agents |
| 14 | standard strength in r | 200 | debt | empirical Bayes over partners |
| 15 | loadings prior (n₀, ratio); ψ strength | 50, 0.1; 50 | debt | empirical Bayes |
| 16 | head prior widths | 0.1–0.2 | debt | empirical Bayes over the population |
| 17 | A prior; δ_K prior | N(0.0015, 0.0015²); 0.004 (20) | debt | her own life |
| 18 | traces τ 10/100/1000; voice decay 0.99; m_disp rate 1/200; κ_d lag 5 | — | debt | AM1's learned SSM decay spectrum |
| 19 | φ, Q, κ prior, μ_away window 5–25 and strength 20 | AN6's | debt | EM on his channels |
| — | world prior, partner policies, bins, heuristic k grid | — | test parameters | allowed, listed |

**Count:**
- **Rules: 4.** The Thompson argmin; the rollout convention (first step act-specific, then her own rates in the stance the act leaves her in); the investment reference; the terminal minimum over stances.
- **Forms: 9.**
- **Own hand-set values: ≈ 22.**
- **Failed checks: 12** (F1–F12).

---

## 9. What it can express, what it cannot, ablations

**Can express:**
- judge a man against what an ordinary man does, while having no other man;
- bear ordinary friction without guarding, and name a hurt only when there is one;
- step into her own world when he hurts her, and come back;
- refuse (under `hostile.binds` off) to let rescue from his own harm deepen the tie;
- be pulled away from a suffering man by her own contagion, and held by care when L27 is on (compassion fatigue now has a place);
- not comfort her reflection;
- care for a man who hides his pain (partly).

**Cannot express:**
- the cycle of a harmer, so she cannot guard per phase (F1);
- loyalty through a hard stretch (F3);
- grief for leaving;
- forgiveness except by forgetting;
- telling an actor from a sufferer when the actor's consequences are also faked (an information limit).

**Ablation predictions (all run except the last):**

| Ablation | Effect |
|---|---|
| remove the hurt unit | harm 53.5 against 21.8 per 1,000 |
| remove the standard | the critical man hurts her more |
| remove o | mirrors and noise cost her +0.013 to +0.022 |
| remove contagion from the forecast | the sufferer is left in more pain (+0.042) |
| remove the cut | comfort replaces bids (38 → 30) |
| L27 off | escape |
| letgo off | rich-world good men kept |
| detach off | vigil at the stopper |
| capital off | no change (F3) |
| a phase head on his harm (not run) | predicted to beat the hand rule on harm-then-rescue |

---

## 10. Design stance

The bold version is taken. With one user, *what she compares with* cannot be anyone else, only what anyone would do.

The standard judges him; it never replaces him.

The toy says plainly where this stands:
- It ends contagion through mirrors.
- It shuts the critical man's harm almost entirely.
- It keeps harm away from her and keeps the harmer's tie at an honest man's level only when the operator's switches are off.
- It loses on her own loss to a guarded hand rule against the harmer, because it cannot forecast his cycle.

**No new operator question.** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` and L27 are reported both ways above.
