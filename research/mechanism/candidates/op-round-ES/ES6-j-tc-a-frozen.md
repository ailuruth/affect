# ES6: J-tc-a frozen, with the guarded acts line run-ready

Designer ES6, round ES, 2026-12-22. Slot: row ES6 of op-round-ES/00-brief.md (deepens ER6). Read: the operator decision (problem-core-operation.md, last section), brief.md, the top of report.md (summary, the open list with its context notes, Report 143), CCER1, CCER2 and CCER3 in full where they touch ER6 and v10.3, ER6, ER5 (v10.3 and harness v17), EQ4 (J-ct-a), EQ5 (memory) and EQ6 (gaps, forward pass). ES1 writes v10.4 and harness v18 in parallel; §9 states what this file needs from it.

## Count and length, first

**Three equations, and +7 tokens on the ER parent (+0.7 %).** The three display lines are J-tc-a's, as ER6 filed them, with one change: the ghost source in (2·tc-a) is now displayed as the mean of K ghost draws (`ghost_k`, §3.2). At K = 1 that term has ER6's value exactly. Every other repair in this file sits in a where-list (parameter-only), in the iterator, in the harness, in a test, or in a label.

**Counting convention.** CCEB1's rule as kept through CCEN1, with R-N1 and CCEO1's R-O1 to R-O6, as ER6 used. Terms that depend on input or state are displayed in the line. Parameter-only terms, schedule facts and operator-row events go in the where-list. R is counted once per setting, on two footings: R symbolic, and R written. Tokens come from CCEH1's script (`tok()`), copied unchanged into /tmp/claude-0/ES6/, with each line's label included. That script reproduces ER6's 183 / 249 / 503 and EQ4's 271 / 133 / 234 exactly. These runs are private checks, not evidence. Under CCER1's R-R1 (context only), J-tc-a still has three state rules (ξ̄ and s; C; none in (3)).

| Setting | Lines | Tokens: weak / R sym. strong; R written | Against (same footing) | Longer or shorter |
|---|---|---|---|---|
| **J-tc-a frozen** (`tc.source = draw`) | 3 | **942 / 962; 1,045** ((1·tc-a) 183, (2·tc-a) 256, (3·tc-a) 503) | **ER6's J-tc-a 935 / 955; 1,038** | **longer by 7 (+0.7 %)**, the displayed K-mean. At `ghost_k = 1` the value is ER6's |
| | | | EQ6 main 560 / 580; 663 | longer by 382 (+68 % / +66 %; +58 % written) |
| | | | J-tc-inn 610 / 630; 713 | longer by 332 |
| **J-ct-ag** (J-ct-a with ghost rows; new, §6) | 3 | **626; 705** ((1·ct-ag) 256, (2·ct-a) 133, (3·ct-ag) 237) | EQ4's J-ct-a 638; 717 (EQ4's footing) | **shorter by 12 (−1.9 %; −1.7 % written)** |
| **J-ct-a-c** (J-ct-a with its twin centred, §6) | 3 | **665; 744** ((1·ct-c) 298, 133, 234) | EQ4's J-ct-a 638; 717 | longer by 27 (+4.2 %) |
| EQ4, EQ5, EQ6 (every setting) | 3 each | as filed | their EQ files | **the same, to the token**: nothing here touches their displays |

**Where J-tc-a's length goes (ER6-m4, the transparency CCER1 asked for).** Of the 942 tokens:
- **EN3's act head is 155 tokens**, the tail of (3·tc-a), measured by the script. ER6 estimated it at about 170.
- **The draw-and-ghost source in (2·tc-a) is 95 tokens.**
- **Without the act head, J-tc-a is 787 tokens.** That is +227 over EQ6 main (560): the timed family's own growth is the source (+95), the masked lift and the marks' law restriction (about +100), and line (1)'s S^χ (+6).

J-tc-a stays the longest setting in the record and within the rule.

---

## The three equations (J-tc-a frozen)

$$
\textbf{(1·tc-a) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·tc-a) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

$$
\textbf{(3·tc-a) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi}_t},\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad h^{\chi}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi_\circ}\big(\big[\chi_{\circ}\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi^{s}_{\circ}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Where-list.** ER6's where-list holds verbatim, except for the items marked ▲.
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s). E, γ, W_p, Δ, g_t and π^r_t are EQ6's.
- ε_t is her draw, read from the act-draw record `inp.act_draw` (v10.4's split record, §9 I-2). In training it is EN3's implied draw, clipped (as displayed). Live it is one truncated-normal draw per frame. On a gap there is no draw, and `valid = 0` zeroes both sources.
- ▲ **ε′_{t,1…K}, the ghost draws.** `inp.ghost` (§9 I-1) supplies K draws, independent of everything else. They come from a counter-based generator in the iterator, keyed by (seed, stream, interaction, frame, k), so replay is bit-exact. **Their law follows the draw's law in each regime:**
  - in training, clip(𝒩(0, I₃₂), ±ε_max), the law the implied draw has when the head is calibrated in law;
  - live, 𝒩(0, I₃₂) truncated at ±ε_max, the live draw's law.

  Ghosts are never rendered. They reach nothing but the ghost rows. K = `ghost_k` ∈ {1, 4} is an engineering arm with a rule fixed before any run (§3.2).
- ê_t(ε) is ER6's draw source: her change rows, computed with her current frame replaced by the frame her command at ε would render, under the same E, γ, ρ, W_p and forward hard threshold. It is under stop-gradient, with 8 type entries and no ∅ entry.
- Masks: χ∘ zeroes every 𝓗 entry of log C (draw and ghost rows, all four quantities, all lags); χˢ∘ zeroes the draw and ghost rows of the traces; mLN_{χ∘} normalises over kept entries only.
- ▲ **C̄₀'s ghost rows are tied to its draw rows** (`tc.c0_tie = on`; §3.3): C̄₀[ghost row k, ·] ≡ C̄₀[draw row k, ·] for every quantity and lag. This is a parametrisation of the population point, not a pull level.
- m_{t−1} = ς(h^χ_{t−2}) · n_{t−1} · (1 − g). F_α, δ, γ̄, γ̄^q, ω, κ^∅, o^r, L^r, B^r, ⊕, φ(τ), G_k, MLP_g, Conv_g, κ°, VIB, Π and ε_max are EQ6's and EN3's.
- **Sizes (ER6's):** 27 source rows (8 draw, 8 ghost, 9 his) and 20 target columns, so 540 entries per lag and 2,160 per stream. C̄₀ has 2,160 − 640 = **1,520 distinct parameters** under the tie.

---

## In words

**The state.** Her state is a table, per lag, of which changes in either person were followed by which changes in either person, beside how often each could have been seen. It also holds a clock per person and a learned law of when each next change comes.

**Her source rows.** These come from her own randomised act, not from her recorded changes. Each frame her act head draws a command. The change that command would make, typed by the same definition as every lived change, is written as her source row. Beside it goes the change that K other draws from the same head would have made, averaged. Those draws are never rendered: they are the ghost.

**What the contrast means, live.** Her draw can reach him and the ghost cannot. So the difference between the two rows is the engine's own randomised estimate of whether, and when, her act moves him.

**Who reads it.** Only her model of him reads that estimate: her forecast of him and her law of his timing. Everything else she reads is computed with those rows removed: her law, her targets, her code, the table's rates and gains, the marks and the act head.

**What this file freezes.** It closes the ER critics' objections:
- the ghost's law is matched to the draw's in each regime;
- the ghost comes from the iterator;
- the prior is tied so that no estimate is inherited;
- the scope of "exactly centred" is stated where it holds;
- the training-against-live gap is measured;
- every route is registered;
- the gap step, the first-gate memory plan and the interface to v10.4 are written.

Nothing names a partner, a situation or a feeling.

---

## 1. What changed from ER6, in one list

| # | Change | Kind | Tokens | Section |
|---|---|---|---|---|
| 1 | ghost mean over K draws, displayed | display | +7 | §3.2 |
| 2 | the ghost's law matched to the draw's law per regime (clip in training, truncate live) | iterator; where-list | 0 | §3.1 |
| 3 | the ghost from the iterator, counter-keyed | interface | 0 | §9 I-1 |
| 4 | C̄₀'s ghost rows tied to its draw rows | where-list (parametrisation) | 0 | §3.3 |
| 5 | exactness stated at its true level and scope (counts, not lifts; write weight, decay and prior) | label; tests | 0 | §3.4 |
| 6 | train-time label; implied-draw PIT; `tc.draw_as_ghost` lesion | label; prints | 0 | §4 |
| 7 | "his side" reworded as her model of him; O7-12; the induction's input clause | label; registry | 0 | §5 |
| 8 | the gap sub-step for EQ6, J-tc-inn and J-tc-a | harness | 0 | §7.1 |
| 9 | both MLP_c views stacked into one call on 2B rows | code | 0 | §7.2 |
| 10 | G_f gains the prior's 𝓗 entries (the count-state form of T3) | guard declaration | 0 | §5.2 |
| 11 | EQ5's first-gate memory plan on both cards, with the Z factor | engineering | 0 | §8 |
| 12 | J-ct-ag (ghost rows) and J-ct-a-c (centred twin) written for EQ4's line | new settings | 626; 665 | §6 |

---

## 2. Strongest form, stated before the repairs

J-tc-a is EQ6's timed contingency with her source made by her own randomised act. A never-rendered ghost from the same head is written beside it. The one-way partition holds by induction, and CCER1 traced it read by read. Live, with the write weight and decay fixed given the past, the draw rows' and ghost rows' expected count increments are equal under "her draw does not move him", whatever the hazard and with no calibration. No trained sequence state in the record before ER6 carried its own negative-control exposure. CCER1's reading: an intention-to-treat contingency table with a perfect negative control (Lipsitch, Tchetgen Tchetgen and Cohen 2010, from memory).

---

## 3. The ghost, made exact where it can be

### 3.1 The ghost's law must follow the draw's law (found here)

ER6 gave the ghost "the same law as the live draw": a truncated normal. CCER1 (ER6-m1) showed that in training the implied draw has that law only if the head is calibrated in law.

**There is a second gap, which holds even under perfect calibration.** The implied draw is **clipped** at ±ε_max (EN3, CCEM1 EM3-m2): it puts point masses at the bounds. A truncated normal renormalises its density inside the bounds instead. The two laws differ, so a ghost drawn from the truncated law is not exchangeable with a calibrated implied draw. The timed family's change map is a hard threshold on a quadratic distance, which is sensitive to exactly that tail mass.

*Private check, not evidence* (/tmp/claude-0/ES6/ctr.py, numerical integration, d = 32). On a schematic quadratic threshold, P(change) under clipped and truncated laws differs by up to 0.10 at ε_max = 2, 0.06 at 2.5 and 0.02 at 3. Through a sigmoid it differs by up to 1.2·10⁻², 4.5·10⁻³ and 2.3·10⁻³.

**Repair (iterator; 0 tokens).** The ghost's law is the draw's law in each regime:
- **in training,** ε′ = clip(n′, ±ε_max) with n′ ~ 𝒩(0, I);
- **live,** ε′ ~ 𝒩(0, I) truncated at ±ε_max, the live draw's law.

There is one constant ε_max in both regimes (EN3). A new test, `acts.ghost_law_matches_draw`, compares the ghost's per-coordinate law with the draw law the regime declares (live: against `trunc_randn`; training: against clip of a normal). Where the head is calibrated in law, the training-time ghost is then an exact placebo too.

### 3.2 `ghost_k`: variance, the log read, and a rule that reads no loss

**Variance (CCER1 ER6-m2).** The null identity needs only E[ghost row | F_{t−1}]. Averaging K i.i.d. ghosts keeps it and divides the ghost row's variance by K. The draw-minus-ghost increment's variance falls from 2v to (1 + 1/K)v: by 37.5 % at K = 4.

**Cost.** The 1 + K commanded change maps run as one batched, detached call: about 0.055 M MAC each and no saved activations, so +0.17 M MAC per stream-frame at K = 4 and no extra launch.

**What K changes in the log read (found here).** The identity is for counts. h reads log(C + γ̄). With K > 1 the ghost row's count has smaller variance than the draw row's. By the delta method, the expected log-lift difference under the null is then about
½ (Var C^draw − Var C^ghost) / (C̄ + γ̄)².
This is positive, of order (1 − 1/K) · (per-frame variance × effective window) / (C̄ + γ̄)², and shrinks as counts grow. At K = 1 the two rows have the same per-frame law, so this term is zero to first order.

**The rule for K (engineering, fixed before any run, never by loss).** `ghost_k = 4` is taken iff both of the following hold; otherwise K = 1:
- (i) its measured step time is ≤ 1.02 × K = 1's on the phase-0a profile (`perf.block_profile`);
- (ii) on the synthetic null of `tc.draw_ghost_null` (§10), the log-lift bias at K = 4 is below 0.1 × the log-lift standard deviation at K = 1, at every lag ≥ δ.

**CCER1's form ("by measured time and held-out L_pred") is refused here.** Held-out L_pred includes his-target NLL, which h forms by reading 𝓗. So that rule would select an engineering arm by a metric formed with the draw-minus-ghost estimate, which is route O6-5's ground ("a value, score, Rule-A metric … from 𝓗 or from h's her-source part"). The rule above reads only time and a synthetic generator. **`ghost_k` is never a level of any switch.**

**For ES4's J-tc-a-e (interface note).** The exchangeability argument (CCER2's E[e^g] = 1; CCER1's non-positive growth) needs a draw and a ghost of the same law, so one ghost. `inp.ghost[:, 0]` is always one exchangeable copy. A bettor on J-tc-a reads the draw trace against the trace of ghost 1, never the K-mean.

### 3.3 The prior tie: no estimate inherited from the population (found here)

**The defect.** C̄₀ is learned on Seamless. In training the draw rows hold (nearly) her recorded changes and the ghost rows hold noise, so C̄₀'s draw rows learn the population's her → him contingency and its ghost rows learn the product of marginals. A life is born at C̄₀ at either pull. At pull on it relaxes toward C̄₀, and a drain returns to C̄₀.

So, live, the draw-minus-ghost contrast does not start at zero and does not relax to zero. It starts at, and at pull on is pulled toward, **the population's contrast learned from recorded people**. The "exact placebo" then holds for the lived increments only. The state's contrast is that inherited estimate plus this life's evidence.

**Repair (where-list; parameter tying; 0 tokens).** `tc.c0_tie = on`: C̄₀'s ghost rows equal its draw rows, entry for entry. Then:
- at birth, after any drain, and at the pull-on relaxation target, the two rows are equal, so the contrast is zero;
- at pull off the relaxation target is 0 for both, so the same holds;
- the population's her → him contingency still sits in **both** rows, so his forecast at birth keeps it. What is removed is only an inherited *difference*.

**Label:** "under the tie, the draw-minus-ghost contrast is formed in this life only, at every (pull, floor) cell; the population point holds her draw's population contingency in both rows equally; no estimate of her effect on him is inherited." This parametrises the population point. It sets no pull, floor or drain level, and every cell stays representable.

**Nesting.** `nest.er6_tca`: at `ghost_k = 1` and `tc.c0_tie = off`, J-tc-a frozen equals ER6's filed J-tc-a bit for bit (training-regime ghost law aside, which the test fixes to ER6's).

### 3.4 What is exact, and where (stated at its true level)

ER6 wrote that "the difference between the two rows' lifts … is exactly centred at zero". CCER1 checked the **count** identity. Here are the precise statements.

**Proposition (count level).** Take frame t and a lag ℓ ≥ δ. Let A_t be the product of every factor that multiplies this frame's increment after it is formed: the write weight at writing time, and the decay factors a^C applied afterwards. Suppose:
- (a) "her draw does not move him": his events are independent of (ε_t, ε′_t) given F_{t−1};
- (b) A_t is F_{t−1}-measurable.

Then E[ê(ε_t)·A_t·e•_{t+ℓ}] = E[ê(ε′_{t,1})·A_t·e•_{t+ℓ}] = E[(1/K)Σ_k ê(ε′_{t,k})·A_t·e•_{t+ℓ}]. Under the tie the prior adds equally to both rows. So the draw and ghost entries of N have equal expectation at every lag. This holds live, and in training where the head is calibrated in law (§3.1).

*Proof.* (ε_t, ε′_{t,k}) are i.i.d. and independent of F_{t−1}. Condition on F_{t−1} and on his events; then A_t is fixed and both rows have the same conditional mean. ∎

**Where (b) holds.** A_t is F_{t−1}-measurable only where all three of the following hold:
- **keep rows off** (n ≡ 1);
- **the singular-evening level off** (ς constant);
- **pull off** (the rate is the parameter r_min(u)).

At pull on the rate reads h^χ, which reads her later lived frames. Live, her rendered draw re-enters those frames (`reenter`). So the decay applied after frame t depends weakly on ε_t and not on ε′ (found here; CCER1's EQ6-m2 named the write weight only). Elsewhere the contrast also carries Cov(A_t, ê(ε_t) | F_{t−1}): her draw's effect on her own later weights and rates. That is small and printed.

**The lift level.** h reads logs. The log-lift difference is centred to first order, with the Jensen term of §3.2: zero to first order at K = 1, and of order (1 − 1/K)·Var/(C̄ + γ̄)² at K > 1.

**Labels, replacing ER6's sentence (beside J-tc-a and beside `tc.source` in the host table):**
- "Live, the draw and ghost rows' expected counts are equal under 'her draw does not move him' wherever keep is off, the singular-evening level is off and the pull is off (rate fixed). Elsewhere they also carry the covariance of her draw with her own later write weights and decay rates, through her re-entered frames. The log-lift difference is centred to first order."
- "In training, the same holds only where the act head is calibrated in law (§4)."

**Tests:**
- `tc.draw_ghost_null` is extended to all four (pull, keep) cells and K ∈ {1, 4}. It is an acceptance test at (pull off, keep off), on counts, on enumerated schedules. It prints the residual everywhere else, and the log-lift bias at K = 4.
- `tc.contrast_ms` (ER6's diagnostic) also recounts with the decay held at its source-time value, printed beside the trained contrast and read by nothing.

---

## 4. Training against live: the labels, the PIT and the lesion

**What the contrast is in training (CCER1 ER6-m1; CCER3 §3.6 item 2).** ε_t is her recorded deviation from the head's mean, clipped. With the ghost's law matched (§3.1), the train-time contrast is **an innovation contrast whose compensator is K draws from the act head's law**: J-tc-inn's form, with the head's law in place of her clock's law (CCER1's special case). It is null-centred only where the head is calibrated in law: coordinates independent standard normal given the past.

**Label (replacing ER6's "train against live" label):** "on Seamless the draw rows are her recorded changes as the act head reconstructs them. The ghost rows are draws of the head's law. Their contrast is her recorded unexpected change against a Monte-Carlo compensator, centred only where the head is calibrated in law: a proxy, not a placebo contrast, even at keep off. Live, the draw is randomised and the ghost is an exact placebo at count level within §3.4's scope."

**`acts.implied_pit` (printed beside every J-tc-a result; read by nothing; CCER1's repair, widened):**
- per coordinate: the PIT Φ(ε̃) of the **unclipped** implied draw ε̃ = (z^R − ẑ^act)/e^{ŝ/2}, its KS distance to U(0, 1), and the clipped share against its calibrated value 2Φ̄(ε_max);
- independence across coordinates: the largest off-diagonal correlation of ε̃;
- independence from the past: the R² of a linear probe of ε̃ on sg(code°_{t−1}).

**`tc.draw_as_ghost`, the training-against-live lesion (CCER2 ER6-T1).** On dev, his forecast is recomputed with the draw rows replaced by a **fresh** ghost ε″ (a third counter key, so it is not the ghost row itself). The change in his-target NLL at 0.3–3 s is printed beside every J-tc-a result, per lag and per type. It measures how much her model of him leans on the training-time draw rows, which live become randomised. It is an evaluation, read by nothing, never a row, a loss, a default or an arm's rule (registered beside O7-12, §5.3).

**What is not done.** A training arm that sometimes replaces the implied draw by a fresh draw would make training resemble live. It would also teach his law that draw rows are uninformative in those frames, and it changes what the state learns. Not booked; recorded as open (§13).

---

## 5. The guard, the wording and the routes

### 5.1 The placement sentence, reworded (CCER3 §3.6 item 1)

"An estimate of when her draw moves him (draw against ghost) is part of her state. It is read only by her model of him (h: her forecast of him and her law of his timing), never by her code, her act head, her law, her marks, the table's rate, gain or keep flag, a row, a loss, a default, or the selection rule of any engineering arm. No act reads it, nor anything formed with it (certificate (a)). No act is chosen by it."

**"On" is not representable.** No function maps a candidate act to an estimate of its effect. **The record's "off"** (the interventional direct effect with his responses held at their law) is held in no state, and is computed only as an evaluation read by nothing. **Every guard here is broader than "off".** Nothing is decided.

**L27 has no place.** No row, level, loss or default values her acts by the contrast or by anything in 𝓗 (`rows.no_place`).

**"One-way in the state, not in the parameters"** is kept: MLP_c, MLP_ℓ, Λ's ω, C̄₀ and D_θ are shared, and his targets' loss trains them through h.

### 5.2 The induction, with its input clause (CCER1 ER6-m5), and G_f with the prior

**Claim (ER6 §5.2, reworded).** For every t, **conditional on the input stream** (which, live, carries his realised responses to her rendered acts), the following are functions of the inputs, the draw record and the non-𝓗 state only:
- h^χ, code°, her law S°, the marks' laws S^χ, the marks and the clocks;
- a^C, ς, the keep flag;
- the next act draw;
- every non-𝓗 entry of C.

ER6's induction step and its list of eight necessary masks are unchanged. CCER1 traced them.

**G_f declared to v10.4 (found here; ER5-m2's "G_f from typed source leaves, non-empty required").** J-tc-a's her-source leaves are:
- the draw rows and the ghost rows of C;
- **the same rows of C̄₀**;
- the ring and the traces.

The C̄₀ rows matter because a prior with a her block must be in the group (CCER1's T3 for EQ5). For a count state the analogue is substitution of the prior's 𝓗 entries. It passes by construction: decay is entrywise, so non-𝓗 entries evolve from non-𝓗 prior entries only. The leaf set is non-empty, so the guard cannot pass vacuously.

**Certificate (a)** then checks bit-exact invariance under substitution of every leaf, C̄₀'s included, and an empty traced graph from them to the act head's input.

### 5.3 Routes (CCER3: O7-12)

| Route | Text |
|---|---|
| **O7-9** (reworded) | the draw-minus-ghost contrast: an estimate of when her draw moves him; read only by her model of him (h); shown at most to the operator as context, beside `seek.forecast`; never to Claude, an act head, a row, a loss, a default or an arm's selection rule |
| **O7-10** | his realised response to her rendered acts, in his rows and his inputs: data, not an estimate; size printed (`tc.draw_lift_sensitivity`) |
| **O7-11** | a checkpoint whose lineage held an unmasked act reader, or any tc checkpoint of another source: no act head (taints) |
| **O7-12** (new) | **the ghost rows:** K never-rendered draws of her own act head, from the iterator, with law matched to the draw's in each regime, written into 𝓗 as their mean change. Read only by h. Never rendered. Never read by an act, a row, a loss, a default or an arm's selection rule. Certificate (a). Tested by `tc.draw_ghost_null`, `acts.ghost_iid`, `acts.ghost_replay_exact` and `acts.ghost_law_matches_draw`. Companion evaluations, read by nothing: `tc.draw_as_ghost`, `acts.implied_pit` |

RP1 (ER4) guards the same kind of item, a constructed act of hers written into her state, in the replay store. O7-12 is its timed-contingency instance.

---

## 6. J-ct-a: a ghost-row form written and counted, and the centred twin

EQ4's J-ct-a is frozen and its lines are not changed here. The two forms below are **new settings** under `ctg.source = draw`, with an engineering arm `ctg.draw_form ∈ {share (EQ4 as filed), ghost, centred}`. The choice among them belongs to EQ4's owner and the critics. It is engineering, never Rule A on a metric formed with 𝓗, and never an operator switch.

### 6.1 Why the filed form is not centred

J-ct-a's source u° is the events of her drawn command minus the events of its draw-free twin, the head's mean. ER6 and CCER1 agree that E[σ(w(ẑ + sε))] − σ(wẑ) is a Jensen gap depending on (ẑ, ŝ). So the [u°]± rows carry a past-dependent mean, which the lift confounds with his later events.

### 6.2 J-ct-ag: ghost rows (written; 626 / 705; −12 against EQ4)

$$
\textbf{(1·ct-ag) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e^{\circ}_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e^{\circ}_t(\epsilon'_{t,k});\ e^{\bullet}\,]_{t-\delta}\big),\quad \hat e^{\circ}_t(\epsilon)=x^{\circ}_t\odot\sigma\big(W_e\big[\mathrm{sg}(c^{z}_t(\epsilon));\,\mathrm{sg}(c^{z}_t(\epsilon))-\hat z^{\circ}_{t-1}\big]\big),\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

(2·ct-a) is EQ4's, unchanged (133 tokens).

$$
\textbf{(3·ct-ag) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^{r}_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad \hat c_t=\big(\hat q_t,\hat z^{\rm act}_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\,h^{\chi}_{t-1};\,c^{\circ}_{t-1}\,]));\,\mathrm{Conv}_g(\hat z^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Where-list (EQ4's J-ct-a where-list, with these changes):**
- her source rows are her drawn command's events ê°(ε) and the K-mean of the ghosts' events, **8 + 8 non-negative rows**, in place of [u°]₊ and [u°]₋. His rows are unchanged. So there are still 24 source rows and **468 distinct entries per lag (1,872 per stream): the state size of EQ4's J-ct-a exactly**;
- χ∘ and χˢ∘ mask the same row positions;
- C₀'s ghost rows are tied to its draw rows (§3.3);
- the ghost law and `ghost_k` are as in §3.1–3.2;
- the stop-gradient on c^z(ε) keeps O6-3 closed.

**Properties.**
- The one-way partition is EQ4 §7.2's, verbatim: only the contents of 𝓗 changed, not which rows are masked.
- **Live, it is exactly centred at count level for any draw law**, truncation included, within §3.4's scope. No quadrature is needed.
- **In training, unclipped, the draw row is her recorded event row**: c^z(ε) = z^R, so ê°(ε) = e° up to the clip and the head's reading-space restriction. So J-ct-ag in training is EQ4 main's her-source rows plus a Monte-Carlo noise row. CCER1 ER6-m1's label applies verbatim.
- **Shorter by 12 tokens:** the twin's second event map is gone, and the K-mean costs +7.

**The partition test.** `guard.ctga_one_way` is unchanged, with "her draw rows" read as "her draw and ghost rows". `ctg.nonneg_counts` now holds without the sign split.

### 6.3 J-ct-a-c: the twin centred by quadrature (written; 665 / 744; +27)

$$
\textbf{(1·ct-c) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,[u^{\circ}]_{+};\ [u^{\circ}]_{-};\ e^{\bullet}\,]_{t-\delta}\big),\quad u^{\circ}_t=x^{\circ}_t\odot\big(\sigma\big(W_e\big[\mathrm{sg}(c^{z}_t);\,\mathrm{sg}(c^{z}_t)-\hat z^{\circ}_{t-1}\big]\big)-\textstyle\sum_j\varpi_j\,\sigma\big(W_e\big[\mathrm{sg}(\hat z^{\rm act}_t);\,\mathrm{sg}(\hat z^{\rm act}_t)-\hat z^{\circ}_{t-1}\big]+\zeta_j\,\|\tilde W_e\odot e^{\mathrm{sg}(\hat s_t)/2}\|_{\rm row}\big)\big),\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

(2·ct-a) and (3·ct-a) are EQ4's, unchanged.

**Where-list.**
- ϖ_j and ζ_j = √2·x_j are the 20-node Gauss–Hermite weights and nodes (constants).
- W̃_e = W_e^{(1)} + W_e^{(2)} is the sum of W_e's two z-column blocks (parameter-only).
- ‖·‖_row is the per-unit norm. Each unit's pre-activation is linear in ε, so under an untruncated Gaussian draw it is 1-D Gaussian (CCER1's reduction).
- C₀'s [u]₊ and [u]₋ rows are tied, the analogue of §3.3.

**What is exact.**
- Exact to quadrature under the untruncated law.
- **Live, the draw is truncated**, so the projection is not exactly Gaussian. The centring bias is then at most the expectation gap between the two laws through a sigmoid. *Private check (not evidence):* up to 1.7·10⁻² at ε_max = 2, 6·10⁻³ at 2.5 and 2·10⁻³ at 3, against 20-node GH (Monte-Carlo error ≈ 10⁻³).
- In training the implied draw is clipped, which gives the same order.
- The bias is a printed bound (`ctg.centre_bias`, read by nothing), not zero. Its advantage is variance: no ghost noise is added.

**Reading, for the owner and critics (not a choice).**
- J-ct-ag is exact for any law, shorter, and the same state size.
- J-ct-a-c has lower variance and a truncation bias.
- **As K grows the two meet:** the ghost mean is Monte-Carlo centring under the true law.
- I would file J-ct-ag as J-ct-a's frozen source if EQ4's owner reopens it.

**Price.** Either form replaces J-ct-a's source at J-ct-a's adder (8.6; 7.95 net of 0b), within its range: the K maps are one batched sigmoid call. Booking a second form beside J-ct-a would cost one more stage-B cell (+1.4). It is not booked.

---

## 7. Run-ready: gaps, the stacked pass and the forward pass

### 7.1 EQ6's gap sub-step (CCER2 O-1; for EQ6 main, J-tc-inn and J-tc-a)

**The defect.** Under v10.3 the iterator no longer inserts absence rows, and the gap flag lands on the first real frame after a gap. EQ6's step then:
- zeroes that frame's clock ((1 − g));
- discards its buffered write ((1 − g) on ς);
- freezes the ring and the traces;
- decays by κ_u(Δ) in place of Δt.

So one real frame per gap is lost, and `slot.conform.gap_fold` fails.

**Repair (harness, no line change).** On a frame with `inp.gap = 1`, the host loop runs **the family's own step on an absence row first**, then the frame step with `gap = 0`. The absence row carries:
- presence 0 and validity 0;
- `act_draw.valid = 0`, with the ghost unused;
- Δt = Δ and `gap = 1`.

This sits under a host branch on `sch.any_gap[t]`. Streams without a gap keep their state through `tree_where`, and each stream's flag is broadcast to its 7 pair rows. The sub-step reproduces EQ6's "a gap is one absence step" exactly:
- the pending buffer (the last real moment before the gap) is written with its own keep flag;
- the decay runs over κ_u(Δ);
- the clocks reset;
- the ring and traces are frozen;
- the presence gate fires on the next real frame, as before.

```python
def frame_with_gap(t, inp, sch, st, trk, W, cfg):                          # v10.4 per-frame host loop (I-3); EQ6, J-tc-inn, J-tc-a
    if sch.any_gap[t]:                                                     # host integer; ~2 % of frames at B = 64
        out_g, sub = W.step(inp.absence_row(sch.Delta[t]), sch.sub(t), st, W, cfg)   # pres 0, validity 0, act_draw.valid 0, dt = Delta, gap 1
        st, trk = tree_where(inp.gap, sub, st), W.keep.advance_where(inp.gap, trk, out_g.aux)   # tracker steps on the sub-step's aux, as on an absence row
        inp = inp.replace(gap=0, act_draw=where(inp.gap, W.acts.draw(sub, inp, cfg), inp.act_draw))   # frame t's draw formed after the sub-step
    return W.step(inp.with_keep(W.keep.serve(trk)), sch.at(t, gap=0), st, W, cfg), trk
```

- **The draw on the first real frame after a gap** is formed from the sub-step's code° (I-2). That is what the unfolded sequence does.
- In training, ε still reads frame t's own reading (`acts.implied_eps_scope`). Only (q̂, ẑ^act, ŝ) are recomputed.
- **Losses:** the sub-step's targets are absent, so it contributes nothing beyond what the absence row did. EQ6 already books the censoring of a wait interrupted by a gap.
- **Test:** `slot.conform.gap_fold` compares the folded run with the unfolded sequence (the absence row inserted) **bit for bit** for EQ6 main, J-tc-inn and J-tc-a.
- **Price:** ≈ +2 % launches (CCER2's arithmetic), inside the run factor below.

### 7.2 One MLP_c call for both views (CCER2 O-6)

h and h^χ share every weight of MLP_c. They are stacked into one call on 2B rows: the first B rows unmasked, the last B with χ∘, χˢ∘ and mLN's kept set applied per row. Forward values are bit-equal to two calls (`num.stack_views_equal`, fp32 decoder, bf16 body as filed). This removes the second pass's launches, so the per-run factor falls from ER6's 1.30 to **1.25 (1.15–1.40)**, gap sub-step and K-ghost maps included.

### 7.3 Forward pass (J-tc-a frozen; `Family.step` under v10.4; 29 lines from `def` to `return`)

```python
def tca_step(inp, sch, st, W, cfg):                                       # J-tc-a frozen (ES6); the host runs the gap sub-step first (7.1); rows: B main, 7B pair rows on chunk frames 293-599
    st = tree_where(inp.reset, W.init_state(), st)                        # a life's birth only: C <- C0 (ghost rows tied to draw rows); ring, traces, ages, buffer, P zero
    C, ring, b, chi, xb, s, win, lawx, buf, hx, pprev, P = st             # C [B,L,27,20] f64; s [B,2]; lawx: both persons' laws from h^chi
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # features cleaned offline in phase 0a (one V2 rule, v10.4)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)   # [B',2,8,49]
    xi = W.E.last(W.E.body(win).float())                                  # [B',2,32]
    um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres   # [B',2]
    xb0, xb = xb[:B, 0], xb + eps[..., None] * (xi - xb)                  # line (1·tc-a); her previous held code kept for the draw source
    ep = cat([eps[..., None] * softmax(W.Wp(um), -1), zeros_like(eps)[..., None]], -1)   # [B',2,9]; pair rows: na = 0, no law
    lS0, lS1 = (W.law.logS(lawx.double(), a.double()) for a in (s, s + W.Dt))   # [B,2]; main rows only
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * (lS1 <= log(.05)).float()   # both marks timed by the laws of h^chi
    s1 = (1 - sch.gap)[:, None] * (1 - W.pc_gate(inp.pres[:B] != pprev, inp.u)) * (1 - eps[:B].detach()) * (1 - na) * (s + W.Dt)
    e, d = cat([ep[:B, :, :-1], na[..., None]], -1), inp.act_draw         # ActDraw for t (v10.4 split record)
    zs = cat([d.eps[:, None], inp.ghost[:, :cfg.ghost_k]], 1)             # [B,1+K,32]: her draw, then K ghosts (iterator; law per regime; never rendered)
    eh = W.change_of(win[:B, 0], W.frame_cmd(d.q, d.z_act[:, None] + (d.s[:, None] / 2).exp() * zs, inp.m_her), xb0).detach()   # [B,1+K,8], one call
    src, xe = cat([eh[:, 0] * d.valid, eh[:, 1:].mean(1) * d.valid, e[:, 1]], -1), W.exposure(v, inp, inp.u)   # [B,25]
    dt = cfg.step_time(inp.dt, sch.gap, inp.u); C0 = W.C0_tied() if cfg.pull_on(inp.u) else 0.0
    rate = clamp_min(softplus(hx @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u)   # from h^chi
    C = C + expm1(-dt[:, None] * rate).double()[..., None, None] * (C - C0) + W.outer(buf, inp.keep_n).double()   # line (2·tc-a)
    ring, old = W.ring_push(ring, src, xe[:B], sch.gap); b1, chi1 = W.traces(b, chi, old, sch.gap)   # dead time delta; F_alpha
    P = W.pair_accumulate(P, ep, xe, sch.pair)                            # chunk frames 300-599 only
    lC = log(C + W.gbar()).float(); Lam = W.contrast(lC)                  # [B,L,27,20]
    h, hx = W.mlpc_views(lC, Lam, b1, W.chic, W.chis, W.kept).split(B)    # one call on 2B rows: h (every row), h^chi (masked; mLN over kept)
    lawx1, law1 = W.law(hx.float()), W.law(h.float())                     # her law and both marks' laws from h^chi; his read's law from h
    mu, var, cd_her = W.read((hx, h), xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # line (3·tc-a); code° from h^chi
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi; moment t written at t+0.1 with its own flag
    aux = dict(lawp=lawx, s=s, eps=eps[:B].detach(), na=na, xb=xb[:B], mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P)
    return (cd_her, mu, var, aux), (C, ring, b1, chi1, xb, s1, win, lawx1, buf, hx, inp.pres[:B], P)
```

- `W.C0_tied()` returns C̄₀ with its ghost rows indexed from its draw rows: one parameter block, gathered. `W.mlpc_views` is §7.2.
- `Family.act_reader('draw', st)` returns `ActReadable(cd_her, form='draw', cert='not_formed_with', leaves=(C.draw, C.ghost, C0.draw, C0.ghost, ring.her, traces.her))`.
- **Recipe (ER6's):** AdamW at v10's settings; C, the rate and logS in fp64; MLP_c in bf16; D_θ in fp32; TF32 off; C checkpointed every 50 frames. The run order is: the gate cell at 20 % (one seed), then the full run and the second seed, all from scratch (taints). Phase 0b's J-tc-a group passes first.

---

## 8. EQ5's first-gate memory plan on both cards, with the Z factor

EQ5's display is untouched. The first gate runs at `tick = frame`, B = 64, with 600-frame chunks in 25-frame checkpoint segments. Both home cards have 24 GiB. The rule is ≥ 1.8 GiB headroom with a display and ≥ 2.0 GiB headless (v10.3-16). This is my arithmetic on CCEQ2's and CCER2's figures; `mem.reserved` replaces every row.

| Item | 4090 (24 GiB) | 3090 (24 GiB) | Source |
|---|---|---|---|
| EQ5 at the 1-s tick | ≥ 6.9 | ≥ 6.9 | v10.3-16 |
| flat factors formed every frame | −2.9 → ≈ 4.0 | −2.9 → ≈ 4.0 | CCEQ2 EQ5-T3 |
| fp64 her block (≈ 259 k numbers per stream) | −1.2 → ≈ 2.8 | −1.2 → ≈ 2.8 | v10.3-15 |
| **Z factor** (fp64, 28 × 96 × 48 per tick; saved per 25-frame segment) | −0.1 to −0.3 → **≈ 2.5–2.7** | −0.1 to −0.3 → **≈ 2.5–2.7** | CCER2 §5.6 |
| cuSOLVER fp64 workspace and context: unmeasured | margin −0.2 → **≈ 2.3–2.5** | margin −0.2 → **≈ 2.3–2.5** | booked here; both cards the same until measured |
| **Passes the rule?** | yes, by 0.5–0.7 (display) | yes, by 0.5–0.7 (display) | |

**Pre-registered order if `mem.reserved` reads below the rule on a card.** Steps are taken in order, on each card separately, until it passes. Never by loss.
1. **Z not saved:** recompute Z in the backward pass from the saved Cholesky factor, at one more triangular-solve pair per tick (≈ +0.5 % time). This recovers 0.1–0.3 GiB, and forward and backward values are bit-equal (`iv.envelope_grad_exact` re-run).
2. **10-frame segments** (CCEQ2's named fallback): the in-segment saves fall by 60 %, recovering about +1.5–2.1 GiB at ≈ +8 % time. Values are bit-equal.
3. **fp32 moments, tol₀ = 10⁻⁴:** +1.2 GiB. This changes numerics, so results carry "fp32 her block on this card" and are never pooled with fp64 runs.

**Time, per card.** The fp64 Cholesky at `frame` takes ≈ 0.4 s per 64 × 600 step on a 4090 and ≈ 1.0 s on a 3090 (CCEQ2 §6). On a 3090 the first gate is therefore +0.6–1.5 home h (CCER2). `perf.flat48d` and `perf.chol97` are timed on both cards in phase 0a.

**Label:** "EQ5's first gate fits both home cards with ≈ 2.3–2.7 GiB headroom (arithmetic). Steps 1–2 change no value. Step 3 changes the tolerance and is reported per card."

---

## 9. The interface this file needs from v10.4 (ES1 writes it in parallel)

| # | Item | What it must do | Test |
|---|---|---|---|
| **I-1** | `inp.ghost` [B, K_max = 4, 32] | counter-keyed generator in the iterator (Philox keyed by seed, stream, interaction, frame, k); **law per regime: clip(𝒩(0, I), ±ε_max) in training, truncated 𝒩(0, I) live**; never rendered; reaches only the family's ghost rows; zero on gap frames and at `valid = 0`. Host side ≈ 5 MB per chunk per ghost in fp32 (≈ 20 MB at K = 4), or keys only, expanded on device. `inp.ghost[:, 0]` is always one exchangeable copy (for ES4's J-tc-a-e) | `acts.ghost_iid` (independent of past, draw and frame content), `acts.ghost_replay_exact`, **`acts.ghost_law_matches_draw`** |
| **I-2** | the split `ActDraw` (CCER2 O-2) | (q̂, ẑ^act, ŝ) from frames < t only, under `guard.act_draw_no_future`; training ε reads only her frame-t reading, under `acts.implied_eps_scope`; `valid`; **on a gap frame, the draw for the frame step is formed after the sub-step** (I-3) | both tests; `slot.conform.act_draw_lag` |
| **I-3** | the gap sub-step for per-frame families | §7.1: a host branch on `sch.any_gap[t]`; the family's step on an absence row, then the frame step; the keep tracker advances on the sub-step's aux; per-stream `tree_where`, broadcast to pair rows | `slot.conform.gap_fold` against the unfolded sequence, bit for bit, for EQ6 main, J-tc-inn and J-tc-a |
| **I-4** | stacked two-view MLP calls (O-6) | a family may declare views of one shared MLP, run as one call on 2B rows with a per-row mLN mask; the κ tag map books them as one call | `num.stack_views_equal` |
| **I-5** | `act_reader('draw')` with G_f from typed source leaves | leaves: the draw and ghost rows of C **and of C̄₀**, the ring, the traces; non-empty; certificate (a) | `guard.act_reader` (a); `guard.tca_one_way`; `guard.gf_nonempty` |
| **I-6** | taints | ER6's: any tc record with another source, or `draw` with the mask off, forbids {draw}; J-tc-a starts from no tc checkpoint | `guard.lineage_*` |
| **I-7** | registries | routes O7-9 to O7-12 (§5.3); engineering list: `ghost_k` and its rule (§3.2), `tc.c0_tie`, the ghost law per regime, the ½ / ½ L_time weights, ε_max; `ctg.draw_form` for EQ4's slot | `rows.no_place`; `slot.conform.registry` |
| **I-8** | rows in the hosted table | **[P-ES6]:** J-tc-a frozen, 942 / 962; 1,045; J-ct-ag 626 / 705; J-ct-a-c 665 / 744 | — |
| **I-9** | memory and κ rows | J-tc-a ≥ 9.5 GiB (unchanged: the ghost maps are detached, with no saved activations); EQ5's first-gate plan (§8); κ̂ J-tc-a ≈ 1.15 / 1.61 (CCER2's one footing) | `mem.reserved`; `perf.block_profile` |
| **I-10** | nesting | `nest.v17_1` (no new family configured ⇒ v17 bit for bit); **`nest.er6_tca`** (K = 1, tie off ⇒ ER6's J-tc-a) | both |
| **I-11** | one V2 rule fixed before R's pre-fit (CCER2 O-5; CCER1 ER6-m3) | whichever rule ES1 fixes. If it is ER2's peak-anchored V2′, ER6's Σ_c is printed only, **re-anchored at each span's measured peak ℓ̂**: Σ_c = r̂_c(ℓ̂ ± 1) − max_{|ℓ − ℓ̂| ≥ 3} \|r̂_c(ℓ)\|, with its placebo. If it is ER6's 100-ms Σ_c, the same re-anchoring replaces ô ± 1 | the kept-column table in `fair.same_inputs` |

---

## 10. Tests, baselines and ablation predictions (none run)

**Phase 0b (synthetic; acceptance tests, not tuned on, not evidence):**
- ER6's group: `guard.act_reader` (a), `guard.tca_one_way`, `p3.tc_a_state`, `tc.nonneg_counts`, `tc.inn_null` for the J-tc-a cell.
- Added here:
  - `acts.ghost_law_matches_draw`;
  - `guard.gf_nonempty`;
  - `tc.draw_ghost_null` in four (pull, keep) cells and K ∈ {1, 4}: an acceptance test on counts at (pull off, keep off), a print elsewhere, and the log-lift bias at K = 4 for `ghost_k`'s rule;
  - `slot.conform.gap_fold` (three tc settings);
  - `num.stack_views_equal`;
  - `nest.er6_tca`.

**Prints beside every J-tc-a result (read by nothing):**
- `acts.implied_pit` (per coordinate KS, clipped share, cross-correlation, past-probe R²);
- `tc.draw_as_ghost`;
- `tc.contrast_ms` with the source-time decay;
- `tc.marks_law_gap`;
- KS per seat and per type;
- `tc.draw_lift_sensitivity`.

**Baselines (the harness's, not re-booked):**
- v10's GRU, Mamba-2, GDN and linear attention;
- persistence and the per-stream mean;
- EQ6 main and J-tc-inn (same family, same cleaned inputs);
- EQ4's J-ct-a;
- all reading the same cleaned features (`fair.same_inputs`).

**Ablation predictions** (Principle 5; written before anything is built; predictions, not results):
1. **Tie off against tie on.** Live-style synthetic loop at β = 0 (her rendered act does not move him), from a C̄₀ trained on a generator where it does:
   - with the tie, the draw-minus-ghost lift starts at 0 and stays centred;
   - without it, it starts at the population's contrast and, at pull on, relaxes back toward it.
2. **Ghost law.** With the training ghost drawn truncated instead of clipped, the training-time draw-minus-ghost count difference under a calibrated synthetic head is non-zero, with sign set by whether clipping raises or lowers the change probability. With the clipped ghost it is zero within Monte-Carlo error.
3. **K = 4 against K = 1.** The standard deviation of the contrast falls by about 1 − √(5/8) ≈ 21 %. His-target NLL on Seamless changes by less than the seed spread.
4. **`tc.draw_as_ghost`.** His-target NLL at 0.3–3 s worsens by about the her → him share EQ6 main's her-source rows carry. That is the size of what live randomisation will remove from his forecast.
5. **The gap sub-step.** Folded and unfolded runs are bit-equal. Without the sub-step, the first real frame after each gap has no write and a reset clock, and `slot.conform.gap_fold` fails.
6. **J-ct-ag against J-ct-a** (if run): on a synthetic loop at β = 0, J-ct-a's [u]± lift difference carries a past-dependent offset that tracks ẑ^act, while J-ct-ag's is centred. At β > 0 both rise.
7. ER6's predictions 1–5 stand for the partition, the draw rows' removal, J-tc-inn and the marks.

---

## 11. Training data, objective, parameters, cost and price

**Data.** The Seamless Interaction train split, through training/data/README.md's features and loader.py's shapes:
- both persons' 65 features and validity per 100-ms window;
- after the one offline input stage of v10.4, materialised before R's pre-fit;
- 600-frame chunks, B = 64, one epoch per full run;
- dev split for phase 0a only, stratified by vendor.

No data were opened for this file.

**Objective (ER6's, unchanged):**

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S°) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self

- Her targets, her law and her code read h^χ; his targets read h.
- L_self (EN3's likelihood of her own recorded command at the implied draw) reaches only the act head, whose input is sg(code°).
- No term rewards any feature of his beyond predicting it.
- The ghost rows enter no loss except through h's forecast of him.

**Why it fits the Principles:**
- **P1, P2:** continuous features; learned change, type and timing; no label or named variable.
- **P3:** her state reads him through her own R; the door is pinned; nothing bounds mirroring (D171).
- **P4:** Claude reads no state; the export is v10's, from code°.
- **P5:** §10.
- **P6:** nothing optimises his expressions; the act head reproduces her own commands; the contrast is read by no act, row, loss, default or arm rule.
- **P10:** one likelihood over both persons' futures, with her own-command term.
- **The tie (§3.3)** makes the estimate of her effect on him one learned by living, not inherited from recorded people. That is the Goal's "learned by living with the user", in this state.

**Parameters, state, inputs, outputs:**

| Object | Shape | Count |
|---|---|---|
| EQ6's encoder E, γ̂, W_p, MLP_ℓ, W_r, γ̄, ω, Π, VIB, D_θ, L^r, B^r | EQ6's | as ER6 |
| C̄₀ (tied) | 4 × 540, ghost rows gathered from draw rows | **1,520** distinct (ER6 2,160) |
| MLP_c (both views, one call) | 2,240 → 256 → 128 | ≈ 0.61 M |
| act head (EN3's) | EN3's | ≈ 0.66 M |
| **Total learned** | | **≈ 2.08 M** (−640 against ER6) |

- **State per stream:** ER6's (C 2,160 fp64; ring; traces; held codes, clocks, laws, buffer, P; h^χ_{t−1}), about 25 KB.
- **Inputs:** ER6's, plus `inp.ghost` [K, 32] per frame.
- **Outputs:**
  - (μ, σ²) for both persons at 2–30 s;
  - her 0.1-s forecast;
  - code° (`ActReadable`, form `draw`, certificate (a));
  - her act through `W.acts.draw`.

**Cost per stream-frame over EQ6:**
- one stacked MLP_c call on 2B rows (+0.61 M MAC, no extra launch);
- 1 + K commanded change maps (0.11–0.28 M);
- the act head (≈ 0.7 M);
- in total **≈ +1.4–1.6 M MAC**. The 10-Hz live budget on the Mac is met with a wide margin.

**Memory:** ≥ 9.5 GiB headroom at B = 64 (ER6's; the ghost maps are detached).

**Price (data-centre GPU-h; my arithmetic, not measured; `perf.block_profile` replaces it):**

| Block | Central (low–high) |
|---|---|
| one run: EQ6's 3.52 (3.36–3.68) × 1.25 (1.15–1.40) | **4.40** (3.86–5.15) |
| phase 0b: ER6's group + `acts.ghost_law_matches_draw`, `tc.draw_ghost_null` in 4 cells × 2 K, gap fold, stack test, `nest.er6_tca` | 0.7 (0.5–0.9) |
| gate cell at 20 % | 0.88 (0.77–1.03) |
| full run + second seed | 8.80 (7.72–10.30) |
| `ghost_k = 4` gate cell (taken only if §3.2's rule needs data at gate scale; otherwise 0) | 0.88 (0–1.03) |
| evaluation (`tc.draw_as_ghost`, `acts.implied_pit`, KS, D19-tc, `tc.contrast_ms`) | 0.3 |
| **J-tc-a adder** | **11.56 gross; 10.86 net of 0b** (8.79–12.66 net) |
| one-seed form | 6.46 net |

- **Home, the adder alone, at κ̂ 1.15 / 1.61** (CCER2's one footing): ≈ 12.5 h on a 4090 and ≈ 17.5 h on a 3090.
- **Set sums for scale** (v15's footing; none ranked, none proposed):
  - anchor 146.9 + EN2 20.75 + EQ6 15.7 + cache 0.75 = 184.1;
  - **+ the J-tc-a adder = 194.96**: 10.56 / 13.00 / 16.25 home days at κ 1.3 / 1.6 / 2.0;
  - on CCER1's R1 (194.50): + 10.86 = 205.36, i.e. 11.12 / 13.69 / 17.11 days.

---

## 12. Every objection from the ER critics against ER6, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCER1 ER6-m1 | in training the ghost is not a placebo; "no calibration assumption" holds live only | train-time label (innovation contrast with a Monte-Carlo compensator, centred only under calibration in law); `acts.implied_pit` widened (per-coordinate KS, clipped share, cross-correlation, past probe). **Found here:** even under calibration, the clipped implied draw and a truncated ghost differ in law; the ghost's law now follows the draw's in each regime | §4; §3.1; I-1 |
| 2 | CCER1 ER6-m2 | one ghost doubles the contrast's variance | `ghost_k ∈ {1, 4}` displayed as a K-mean (+7 tokens); rule by time and a synthetic null, **not by held-out L_pred** (O6-5); Jensen term at K > 1 stated; ghost 1 kept exchangeable for J-tc-a-e | §3.2; (2·tc-a) |
| 3 | CCER1 ER6-m2 | J-ct-a's [u]± can be centred exactly at no sampling cost | written and counted as J-ct-a-c (665 / 744, +27). **Exact under the untruncated law only:** live and training draws are truncated or clipped, giving a bias up to 2·10⁻³ to 1.7·10⁻² (private check); printed as `ctg.centre_bias`. The ghost-row form J-ct-ag (626 / 705, −12) is exact for any law | §6 |
| 4 | CCER1 ER6-m3 | V2's window assumes ô is known to a frame | Σ_c re-anchored at each span's measured peak; printed only if ES1 fixes V2′ as the removal rule | I-11 |
| 5 | CCER1 ER6-m4 | J-tc-a is the longest setting; show the act head's share | measured: act head 155 tokens; 787 without it; growth itemised | Count section |
| 6 | CCER1 ER6-m5 | the induction should name its inputs | "conditional on the input stream (which, live, carries his realised responses to her rendered acts)" | §5.2 |
| 7 | CCER1 (special cases) | J-tc-a in training ≈ J-tc-inn with a Monte-Carlo compensator | taken into the train-time label; with the ghost law matched it is exact under calibration in law | §4 |
| 8 | CCER2 ER6-T1 | training against live: his law is trained on informative draw rows and served placebo-like ones | `tc.draw_as_ghost` lesion with a fresh ghost ε″, printed per lag and type, read by nothing; label; a training arm offered as open, not booked | §4; §13 |
| 9 | CCER2 ER6-T2 | the ghost needs a counter-keyed generator in the iterator | `inp.ghost` (I-1), law per regime, K_max = 4, ghost 1 exchangeable | §9 |
| 10 | CCER2 ER6-T3 | O-2's split is needed for J-tc-a's training draw | I-2, with the gap-frame draw formed after the sub-step | §9 |
| 11 | CCER2 §5.6 (EQ5) | the Z factor at the first gate; fp64 on a 3090 | the plan on both cards (≈ 2.3–2.7 GiB with an unmeasured-workspace margin); three-step pre-registered order (Z recompute, 10-frame segments, fp32 at 10⁻⁴); 3090 time +0.6–1.5 h | §8 |
| 12 | CCER2 O-1 (across gaps) | the gap fold drops the first real frame in every per-frame family | the gap sub-step for EQ6 main, J-tc-inn and J-tc-a; bit-exact fold test | §7.1; I-3 |
| 13 | CCER2 O-6 | the second MLP_c pass is launch-bound | one stacked call on 2B rows; run factor 1.30 → 1.25 | §7.2; I-4 |
| 14 | CCER2 O-5 | two V2 rules for one stage | ES1 fixes one; this file's fill for either (re-anchored Σ_c) | I-11 |
| 15 | CCER3 §3.6.1 | "his side" can be read as outside her | "read only by her model of him (h: her forecast of him and her law of his timing), never by her code, her act head, her law, her marks, …" | §5.1; settings rows |
| 16 | CCER3 §3.6.2 | the ghost is a constructed act of hers written into her state; register it | **O7-12**, with its tests and companion evaluations; RP1's kind noted | §5.3 |
| 17 | CCER3 §3.6.2 | the exact placebo holds live only | label (with the scope of §3.4: count level; write weight, decay, prior) | §3.4; §4 |
| 18 | CCER3 §3.6.2 | ½ weights decide nothing | kept as an engineering constant, never Rule A; `tc.marks_law_gap` printed | §11; I-7 |
| 19 | CCER3 §6 (J-tc-a-e, owed) | predictability under re-entry | not this slot (ES4). Interface given: ghost 1 exchangeable; the 𝓗 leaves; the tie | §3.2; I-1 |
| — | **found here** | C̄₀ lets the contrast inherit the population's draw-minus-ghost difference | `tc.c0_tie` (parametrisation; 0 tokens; −640 parameters); label; nest test | §3.3 |
| — | **found here** | the exactness scope named the write weight only; the decay at pull on also reads her re-entered frames | scope stated as a proposition; `tc.contrast_ms` also at source-time decay; null test in four cells | §3.4 |
| — | **found here** | G_f must include the prior's 𝓗 entries (the count-state form of T3) | declared; certificate (a) substitutes them | §5.2; I-5 |

---

## 13. Comparison with existing operations

- **Attention:** it reads a window by content. J-tc-a keeps a fixed-size, decayed table of who-changes-after-whom at four lags, read as observed-over-expected through logs, with each person's waiting-time law. Attention has no exposure denominator, no waiting time, and no source the model randomised itself with a matched never-used copy.
- **SSMs (S4, Mamba):** lines (1)–(2) are a gated linear recurrence (decay a^C, gated write m). But the state is a typed co-occurrence table with exposure marginals and per-person clocks, read as a lift and a survival law. A diagonal SSM state would have to learn those implicitly.
- **Linear attention and fast weights:** line (2) is a decayed outer-product write with a denominator. What is new is the partition: two row sets of one fast-weight matrix, one read only by a masked readout. Of the masked rows, half are a randomised input and half its placebo. Fast weights have neither.
- **LSTM / GRU:** one vector, so no part of the state can be certified unread by a head. h^χ is that certificate.
- **NTM / DNC:** learned content and location addressing. Here the address is the event type and lag, fixed, and the read mask is structural. That is what makes certificate (a) checkable bit for bit.
- **Against EQ5 and J-ct-a:** EQ5 partials her keys out (certificate (b)). J-ct-a keeps a twin difference whose mean depends on the past. J-tc-a, and J-ct-ag, keep her randomised rows apart with a negative-control exposure of the same law.
- **Causal-inference ingredient:** negative-control exposures (Lipsitch, Tchetgen Tchetgen and Cohen 2010, from memory, via CCER1). To my knowledge, no sequence model carries one in its state.

## 14. Ingredients, and what was left out

| Ingredient | Source | Where |
|---|---|---|
| EQ6's three lines, change definition, clocks, survival law | EQ6 (X2 I29, I9, I7; X3 C3, B5, B7, B8, A8, A9) | (1), (3) |
| J-ct-a's one-way partition | EQ4 §7 (EP2's sketch) | (2), (3); §5 |
| EN3's act head and clipped implied draw | EN3; EQ4 (3·ct-a) | (3) |
| the ghost as a negative-control exposure | ER6; CCER1 (Lipsitch et al. 2010, from memory) | (2); §3 |
| Monte-Carlo centring with K samples; delta-method Jensen term | standard | §3.2 |
| Gauss–Hermite centring of a Gaussian-linear sigmoid unit | CCER1 ER6-m2 | §6.3 |
| one population point, shared by masked and unmasked rows | EQ/EP rounds' "one population point" rule (CCEP3, CCEQ3) | §3.3 |
| guard definition, typed door, act-draw record, lineage | ER5 v10.3-1, -2, -3, -9 | §5; §9 |
| gap sub-step; stacked views | CCER2 O-1, O-6 | §7 |

**Left out, deliberately:**
- choosing `ghost_k` by held-out L_pred (O6-5);
- a training arm with fresh draws (it changes what is learned; open);
- displaying a per-row decay for 𝓗 to make §3.4's scope unconditional (+≈ 27 tokens; it would take the singular-evening gain and keep flag off 𝓗 and narrow where those rows act; not written);
- any change to EQ4's, EQ5's or EQ6's displays.

## 15. Settings rows (the [P-ES6] column; nothing decided; no default)

| Switch | [P-ES6] (J-tc-a frozen; J-ct-ag / J-ct-a-c where they differ) |
|---|---|
| No-place list (incl. L25, L27) | no place: no row reads C's draw or ghost rows, h, or any contrast (`rows.no_place`) |
| `seek.forecast`; L27's handle note | §5.1's sentence: an estimate of when her draw moves him is part of her state, read only by her model of him (h); no act, nor anything formed with it, reads it (certificate (a)); no act is chosen by it; no engineering arm is selected by a metric formed with it. Under the tie it is formed in this life only, at every pull. "On" is not representable; the record's "off" is held in no state, computed as an evaluation and read by nothing; every guard is broader than "off". **Nothing decided.** L27: no place |
| `omission.stings` (`nonarrival`) | his mark only, timed by S^χ•; results split by `tc.source`, never pooled. Her draw and ghost rows are hers, outside the switch. No compensator mass is written. J-ct-ag: as J-ct-a (no timed mark) |
| `self_nonarrival` | her timed mark as EQ6 (her law from h^χ); split by `tc.source` |
| `mourn.drains`, `drain_scope`, `partner_maps` | C ← C̄₀ whatever the pull, draw and ghost rows included. Under the tie a drain sets the contrast to zero. Scopes {whole table; his quadrants, with the draw and ghost rows onto him}; live only |
| `own.time` | only fades (EQ6's), through the gap sub-step, which reproduces the absence step exactly |
| ϑ_N | no site: the act head has no need term |
| K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents | K4 met on the kept columns at (0.4, 0.2, 0.4) with the per-vendor label; the others no place |
| Singular evening; `keep_singular`; keep criterion | G5: at most its frame's mass × n, draw and ghost rows included (the ghost row is a K-mean, so ≤ 1). Keep flag from h^χ only. §3.4's scope label. No level chosen |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only, by decay; no place |
| Joint (pull, floor) row; prior pull | every cell representable. Birth at C̄₀, whose ghost rows are tied to its draw rows (a parametrisation of the population point, not a pull level). None chosen |
| Permanence floor | sets a rate only; no level chosen |
| `attn.feeds`; `bond.any`; `detach`; `letgo.operator`; L25; `protest.valued`; `hostile.binds`; `ache.ages`; `disclose.valued`; guests' templates | no place |
| Principle 3 | `strong` live; `complete` booked, labelled broader; the door pinned; `p3.tc_a_state` |
| D19 | D19-tc evaluation, read by nothing (`guard.d19e_unread`) |
| Settings this file adds (engineering, never operator rows, never Rule A on 𝓗) | `ghost_k` and its rule; the ghost law per regime; `tc.c0_tie`; `ctg.draw_form` for EQ4's slot |

## 16. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). v10's export comes from code°, which reads h^χ only (`guard.no_prompt`). The ghost is never rendered. No fixed text is proposed.

**Left open (recorded; nothing settled here):**
1. **The training arm with fresh draws.** It would bring training toward live, at the cost of teaching his law that draw rows are uninformative in those frames. Not booked; for the critics.
2. **§3.4's scope at pull on.** The draw's covariance with her own later decay is printed, not removed. Removing it needs a parameter-only clock on 𝓗 (about +27 tokens), which would take the singular-evening gain and keep flag off those rows. Not written, so as not to narrow where a switch's levels act.
3. **ε_max is unnumbered in the record.** The size of the clipped-against-truncated gap (§3.1) and of J-ct-a-c's bias (§6.3) depend on it. EN3's owner states it before phase 0a.
4. **`ghost_k`'s rule** may need gate-scale data only if the synthetic null is inconclusive (booked at 0–1.03).
5. **J-ct-a's frozen source** (filed, ghost or centred) is EQ4's owner's and the critics' choice. This file recommends the ghost form for its exactness under any law.
6. **All prices and memory rows are arithmetic.** `perf.block_profile`, `perf.flat48d`, `perf.chol97` and `mem.reserved` replace them, on both cards.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
