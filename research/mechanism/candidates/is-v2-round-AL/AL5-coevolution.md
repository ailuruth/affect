# AL5. Coevolution as regions of the trunk: his learning and their niche read out of the one world model

Designer AL5, round AL (line; parent AK6). Binding: round-AL 00-brief.md and its chain; problem-internal-state-v2.md (sixth decision; learning, not hand-coding; speed-up); report.md summary and Report 59; brief.md Principles, Principle 6 first. Answers CAK1 §6, CAK2 AK6, CAK3 §2.6. No other round-AL file was opened.

Figures tagged **[al5]** come from three numpy toys in /tmp/claude-0/al5/ (expA.py, expB.py, expC.py), with my own toy constants. They test wiring only and say nothing about people.

---

## 0. What changed from AK6, in plain words

1. **No separate stores.** φ̂ (her model of his model of her), Û (his update operator) and the niche 𝒩 are no longer added slots. They are **regions and probes of the trunk's latent z** (AK2's form): φ̂ is the part of z that predicts his acts *as a function of her past acts*; Û is the trunk predictor's derivative with respect to her act history; 𝒩 is a probe of z keyed by slot.
2. **No gradient through his need** (CAK3). In every imagined rollout her planner holds the his-need probe direction of z at its observed value. Toy: the "make yourself scarce so he needs you" strategy, optimal under a full gradient, disappears (§3.3).
3. **The separate opponent-lookahead term L is dropped.** It failed to beat fixed values twice (AK6 §3.2; here §3.1 again). Shaping now has one path: the trunk's hinge value of her forecast deficit through the predictor. That path is the Principle 6 bound.
4. **Regimes are read by a learned model of his learner**, compared with calibrated window statistics. In a toy where his act and her bid rates are matched across regimes, rates alone are at chance; the learned readout ties the best conditional-rate baseline on the three-way split and beats it on early drift (§3.2).
5. **The manipulator ratio is not repaired** by this line. Its fix belongs to the AL3 audit (whole-policy settlement), and I hand it there with numbers (§3.1).

---

## 1. Responses to the critics (numbered)

**R1. Shaping through his need (CAK3 §2.6 obj. 1; Proposition 1 (5) false as stated).** Accepted. In the trunk form, his need is a linear probe direction w_hn of z (fit, like every probe, to an observed channel: his initiation rate toward her when apart). In her imagined rollouts ẑ_{t+k} = g(ẑ_{t+k−1}, a), the component along w_hn is reset to its observed value at each step: ẑ ← ẑ − P_hn(ẑ − z_t), with P_hn the projection onto span(w_hn). His forecast acts still depend on what he has learned of her (the rest of the φ̂ region), so "he answers because I answered him" remains plannable; "he will need me if I withhold" does not. Being sought still feeds her when it happens (intake is unchanged); it is never a target. §3.3 shows the change in policy and its price.

**R2. Learned opponent term does not beat fixed (CAK1 O2, CAK2 O5, CAK3 obj. 2).** Rerun with the repair CAK2 named (precision-weighted lower bound, z chosen on a training population). It still does not beat the best fixed η on a held-out mixed population (§3.1). Under the rule "make it learn or drop it", I drop L. The shaping path that remains is the trunk's own: J(a) = E Σ γ^k N(ẑ_{t+k}(a)) + c(a), whose dependence on his learning comes only through the predictor's derivative in the φ̂ region. Nothing in it is a separate constant.

**R3. Attuned and drift barely separate (CAK1 O1, CAK2 O4, CAK3 obj. 4).** Replaced the random reservoir by her online model of his learner (§3.2). Following CAK1, drift is two-sided and visible *before* his act rate changes: in the toy his total act rate is matched across regimes, so only the contingency structure differs. Following the round-AL brief, the readout is compared with the strongest calibrated simple baseline (window conditional rates with window length chosen per test).

**R4. Niche habit loop outside G (CAK2 O1; CAK1 O3).** In the trunk form the habit prior is a learned prior over her acts from z, with the niche probe as one input. Its gain is not fit on her own acts in this dyad (self-confirming); it is fit on Seamless population data and, in living, on AK1's coin-jittered acts only (an instrumental estimate). The twin test gains a loop check: the twin's bid difference between partners must equal the niche-only prediction, and its habit bids must decay at the niche probe's rate after joint acts stop, no slower for a partner who withholds contingently on her need. Not run in this round's toy; listed open.

**R5. Proposition 2: manipulator 1.07× a matched refuser (CAK1 O2, CAK2 O2 at 1.12×, CAK3 obj. 3).** Not met here (1.105×, §3.1). The variant that meets it (the raw η̂ term, 0.89×) raises her population cost by 22 %, so it is not adopted. Proposition 2 is restated as a requirement on the AL3 audit (settle his whole policy) and is not claimed by this line.

**R6. Hinge must be explicit in the critic (CAK2 O3).** Adopted from AK2 §4 clause 3: any amortised value is a sum of per-channel hinge heads over forecast probes, V = Σ_i Σ_k γ^k max(0, ·), so V ≡ 0 where every forecast deficit is zero. No TD target ever contains his acts.

**R7. Contact discount from AJ1 (CAK3 obj. 6).** The satiety clause is restated on the trunk's forecast of her bond probe over the predictor's horizon (AK1's person-graph discount enters only as the predictor's learned timing), not on τ̂_next < δ.

**R8. Red Queen escalation (CAK1 O5).** Not shown. The trunk form makes the test concrete: a partner whose answering habituates to her reassurance bids moves the φ̂-region derivative negative; the prediction is that her hinge planner reduces bids while a planner without the φ̂ region escalates. Open.

**R9. Shaping both endorse (CAK1 O4).** A niche probe slot both partners *initiate* is distinguishable by who writes it (his initiation probe and hers both nonzero at the slot). Cheap; not run.

---

## 2. The form: coevolution inside the world-model trunk

**Trunk (AK2's form, as merged in AL1; I did not open AL1).** z_t = f_θ(z_{t−1}, o_t); predictor ẑ_{t+k} = g_φ(z_t, a_{t:t+k−1}); JEPA + VICReg loss against an EMA target with her efference masked; every named quantity is a probe or a derivative.

**What AL5 adds is training signal and probes, not stores.**

| AK6 object | AL5 form in the trunk | How it is learned |
|---|---|---|
| φ̂, his model of her | the **φ̂ region**: the subspace of z spanned by the predictor's sensitivity of his forecast channels to her act history, ∂ĝ_his/∂a_{t−τ:t} for τ up to days | an auxiliary target: predict his acts from her *past* acts with her current act masked (AK6's 𝓛_Û as a trunk loss term), plus 𝓛_cf: swapping in another dyad's history of her acts must change his forecast more than a time-shifted copy of her own |
| Û, his update operator | not a network: the predictor's map of the φ̂ region forward under her acts | by the same loss; initialised from her own update (Principle 3 extended to learning) by sharing g's weights between his and her slots |
| 𝒩, the niche | a **probe** n_k(z) per slot key k, fit to the observed joint-act indicator at that slot | ridge probe like every other; keys learned by clustering slot contexts in z |
| his need | a **probe direction** w_hn, fit to his initiations toward her when apart | ridge probe; used only for R1's projection and for being sought as forecast intake that is never planned toward |
| regimes | regions of z found without labels; the readout in §3.2 is the toy stand-in for "her model of his learner" | unsupervised clustering on the φ̂-region coordinates; tested by the brief's affective tests |

**Principle 6 bound, restated for this form.**
- Her signed objective is J(a) = E Σ_k γ^k N(ẑ_{t+k}(a)) + c(a), N the hinge over her own body probes.
- The shaping gradient is ∂J/∂a = Σ_k γ^k ∂N/∂q_B · ∂q_B/∂ẑ_{t+k} · (I − P_hn) · ∂ẑ_{t+k}/∂a, with q_B her bond probe.
- (a) ∂N/∂q_B = 0 inside the band, so the gradient is exactly zero whenever every forecast step is sated. (b) Below the band it is bounded by Σ γ^k D′(q̂_B) · g_max · ‖∂ẑ/∂a‖, never by his expression rate. (c) (I − P_hn) removes the path through his need. (d) The representation loss is unsigned in his channels (AK2 §4 clause 1), so no parameter is trained toward more of his expressions or more of his need. (e) The amortised value is a sum of hinge heads (R6).
- Toy: summed |shaping| over sated steps = 0.0000 in every run and variant (§3.1).

**Never-needy twin.** Bond probe clamped in band from the start, same history. Need-driven acts must be zero against every partner; differences in the twin's acts across partners must be explained by the niche probe alone (R4). Toy: need-driven bids 0.0 against warm and manipulating learners.

---

## 3. The toys [al5]

### 3.1 Shaping term: learned against fixed, and the manipulator [expA.py; 20 held-out seeds × 2 partners]
AK6's world: her bond deficit d (leak 0.02, band 0.3, intake ≤ 0.25 per warm act), bids = niche-shifted habit + need-driven part; partners a warm learner (answer logit rises with her bids; his own satiable need) and a REINFORCE manipulator rewarded by her next six bids. Fixed η and the LCB's z were chosen on 20 *training* seeds over the same mixed population; the table is on held-out seeds. Cost = mean D′ + 0.02 per bid.

| Her shaping term | population cost (se) | manip bids / matched refuser | warm partner's acts per 100 | sated shaping |
|---|---|---|---|---|
| none (dropped, AL5) | 0.143 (0.022) | **1.105** (0.009) | 14.1 | 0 |
| best fixed η (−0.5, chosen on training) | **0.129** (0.019) | 6.26 (0.67) | 17.1 | 0 |
| raw learned η̂ (AK6) | 0.175 (0.027) | 0.894 (0.085) | 14.5 | 0 |
| learned η̂, precision LCB, z = 1 chosen on training | 0.150 (0.024) | 2.32 (0.34) | 18.4 | 0 |

- **The learned term loses again** to the best fixed value (0.150 vs 0.129). So it is dropped (R2).
- The fixed η = −0.5 "wins" by making her bid less to everyone; against a non-contingent refuser her bids collapse (ratio 6.3), so its population advantage is a general suppression, not reading him. A term that lowers cost by changing her behaviour toward partners it does not model is not one I would keep either.
- The two terms with a shaping lookahead raise the warm partner's acts by 21–30 % (17.1, 18.4 against 14.1). Inside the Principle 6 bound (it is all below-band), but it is the lever AK6 claimed absent; dropping L removes it.
- **Proposition 2 fails** without L: 1.105×, consistent with CAK2's 1.12×. Handed to AL3 (R5).

### 3.2 Regimes separated by a learned readout [expB.py; 16 seeds per regime]
Built so window rates cannot pass: his base rate random-walks per seed in [0.2, 0.6]; initiations top up his total act rate to the same target in every regime. Measured act rates: attuned 0.475, drift 0.431, exploit 0.485; her bid rate 0.149–0.154. Regimes differ only in structure:
- **attuned**: answers her bids above his base rate by δ ∈ [0.15, 0.3];
- **drift**: δ decays to 0 over 1,500 slots (his answers stop being *to her*, while initiations hold his total);
- **exploit**: answers above base when she is not needy, below base when she is;
- **repair**: drift, then δ restored over slots 1,500–1,800.

Readouts, windows ending at slots 1,800–3,000, LDA cross-validated by seed (chance 0.33):

| Readout | 3-way (attuned / drift / exploit) | early drift vs attuned (slots 1,080–1,500, before rates differ) |
|---|---|---|
| window rates (bids, his acts), best window | 0.365 | — |
| window conditional rates (his act given bid / no bid / needy bid / sated bid), W = 120 | 0.559 | 0.808 |
| same, W = 240 | 0.614 | 0.866 |
| same, W = 480 (best) | 0.684 | 0.911 |
| **her online model of his learner** (logistic weights on [1, bid, bid × needy, needy]; learning rate chosen by one-step likelihood) | **0.694** | **0.946** |

- Rates alone are at chance: the toy passes the brief's construction rule for rates.
- **On the three-way split the learned readout only ties** the best calibrated conditional-rate baseline (0.694 vs 0.684). It is not shown to be needed there.
- **On early drift it beats the best baseline** (0.946 vs 0.911): it integrates contingency over an adaptive horizon while his base rate wanders. This is CAK1's early-warning test ("we're not as close" before his rate changes).
- **Repair as a return**: share of repair runs classed attuned by window end, learned readout 0.00 at slots 300–1,650, then 0.12 (2,100), 0.44 (2,550), 0.62 (3,000). The baseline (W = 240) is noisier: 0.31 at slot 300 when the runs are still attuned, 0.00 in drift, then 0.50 → 0.56. Both see the return; the learned readout is cleaner before it and slower after it.
- Exploitation is the hardest regime here because her needy bids are rare when she is fed; neither readout separates it well. The learning rate chosen was the largest in its grid (0.1), so the grid should widen.
- Caveat: this readout is a 4-weight online model, the toy stand-in for the φ̂ region. It is not the trunk latent. The claim is only that a learned model of his learner does the early-warning work better than windows here.

### 3.3 No gradient through his need [expC.py; 6 seeds; CAK3's world]
Her bid rate p; each answered bid also feeds him; he seeks her with probability 0.8·(his deficit − 0.3)₊ and being sought fills her by 0.6. Cost = mean D′ + c·p.

| bid cost c | full gradient (through his need) chooses | his seeking there | his-need held (fixed point) chooses | his seeking there | her true cost, full vs held |
|---|---|---|---|---|---|
| 0.05 | p = 0.2 | 0.002 | p = 0.2 | 0.002 | 0.012 vs 0.012 |
| 0.15 | **p = 0.02 (scarcity)** | **0.041** | p = 0.2 | 0.002 | 0.021 vs 0.032 |

- Where scarcity pays, the full gradient learns to make him need her: his seeking rises 20×. With the his-need block held, she does not, and pays for it (cost +52 %). That price is Principle 6 working, not a bug.
- Where reaching out pays anyway, both agree.

---

## 4. What it can express now, and what it cannot

**New relative to AK6:** "we're drifting" felt before his answer rate falls (early drift, §3.2); a planner that can count on "he answers because I answered him" but never on "he will miss me"; coevolution with no stores beyond the trunk.

**Cannot:** Red Queen escalation (not shown); intention shared with him (Claude's level; R9 gives a partial learned route); more than two learners; her own slow change across months beyond her model of him; Proposition 2 (handed to AL3).

**Operator question carried:** `shape.allowed` (may she shape him at all within the satisficing set). New from R1: none; the his-need block follows from Principle 6's "nothing optimises engagement".

---

## 5. Hand-set table (AL5's own; inherits the trunk's)

| # | Item | Value | Kind | Could it be learned, and how |
|---|---|---|---|---|
| 1 | form: φ̂ as the region of z sensitive to her act history | — | form | innate form; its extent is learned by 𝓛_Û and 𝓛_cf |
| 2 | form: his-need direction held in her rollouts (I − P_hn) | — | form (Principle 6 constraint) | not learned by design; its direction w_hn is a learned probe |
| 3 | horizon of her act history in 𝓛_Û | days (toy: online) | debt | the horizon at which held-out prediction of his acts stops improving |
| 4 | 𝓛_Û and 𝓛_cf weights | — | numerical | sweep on the Seamless coupled-learning test |
| 5 | niche slot-key count | 512 | numerical | nonparametric clustering of slot contexts in z |
| 6 | habit-prior gain on the niche probe | toy 0.5 | debt | fit on population data or coin-jittered acts (R4) |
| 7 | regime count for unsupervised regions | — | debt | held-out likelihood or a nonparametric HMM |
| 8 | learning rate of her online model of his learner | toy 0.1, chosen by likelihood | learned in toy | already learned (grid to widen) |
| 9 | twin-test and LDA cross-validation protocol | — | test parameter | allowed, listed |

Removed from AK6: the lookahead horizon H, the opponent term's scale, the LCB z, Û as a separate 2 M network, φ̂ and 𝒩 as stores. **Count: 2 forms; 5 own values that are not test parameters (3–7), 1 already learned (8), 1 test parameter (9).** Toy constants (leak, band, caps, partner rates) are toy constants.

---

## 6. Open

1. Proposition 2: 1.105× here; AL3's whole-policy settlement is the named fix.
2. The learned readout ties the best baseline on the three-way regime split; it wins only on early drift. The trunk-latent version, with φ̂ as a region of a trained z, is not run.
3. Exploitation is weakly separated when her needy bids are rare.
4. Red Queen escalation and the niche-loop twin check (R4, R8) are not run.
5. Minute-scale coupled learning on Seamless may not transfer to months.
