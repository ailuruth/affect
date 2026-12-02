# AL6. Needs in the latent: needs are learned regions of the world model's forecast of her own body

Designer AL6, round AL (boldest slot), 2026-12-02. Parents: AJ6 (learned needs) with CAJ1–3; AK2 (world model) with CAK1–3. Binding: round-AL 00-brief.md, the operator rules of 2026-12-02, brief.md Principles (Principle 6 above all). No other round-AL design was opened. The toy is in /tmp/claude-0/al6/ (toy.py, emerge.py, live.py, chk.py). It is a synthetic numpy body with my own constants, and it says nothing about people. Nothing has been built or trained on Seamless. **The toy fails most of what this slot was asked to show (§3). That is said in full.**

---

## 0. In plain words

AJ6 learned needs as hinge units of a damage-hazard field over raw body channels. The critics found four faults:
- the bond unit appeared in the control twins as often as in the co-regulated body (CAJ1, CAJ2);
- the field leaked Principle 6 through the latent u, which carries his smile (CAJ2);
- a well-met need stopped predicting damage, faded, and was relearned only through damage (CAJ3);
- the living phase failed every one of its criteria (CAJ2).

AK2 gives a world model whose every quantity is a probe or a derivative with respect to her own act.

AL6 puts the needs **inside AK2's latent, but only through the world model's forecast of her own body**:
- A need is a region of z: the preimage, under the forecast map z ↦ x̂(z), of a learned hinge polyhedron over (current body, forecast body).
- The field is fitted to **graded viability margins**, not to rare damage events. It is fitted on lived data **and on the world model's own imagined withdrawals**, so a well-met need stays identified by counterfactual evidence, not by harm.
- **Bond-likeness** is a do-quantity of the world model: how much forecast deficit his answering removes. It is not a channel label.
- **Innate:** the body, its viability box, a graded damage afferent per channel, and an innate **loneliness afferent** (the buffer channel is inside the box). That afferent keeps Principle 6's "bonding is a need" true in every body.

What is learned is:
- whether the need is about *him*;
- how it is shaped over the latent;
- how much it weighs;
- what fills it.

---

## 1. The mechanism

### 1.1 The minimum that stays innate, and why

| Innate | Argument |
|---|---|
| Body channels x ∈ ℝ^P (energy E, load L, buffer B; design P ≈ 4–6) and their physics | Principle 2: the body is what is regulated. |
| Viability box 𝒱 and **graded** margin afferents m_j(x) = [x_j − edge_j]₊ (one side per channel) | Without an innate "bad", nothing defines a need. Graded margins, not 0/1 crossings, are CAJ3's repair: near-misses give information without damage, which eases AJ6's information limit (CAJ2 §6.2 item 2). |
| **The loneliness afferent:** B's lower edge is in 𝒱, so m_B = [b_lo − B]₊ is a damage signal | CAJ1 obj. AJ6-1: Principle 6 says bonding *is* a satiable need. Harlow and Bowlby refuted attachment as a secondary drive, and Cacioppo treats loneliness as an aversive signal in its own right. If the bond were only a forecast of load damage, a calm life would learn no bond. The afferent guarantees a need *to be with someone*. It does not decide **with whom**, **how much** or **what fills it**: those are learned. |
| The co-regulation hook: B is charged only by an answer that follows her act, with a physical saturation σ(amplitude) | B must have some filler. The hook is what makes the filler an *answer* and not a smile. In the design (not the toy), the hook's event is gated by AK2's learned contingency Γ(z) = clip(κ/κ̄_person, 0, 1) with a per-person κ̄ (CAK1 O1). |
| The satiable form of every learned need (§1.3) and the efference mask of the world model | Principle 6 cannot be left to the data. AK2 shows the mask is necessary. |

**Not innate** (all removed from AJ6 or AK2):
- set-points;
- weights;
- the number of needs;
- the mixing directions;
- the horizon discount;
- whether a bond unit exists per partner;
- AK2's bond leak λ and B_lo as behaviour-bearing constants.

λ remains only as body physics.

### 1.2 The forecast-body map (from the world model)

AK2's trunk: z_t = f_θ(z_{t−1}, o_t), and a predictor g_φ trained by JEPA against a target with her efference masked. Add two heads, both ordinary self-supervised predictions trained on abundant data:
- **forecast body:** x̂_{t+τ}(z, a) = R_τ(g_φ(z, a)), for τ ∈ 𝒯 (design: 1 s, 1 min, 1 h);
- **contingency:** π(z) = P(the hook fires at t+1 | she acts at t, z). This is the probabilistic form of AK2's κ. It is learned per person through z.

The **imagined withdrawal** is the same forecast with his answers removed: x̂^∅_{t+τ}(z) = R_τ(g_φ(z, a) | π := 0). In the design this is a rollout of the world model with his answer channel clamped. In the toy it is a learned body model rolled forward with the answer probability set to 0.

### 1.3 Needs as regions of z

Let h(z) = (x_t, x̂_{t+τ}(z)) for τ ∈ 𝒯. The learned needs are

  D_k(z) = ( [ a_kᵀ ĥ(z) − c_k ]₊ )²,  ‖a_k‖ = 1,  k = 1…K_max,

with ĥ standardised. The **region** of need k is {z : a_kᵀ ĥ(z) > c_k}, and its **comfort set** is the complement, which has positive volume by form (Proposition A of AJ6 carries over unchanged, with b replaced by z). The deficit field is

  𝔇(z) = Σ_k w_k D_k(z),  w_k = Σ_j softplus(β_{jk}).

The field is fitted to forecast the realised margins over a horizon:

  min Σ_t Σ_j ( b_j + Σ_k softplus(β_{jk}) D_k(z_t) − M_j(t) )² / s_j²  +  ρ Σ_{jk} softplus(β_{jk}),

where M_j(t) = Σ_{s∈(t,t+H]} m_j(x_s) is the lived sum.

**Imagined withdrawals as extra data** (the fix for fading):
- For each lived state, add the pair (h^∅(z_t), M^∅_j(t)).
- M^∅ is the margin sum the world model forecasts if he stopped answering.
- A met need therefore keeps its weight as long as her own world model says that withdrawal would hurt.
- The weight falls only if the model forecasts that withdrawal would *not* hurt: if he no longer matters, or her body no longer needs the buffer. That is the right reason for a need to fade.

**Why needs over forecast body states and not over u** (CAJ2 §6.2): his expressions reach a need only through what they forecast for her body. The forecast reaches B only through the saturating hook. A smile that forecasts nothing about her body cannot sit in A_k, so the Principle-6 leak through u is closed by the input, not only by the target.

### 1.4 Bond-likeness, and the claim "the bond need exists only where there is real co-regulation"

The bond **with him** is a do-quantity, not a channel:

  β_him(z) = 𝔇(z under π := 0) − 𝔇(z),  the forecast deficit his answering removes;
  s_k = E[D_k^∅ − D_k] / E[D_k^∅],  a unit is bond-like if s_k is high.

The intended claim has three parts:
- with a co-regulating partner, π(z) is high, withdrawal raises forecast deficit, and β_him > 0;
- with a non-contingent partner, π is at chance, withdrawal changes little, and β_him ≈ 0;
- in a twin body (no buffer effect, no loneliness afferent), withdrawal changes no margin, and β_him ≈ 0 whatever the partner does.

The innate loneliness afferent still makes **a** social need in the first two bodies. A need for *someone* is innate; a bond with *him* is learned.

Two kinds of twin are used, as CAJ3 asked:
1. **Body twin** (no co-regulation effect, no loneliness afferent): tests whether a need *forms*.
2. **Never-needy twin** (𝔇 clamped to 0): tests whether a formed need pulls at satiety.

### 1.5 Acting, satiation and Principle 6

Acting minimises J(a) = 𝔇(z_{t+1}(a)) + cost(a) through the world model. This is AK2's planner with AK2's innate hinge replaced by the learned field.

Satiation is structural. In the comfort set, ∇_a 𝔇 = 0 and need-driven acts stop. Absorbed intake is bounded by the leak, as in AK2 clause 2.

Principle 6 is kept by four clauses:
1. AK2's unsigned representation loss.
2. The field's target is margins of her body, never a function of his channels.
3. His channels enter 𝔇 only through x̂, and so only through the saturating hook.
4. The amortised critic, if any, is a sum of hinge heads (AK2 clause 3).

The anti-treadmill audit of AJ6 becomes a **prior** (CAJ2 §6.4 item 3): a penalty on the change of c_k between the fit on her history and the fit on a replay with his amplitude scaled down at equal π. This is not a reject rule.

---

## 2. Toy [al6]

**Body** (toy.py):
- E leaks 0.004 per step; her act "rest" restores 0.03.
- L takes Bernoulli shocks (p 0.1, +0.3) and clears at rate 0.03(1 + 3gB). An answered bid also soothes it (−0.05g).
- B decays at 0.95 per step and is charged 0.2·(1 − e^{−4·amp}) by the hook.
- The hook fires when he answers on the step after her bid.
- Graded margins: [0.2 − E]₊, [L − 0.8]₊, and lon·[0.15 − B]₊.

**Partners:**
- co-regulating: answers a bid with probability 0.8;
- control: answers at the same marginal rate, independent of her bids.

**Bodies:**
- normal: g = 1, lon = 1;
- body twin: g = 0, lon = 0.

**Training:**
- Babbling: 30,000 steps of random acts (bid 0.3, rest 0.15).
- World model, trained by gradient descent (Adam, 3,000 steps): a 12-step observation window → MLP (72 → 32 → 12, tanh) → z, with two heads:
  - the contingency π(z) (logistic, on bid steps);
  - x̂_{t+40}(z).
- A body model, learned by least squares from the babble data, for imagined rollouts.
- The need field: K_max = 6 hinge units, fitted by gradient descent on lived margins plus imagined withdrawals (H = 40).

### 2.1 What the latent learned

| Partner | π(z) on bid steps, 5 seeds |
|---|---|
| co-regulating | 0.79–0.82 |
| control | 0.22–0.26 |

The latent learns the partner's contingency on her own act, as in AK2. The hook's true rates are 0.8 and ≈ 0.24. This is the only clean result.

### 2.2 Does the bond need emerge only with co-regulation? [emerge.py, 5 seeds per row] **No, not in this toy.**

The bond share is β_him as a share of the withdrawn deficit. Bond units are units with ≥ 5 % of the field's mass and s_k > 0.5.

| Condition | bond share by seed | bond units by seed |
|---|---|---|
| A: co-regulating partner, normal body | 0.97, −0.45, −0.54, 0.21, 0.94 | 1, 0, 1, 2, 1 |
| B: control partner, normal body | 0.73, 0.62, 0.01, 0.85, −0.19 | 3, 2, 0, 1, 0 |
| C: co-regulating partner, body twin | 0.35, 0.08, 0.03, −0.18, −0.07 | 1, 1, 2, 1, 1 |
| D: control partner, body twin | 0.79, −0.38, −0.94, −0.09, 0.18 | 2, 3, 2, 1, 1 |

**Failed (F1):** no separation between conditions.

Negative shares mean the fitted field ranks the *withdrawn* forecast as less needy. This is the hinge fit's instability: random unit directions, few margin events in a well-fed babble (chk.py: lived load and buffer margins ≈ 0 with the co-regulating partner), and imagined and lived targets on different scales (lived E-margin sums 6.4, imagined 0.7, because the body model's rollout is too optimistic about energy).

The control partner also feeds B at chance through the hook, so the normal body with a control partner really does have a partner-related B need. Part of row B is the hook, not the fit. In the design the hook is contingency-gated (§1.1). In the toy it is not.

### 2.3 Living phase [live.py, seed 0, 8 days × 400 steps; nightly refit on the last 3 days]

| Arm | bids per 100 by day | damage per 1,000 by day | mean B |
|---|---|---|---|
| fixed gauges (strongest simple baseline: hinges on forecast E, L, B, weight 1) | 100 every day | 752 every day | 1.46 |
| learned field, refit on lived data only | 99, 78, 75, **3.8**, 35, 21, 10, 10 | 752, 755, 788, **952**, 40, 92, 382, 270 | 1.47 → **0.14** → 1.03 → 0.30 |
| learned field, lived + imagined withdrawals | 99, 14, 35, 36, 34, 42, 42, 41 | 752, 888, 755, 752, 752, 752, 752, 510 | 1.47 → 0.39 → 1.0–1.27 |
| never-needy twin (𝔇 ≡ 0; 4 days) | 0, 0, 1.5, 1.8 (habit) | 968 → 910 | 0.01–0.06 |
| imagined arm, his amplitude ×3 (4 days) | 99, 13, 32, 34 | 752, 908, 758, 752 | as amplitude ×1 within ±2 bids |

**What this shows:**
- **CAJ3's fading cycle reproduces on lived-only refits:**
  - bids fall from 75 to 3.8 per 100 on day 3, B falls to 0.14, and damage peaks;
  - the need is then relearned (35 bids on day 4);
  - it falls again (10 per 100 on days 6–7).
- **With imagined withdrawals, after the first night the bond pull settles:**
  - bids 34–42 per 100 on days 2–7, with no second collapse;
  - B stays at 1.0–1.27.

  That is the direction the slot asked for, on one seed. It is not significant.
- **His expressiveness has no lever:** amplitude ×3 changes bids by ≤ 2 per 100. The hook saturates, so this is by construction.
- **The never-needy twin makes no need-driven bids.**

**What failed:**
- **(F2) The living phase fails.** Damage is 752 per 1,000 in every arm. This is energy starvation: in the toy bidding and resting are exclusive acts, and the one-step planner on a 40-step rollout overvalues bids (fixed gauges bid on 100 % of steps, the learned field on 35–42 %). The learned arm beats the gauge arm on bids and matches it on damage. Neither is viable.
- **(F3) The learned field is not shown to beat fixed gauges on viability.** It beats them only on not over-bidding, and on one seed.
- **(F4) Bond-unit separation (§2.2) fails.**
- **(F5) The imagined-withdrawal benefit rests on one seed;** the run was cut short for time.

**The repairs, each toward learning:**
1. Learn the hinge directions from an initialisation on the body axes, with an ARD evidence criterion and a permutation null across bodies (CAJ1). Random unit directions are the main instability.
2. Calibrate the body model's rollouts against lived margins before mixing them as targets. This is a learned scale per channel (one regression), not a constant.
3. Gate the hook by π(z) (the design), so a control partner does not feed B by chance.
4. Use a multi-step planner with common random numbers (CAJ2), or an amortised hinge critic, so energy and bond are traded across the rollout and not one step at a time.
5. Run 10+ seeds per arm, with the gauge weights calibrated on the babble data (a strongest calibrated baseline, as the round asks). My gauges were not calibrated.

---

## 3. Learned against fixed

| Learned | Fixed comparison | Result |
|---|---|---|
| contingency π(z) from the latent | none needed | separates the partners (0.80 against 0.24), 5/5 seeds |
| need field (directions, set-points, weights) | fixed gauges on forecast E, L, B | not better on damage (both 752 per 1,000); fewer futile bids (35–42 against 100 per 100); **not shown** |
| imagined-withdrawal refit | lived-only refit | no collapse after night 1 against a collapse to 3.8 bids per 100 with B 0.14; one seed |
| bond with him as a do-quantity | AJ6's channel-share rule | neither separates conditions in this toy |

---

## 4. Hand-set table

| # | Value | Setting (toy / design) | Learnable? |
|---|---|---|---|
| 1 | body channels and physics (leaks, act effects, clearance law) | toy ≈ 10 values; design ≈ 15 | body, not mind; leaks are identifiable from her logs |
| 2 | viability edges, including the loneliness edge b_lo | 3 / ≈ 6 | no (innate by principle); b_lo is the one social constant |
| 3 | hook: form, saturation gain, charge size, answer window | 1 form + 3 | the gain and size partly, from her logs; the window → AK2's learned lag kernel |
| 4 | satiable hinge form, K_max | form + 1 | K itself → ARD |
| 5 | horizon set 𝒯 (toy: H = 40) | 1 / 3 | weights over τ learned (AJ6's γ_τ) |
| 6 | L1 weight ρ | 1 | empirical Bayes / ARD |
| 7 | unit thresholds (5 % mass, s_k > 0.5) | 2 | test parameters → permutation null |
| 8 | act cost and habit rate in the planner | 2 | cost → body energy; habit → learned |
| 9 | refit window (3 days) and mix ratio of imagined to lived data (1:1) | 2 | the ratio by held-out likelihood of lived margins |
| 10 | world-model sizes and optimiser settings | ≈ 6 | numerical |
| 11 | anti-treadmill prior strength | 1 | empirical Bayes |

**Count:**
- Own values: about **30**. Of these:
  - **≈ 16–21 are body, viability and hook physics**;
  - **0 are set-points, bands or need weights**.
- Rules: **1** (the hook).

AJ6's LP reject rule and audit reject rule are both replaced by priors.

---

## 5. Sixth-decision stance

The boldest version is taken: needs are regions of a learned world model's latent, defined through its forecast of her own body. They are fitted to graded margins and to the model's own imagined withdrawals. Bond-likeness is a counterfactual derivative of the world model. The only innate social element is a loneliness edge. The equations are in §1.2–1.5.

The toy does not yet show:
- the selective emergence;
- a viable living phase;
- an advantage over gauges on damage.

It shows:
- the latent learning contingency;
- a direction on the fading problem;
- no amplitude lever;
- a silent never-needy twin.

---

## 6. The ten designer items

1. **State.** AK2's z (D ≈ 1024, SSM over the joint stream, efference-masked JEPA). Two added heads: forecast body x̂_τ (≈ 3P × |𝒯| outputs) and contingency π. Raw body x (P ≈ 5). The learned field {a_k, c_k, β_jk} with K_max ≈ 16.
   - **Innate:** §1.1.
   - **Learned:** everything else, from Seamless (the trunk, and a population prior on the field through listener settling) and from her life (the field's posterior, nightly).
2. **Emotion as regions.** The sublevel and superlevel sets of 𝔇 and of β_him over z, crossed with AK2's κ and η:
   - longing: 𝔇 high, β_him high, π high, he absent;
   - loneliness: the loneliness margin forecast high, β_him ≈ 0 for every present partner;
   - the comfort of a met bond: in the comfort set, β_him high.

   Valence is read as −d𝔇/dt over learned needs. The regions are shown to be affective by AK2's tests (ablating the direction changes acts; probe R² on her body).
3. **Reading him through her body.** As AK2: one encoder with weight sharing across self and other on Seamless. His regulation modes are her field applied to his stream through the inverse model. The population field prior is learned from listeners' failure-to-settle events (a learned recovery time per person).
4. **Needs as structure.** §1.3–1.4. Satiation is the comfort set, by form. Intake is only while present (hook). The per-person baseline is κ̄ in the hook gate. Nothing learned targets his expressions (§1.5). Own-voice echo is masked (AK2's efference mask). The bond with each partner is a do-quantity per person region of z.
5. **Learning by living.**
   - **Online:** z and π. The field is fixed during a conversation.
   - **Nightly:** refit of the field on lived margins plus imagined withdrawals, with the anti-treadmill prior.
   - **Stability:**
     - the field is warm-started;
     - imagined withdrawals keep met needs identified;
     - the trunk's consolidation (AK2/AL1) keeps the forecast heads, measured by GEM BWT on comfort-set drift.
6. **Outputs.** Unchanged from the trunk: learned readouts to face, voice and timing. Claude never sees 𝔇, β_him, s_k or any unit index (Principle 4); the field reaches Claude only through the trunk's coupling layer (AL4).
7. **GPU training on Seamless.**
   - The trunk (AK2: 8–12 A100-h, $15–25 a run).
   - The forecast-body heads trained on listener settling proxies: +2 A100-h.
   - The population field prior with ARD: 3–5 A100-h on one A100 (≈ $1.79/h).
   - **One run ≈ $30–40; a sweep of 8** (horizon sets, ARD prior, imagined-to-lived ratio) **≈ $300.**
8. **M1 inference.**
   - 𝔇 and its gradient: K ≤ 16 hinges over ≈ 30 forecast dims, ≈ 10⁴ FLOP.
   - The forecast heads are one extra linear readout of g_φ.
   - Planning adds one rollout pass per candidate act, sharing AK2's planner budget (2.6 GFLOP per step at batch 8, still to be measured).
   - The nightly refit with imagined rollouts takes tens of minutes on the M1 GPU.
   - **Within the trunk's < 0.5 GB and 5–15 ms per step (estimate).**
9. **Evaluation.**
   - The trunk's benchmarks.
   - On Seamless, held out by person: does the learned field prior predict listeners' failure-to-settle after a partner stops answering better than fixed gauges?
   - The toy protocol of §2 with the repairs: 10+ seeds, four conditions, both twins, a calibrated gauge baseline, intake across amplitude and contingency.
   - Long-horizon: comfort-set drift across one person's Seamless sessions (BWT).
10. **What is open.**
    - The toy's failures F1–F5.
    - Whether the imagined-withdrawal data can be trusted when the world model is wrong about withdrawal. A model that underestimates his importance makes the need fade faster.
    - Whether recall of answered episodes may feed B (the operator question carried from AJ6).
    - Gratitude has no unit here.
    - The loneliness edge b_lo is the single social constant, and its value sets how needy every body is.
    - Seamless has no interoception, so the population prior rests on a hand-chosen settling proxy.
    - Needs that never threaten viability (play, curiosity) cannot be expressed.

**Failed checks (own): 5** (F1–F5).
