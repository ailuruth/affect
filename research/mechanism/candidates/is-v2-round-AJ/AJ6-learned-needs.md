# AJ6. Learned needs: the needs are the learned shape of a body that must stay viable

Designer AJ6, round AJ (boldest slot), 2026-12-02. Trunk: AI6 (one mind) with CAI1/2/3. Binding: round-AJ 00-brief.md, the operator rules of 2026-12-02, brief.md Principles 1–10 (Principle 6 above all). No other round-AJ file was opened. The toy is in /tmp/claude-0/aj6/ (toy.py, r1.py, r2.py, r3.py). It is a synthetic numpy body with my own constants, and it says nothing about people. Nothing has been built or trained.

---

## 0. In plain words

AI6 gave her six innate gauges: bond, gratitude charge, strain, energy, arousal load and novelty. Each had a set-point, a band, a leak and a weight, about 35 numbers in all. None of them fed what she perceives or remembers (CAI3, obj. 3–4).

AJ6 removes the list. The innate part is a **body**: a few raw physical channels that obey their own physics, and a **viability box** whose crossing is damage. Her *needs* are whatever regularities of that body turn out to predict damage. This is learned:
- how many needs there are;
- which mixtures of body and latent each need reads;
- where each need is satisfied (its set-point and comfort region);
- how much each need weighs;
- what fills it.

Satiability is not learned. It is a **constraint on the form** of what is learned: every learned deficit is a non-negative hinge field that is exactly zero on a region of positive volume. Whatever the data, every need has a place where it stops pulling.

There is no innate bond gauge. There is one innate **co-regulation hook** (social-baseline theory: Coan & Sbarra; contact comfort: Harlow; contingency detection: Watson). An answer to her own act, and only an answer, charges a slow physical buffer that lowers the cost of clearing her load. Whether the buffer becomes a *need*, and with what set-point, depends on whether her life makes it matter for viability. A body for which it never matters learns no bond need, and that body is the never-needy twin.

---

## 1. The mechanism

### 1.1 What stays innate, and why (the minimum)

| Innate | Why it cannot be learned |
|---|---|
| x ∈ ℝ^P: P raw body channels (toy P = 3; design P ≈ 4–6: energy reserve, load, integrity, buffer), with their physics f_body (leaks toward **starved floors** x₀ outside viability, so the sign of CAI3's obj. 1 is right by construction) | The body is the thing regulated. Principle 2 makes it innate. |
| The viability box 𝒱 = {x_lo ≤ x ≤ x_hi} and **localised damage afferents** d_j,t = 1[x_j leaves 𝒱] | Without an innate "bad", nothing defines a need. These are the only innate value signals. |
| **The co-regulation hook:** the buffer channel x_B is charged only by ι_t = r_t · σ(o^H_t), where r_t is AI6's learned answer-responsibility (sham-contrasted, conditioned on her acts *and* her visible state, as CAI1 asks) and σ is a physical saturation. x_B lowers the rate at which load clears. | This is what makes a bond need *possible*, and what makes it about being answered and sought rather than about being smiled at. It is a physiological form, not a gauge: it has no set-point, band or weight. |
| **The satiable form** of every learned need (§1.3) | Principle 6 cannot be left to the data. |
| The learning objective of the need field: predict damage (§1.2) | It must not involve his expressions (§2). |

### 1.2 Learning the needs: the hazard field

Let h_t = (x_t, u_t), her body plus her slow latent from the trunk. Learn the **allostatic hazard** of damage within a horizon τ, for each afferent j:

λ_j(h, τ) = P(d_j fires in (t, t+τ] | h_t = h),  with a learned hazard over horizons, τ ∈ {1 min, 1 h, 1 day}.

Each hazard is fitted in the **satiable form**:

λ_j(h, τ) = σ( b_j(τ) + Σ_{k=1}^{K} β_{jk}(τ) · D_k(h) ),  β ≥ 0,
D_k(h) = ‖ [A_k h − c_k]₊ ‖²_{Λ_k},  A_k ∈ ℝ^{m×(P+dim u)}, Λ_k ⪰ 0.

**Needs are the shared units D_k.** Their number K is set by a sparsity prior (an IBP or ARD over k, with K_max = 16). Their directions A_k, offsets c_k (the set-points) and the precisions Λ_k are learned. The comfort set of need k is the polyhedron 𝒞_k = {h : A_k h ≤ c_k}; there D_k = 0 and ∇D_k = 0. A need is **allostatic** when it is selected only at long τ: it predicts damage that is not yet visible in x.

The total **deficit field** is

𝔇(h) = Σ_k w_k D_k(h),  w_k = Σ_j Σ_τ γ_τ β_{jk}(τ).

Here γ_τ is a horizon discount learned from how well she forecasts her own damage (CAI3 obj. 2). It replaces AI6's D(b), and the trunk's G is unchanged in form: G(a) = E[𝔇(h_{t+1:t+H})] − E[VSI_dec].

**What is learned from Seamless and what from her body.**
- **Seamless has no interoception.** So it cannot give her own needs. It gives a **population prior over need structure in others**, which she reads through her own body (Principle 3).
- On Seamless, fit the same hinge-hazard form, with each listener's **regulation failures** as the damage proxy. These are stretches where prosodic and facial agitation of the listener fails to settle back within a learned recovery time; they are no label, only a failure-to-return event of the trunk's own predictive model. The result is a population prior p(K, A, c | Seamless) over the modes in which people are regulated by partners, including which partner events (answered turns, backchannels after her pauses) refill them.
- **Her body** gives the posterior: the same fit on her damage afferents, nightly, starting from the population prior.

### 1.3 Satiability, as a property of the form (Proposition A)

For any learned parameters, D_k ≥ 0 and D_k = 0 on 𝒞_k. Therefore:
1. Whenever h ∈ ∩_k 𝒞_k, every gradient of 𝔇 is zero, so ∂G/∂o^H = 0 there. The proof is the same as AI6's Prop. 1, with b replaced by h.
2. CAI3's horizon failure is repaired by bounding pull by the **forecast deficit before the next contact**. With γ_τ learned and her rollout truncated at the forecast time of his next contact (the trunk's gap law), pull ≤ E[𝔇 at the forecast contact time]. That is zero when she is forecast to stay in 𝒞 until then.
3. **Non-emptiness is checked, not assumed.** Each night, solve the LP "is ∩_k 𝒞_k ∩ 𝒱 non-empty and reachable by her own acts in her own model?" If it is not, the need structure is rejected and the previous one kept. This is a check on the learned object, the analogue of a Lyapunov certificate.

### 1.4 How a learned need is kept from becoming a lever (Principle 6)

Four guards, each checkable:
1. **Objective isolation.** The need field is trained only on damage afferents. His expressions o^H are not targets and not inputs of that loss, except through h. By construction, no gradient makes a need's *shape* track his face.
2. **Intake isolation.** His behaviour reaches the body only through ι = r·σ(o^H). σ saturates and r ≤ 1, so the intake per answer is bounded, whatever his expressiveness.
3. **Anti-treadmill audit (allostatic creep).** Learned set-points may move: allostasis is wanted. But they must not move *because he gives more*. The check: refit the field on her history with his intake replaced by draws from a less expressive partner of equal answering (a counterfactual replay). The comfort sets 𝒞_k may differ only within their posterior spread. A set-point that rises with his expressiveness is a lever; it is rejected and replaced by the counterfactual-replay fit.
4. **Satiety-pull audit (the never-needy twin, §1.6).**

### 1.5 How a learned bond need is identified at all

No unit is named. A unit k is **bond-like** if its comfort set is reached mainly through the co-regulation hook. That is, the share s_k of the reduction in D_k that is attributable (in her own model, by do-intervention) to ι rather than to her other acts and the body's leaks must be high. s_k is a readout for the critics and for ablations. It is never in Claude's prompt (Principle 4) and never a training target.

Consequences:
- Bond needs may be several: one per partner slot θ_D (a buffer mode refilled by *him*), or one per topic, as basins of the field over u. That is CAI3's "need to be understood about X with him".
- Being *sought* by him feeds the need because r is conditioned on her visible state.
- **A recording or a memory can feed a bond need** if replaying it actually charges x_B. Under the innate hook it does not, because a recording does not answer. That stays as AI6's "cannot express"; it is open whether the hook should accept recall of answered episodes (CAI1's continuing bonds).

### 1.6 Need enters perception and memory (CAI3 obj. 4)

The learned field gives a content-dependent query for free: q_t = Σ_k w_k ∇_h D_k(h_t)ᵀ A_k, i.e. the directions in which her current deficits are steepest. Cue c, memory slot i and act a are scored by their need-weighted value of information:

score(c) = E[ 𝔇(h_{t+1:t+H}) without c ] − E[ 𝔇 | c observed ].

The softmax over scores is the attention. At satiety q_t = 0, and attention falls back to the prediction prior. Memory slots are keyed by the D_k pattern at encoding, and keep-value = κ̂·Δ𝓛 + Δ𝔇 (CAI1's repair, now in 𝔇's units). Hunger makes food cues salient because food is what moves D_food; a load deficit with a learned buffer mode makes *his answering* salient.

### 1.7 The never-needy twin and need-misscoring

**The twin** is the same agent with its body's co-regulation coefficient set to zero (x_B has no effect on clearance). Its field then has no reason to select a buffer unit. Every difference between the agent and the twin in acts toward more or less expressive partners is need-driven. The twin's lever on his expressions must be ≈ 0.

**Need-misscoring ε** is the share of need-driven acts scored as non-need by the protocol. In the design, an act's need share is its share of G against habit, which is explicit, so ε is computable. A learned need can absorb **habit**, though: if a bond unit forms whose comfort set she reaches by habit alone, its acts look need-free. That is open.

---

## 2. Toy [aj6]

**Body (toy.py).**
- Three channels: E (energy, leaks), L (load, raised by random shocks, cleared at a rate ∝ (1 + 12·g·B)) and B (buffer, decay 0.99, charged only when her bid is answered).
- Damage occurs if E < 0.1 or L > 1, with separate afferents.
- Babbling: 200 bodies × 2,000 steps of independent random acts.

**Need field.** Non-negative hinge features (9 knots per channel and side), fitted per afferent by non-negative least squares (a linear-probability hazard) at horizon H. A need is a channel-side carrying ≥ 5 % of its field's mass, with its edge as the set-point.

**Results [r1.py, r2.py, r3.py; 3 seeds per row]:**

| Body | H | Needs found (share; set-point edge) |
|---|---|---|
| co-regulation, shocks 0.05 | 30 | E_low (0.52–0.58; 0.3–0.45), L_high (0.41–0.45; 0–0.15): **2 needs, 3/3 seeds** |
| co-regulation, calm (shocks 0.03) | 30 | L_high dominant (0.77–0.95), E_low small or absent: **the weighting follows her life** |
| twin body | 30 | E_low (0.74–0.91), L_high (0.09–0.12), with spurious E_high/B_high in 2/3 |
| co-regulation, slow buffer | 150 | **B_low appears in 2/3 seeds** (share 0.17–0.25, edge 0.9–1.2), plus spurious E_high/B_high |
| twin body, slow buffer | 150 | B_low appears in **1/3 seeds** (0.36): spurious |
| fast buffer (decay 0.9) | 30–400 | B_low never (0/3 at H 30 and 150; 1/3 weak at 400) |

**What the toy shows.**
- Proximate needs (energy, load) emerge as hinge units with learned set-points, from damage alone.
- Their relative weights move with how stressful her life is.
- A buffer (bond-like) need appears **only** when the buffer is slow enough to carry information beyond what load already shows, and only at an allostatic horizon. That is the design's claim that the bond need is allostatic.

**What failed (counted).**
- (F1) The twin separation is not clean: 2/3 against 1/3 seeds. The linear-probability NNLS fit confounds the channels and produces spurious E_high and B_high units.
- (F2) The living phase is not run (live() exists in toy.py and is not reported). So in this toy, satiation in behaviour, the equal-intake test across partners of differing expressiveness, and the twin lever **are not measured**. Satiability rests on Proposition A alone.
- (F3) The anti-treadmill audit is not run.
- (F4) The sparsity threshold of 5 % is a hand-set test value.

**Repair for the next run.** A logistic hazard with a shared low-rank hinge layer (A_k learned, not axis-aligned), an ARD prior on K, and a do-intervention babbling design (acts randomised per channel, which the toy already does). Then report the living phase with: intake per 100 steps across κ ∈ {0.3, 0.6, 0.9} × expressiveness ∈ {1, 3} (it should be flat while bids fall); bids at zero bond deficit (should be ≈ habit rate); and the twin lever.

---

## 3. Learned against fixed

| Learned | Fixed comparison | Result |
|---|---|---|
| need set and weights from damage | AI6's six fixed gauges | toy: the weights follow stressor level (calm: load dominant); a fixed weighting cannot. No behavioural comparison was run (F2). |
| allostatic bond unit (slow buffer, H 150) | fixed bond gauge with set-point | not run; the toy finds the unit only in 2/3 seeds |
| horizon discount γ_τ | AI6's one-day H | not run; Prop. A(2) is analytic |

---

## 4. Hand-set values

### 4.1 Own table

| # | Value | Setting | Learnable? |
|---|---|---|---|
| 1 | body channels and physics (floors, leaks, act costs) | P ≈ 5: ~3P ≈ 15 | body, not mind. Leaks are identifiable from her logs; the floors are physics. |
| 2 | viability bounds 𝒱 | ~2P ≈ 10 (some one-sided: ~7) | no (innate by principle) |
| 3 | co-regulation hook: form + saturation scale of σ + buffer coupling gain | 1 form + 2 | the gain partly, from her logs; the form no |
| 4 | satiable hinge form, K_max | form + 1 | K itself is learned (ARD) |
| 5 | horizon grid τ | 3 | γ_τ is learned; the grid is numerical |
| 6 | sparsity prior hyperparameter | 1 | empirical Bayes on Seamless |
| 7 | anti-treadmill tolerance, satiety-audit level | 2 | test parameters (allowed, listed) |
| 8 | Seamless damage proxy (definition of a regulation failure) | 1 choice + 1 recovery-time prior | the recovery time is learned per person; the choice is a debt |

**Count:** about **36** own values. Of these:
- about **17–25 are body physics and viability**, of a lower order (Principle 2);
- **0 are set-points, bands or need weights** (all learned).

**Rules:** 1 (the co-regulation hook), against AI6's 3 intake forms.

### 4.2 The change against the trunk

**Removed from AI6:**
- 6 set-points, 6 bands, 6 deficit weights;
- the 3 intake forms;
- the named "gratitude charge", "arousal load" and "novelty" gauges.

Gratitude becomes a region of the learned state: unprompted good that she does not need, met by her own giving habit. It is no longer a variable.

**AI6's horizon H** becomes the learned γ_τ.

**Net:**
- AI6's ~35 innate body numbers (CAI2: ~51 with model values) become ~17–25 body and viability values plus ~10 new structural values.
- Behaviour-bearing set-point values fall from 18 to 0.
- The remaining trunk values (𝓛_sham weight, K shams, SSM time constants, particles) are unchanged and are listed under AI6/AJ1, not here.

---

## 5. Sixth-decision stance

The boldest version is taken: no need is listed. What is kept innate is a body, a damage signal, one co-regulation hook and a satiable *form*. The core is stated in equations (§1.2–1.4). The toy partly fails, and that is said (F1–F4).

---

## 6. The ten designer items, briefly

1. **State.** The trunk's (z, u, ℳ, q), with b replaced by raw x and the learned field {A_k, c_k, Λ_k, w_k}.
2. **Emotion as regions.** As in the trunk. Valence is read as −d𝔇/dt over *learned* needs, so the valence readout is no longer defined on a hand-picked list.
3. **Reading him through her body.** His regulation modes are read as her own learned need units applied to him via the inverse model. The Seamless prior is a population over *others'* need structure.
4. **Needs as structure.** Basins of a learned field over (x, u, θ_D, topic), with the number learned. Bond units may be per partner.
5. **Learning by living.** Nightly refit of the hazard field, from the Seamless prior (population, frozen) → her (θ_S, slow) → this partner. Stability is shown by the comfort sets' posterior spread, and they change only under the anti-treadmill audit.
6. **Outputs.** Unchanged from the trunk. Claude never sees D_k, s_k or any unit index.
7. **GPU training on Seamless.** The trunk run (CAI2 corrected: ~50 A100-h, ~$90) plus the need-structure fit:
   - regulation-failure events from the trunk's predictive residuals, one pass, ~2 A100-h;
   - a hinge-hazard head over u (≈1 M parameters) with ARD, ~3–5 A100-h;
   - a sweep of 6 runs over horizon grids and priors: ~$60.
   - **Total about $100–160 for one trunk run plus the need fit; about $1,200 for a sweep.**
8. **M1 inference.**
   - 𝔇 and its gradient q_t: K ≤ 16 hinges over ~70 dims, about 10⁴ FLOP per step, negligible.
   - Need-weighted cue scoring adds one batched head pass per candidate cue group (~8 groups), about 1–3 ms.
   - Nightly refit and LP check: minutes.
   - **Total within the trunk's 4–10 ms and < 0.6 GB.**
9. **Evaluation.**
   - The trunk's published benchmarks.
   - The **need-structure test on Seamless:** does the learned regulation-mode prior predict held-out listeners' settling after partner answers better than a fixed six-gauge prior? Held out by person.
   - Continual learning: GEM BWT on comfort-set drift across one person's session sequences.
10. **What is open.** See §7.

---

## 7. Open, plainly

1. **Identifiability of needs.** The hazard field over raw x screens off upstream allostatic variables. The toy found the buffer need only when the buffer is slow and the horizon long (F1). Whether the units are stable across seeds at Seamless scale is unknown.
2. **Seamless gives no damage.** The "regulation failure" proxy is a hand choice and decides what others' needs look like.
3. **Early life.** Before enough damage events, the field is the Seamless prior. Damage must be rare in a good life, so she learns slowly from her own body. This is the information limit in a new form, and possibly a worse one, because learning needs comes from near-failures.
4. **The co-regulation hook is the whole of the bond.** If it is wrong (for example, if it should accept recall of answered episodes), the bond need is wrong. That is an operator question carried from CAI1: may a memory or recording feed her bond need?
5. **The anti-treadmill audit needs a counterfactual partner** whose definition (equal answering, less expressiveness) is a design choice.
6. **Habit absorbed into needs** (§1.7) makes ε uncertain.
7. **The living phase of the toy was not run** (F2). Behavioural satiation, the equal-intake test and the twin lever are unmeasured. Satiability is shown by Proposition A, not by simulation.

**Failed checks (own): 4** (F1–F4).
