# Critic CAT1, round AT: mathematics, ML and the M1 budget; novelty and richness at the level of attention, whole-system coherence, the Principles and the affective angle

I am critic CAT1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read the round-AT 00-brief.md; the two designs AT1 and AT2; the summary at the top of report.md and Report 67; brief.md's Principles (3, 6 and 10 above all); problem-internal-state-v2.md, with the 2026-12-02 learning rule, the attention-level richness bar and both 2026-12-03 decisions; and critic-CAS1.md, whose form I follow.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cat1/. I copied each designer's code there before changing anything: at1c/ from AT1 (with its prior_fit.pkl and rule.pkl) and at2c/ from AT2. Both library copies hash to 03a23c1c… (AS3's v2). Paths were re-pointed to the copies; every change I made is marked `[cat1]` in the copied source.
- I only read the designers' folders. I ran with PYTHONDONTWRITEBYTECODE=1, numpy only and two worker processes at most. I downloaded nothing, used no real data, and wrote nothing in the repository except this file.
- Usage is tight, so I ran two small re-runs and one reanalysis, aimed at the round's most load-bearing claims. Each re-run first reproduces one designer life to the printed digit.

| Design | Script [cat1] | Question | Size |
|---|---|---|---|
| AT1 | ladder_at1.py, ana_ladder.py (at1c/mind_at1.py and sim_at1.py with three flags) | **Why does the harm gate fail as policy?** AT1 names three causes: the guard trap, biased exposure and unlearned soothing. I give AT1 one true or repaired value at a time and measure how much of the policy slope goes. X1: the true exposures (guard, away) in planning. X2: soothing learned (AS2's weak prior, AT1's own Gso). X3: guard steps update his emission counts as thinned observations (the trap's learning repair). X123: all three. B and the design arm are AT1's own lives. | 128 lives + 1 reproduction (harmres h ∈ {0, 1}, seeds 10340–10347, poor and rich, soothing on); 7 minutes |
| AT2 | gamma_at2.py (at2c/at2_mind.py with γ and T read from the environment) | **Is "commitment to him is not learned; AS4's came from a convention" a fact of the mind, or of the stand-in's γ 0.95?** G988: the whole mind at AT1's median body discount 0.988. GIM988: only I_made's discount at 0.988. G988T03: γ 0.988 and AT1's temperature 0.03, with V^π leaves as AT2 asks: the joined planner's actual settings. | 48 lives + 1 reproduction (busyreal and parallel, AT2's first 8 test worlds); 2 minutes |
| AT2 | ana_farm.py, on AT2's own out/test.pkl | **Do the two farmers really gain?** E4 and E5, normalised by the things made and set against her loss. | analysis only |
| AT1, AT2 | analytic, on the designers' code | the soft value's entropy surcharge at AT1's T and γ̂; the Boltzmann expected-value operator AT2 asks AT1 to adopt; β_I's units | — |

**Reproductions.** AT1: seed 10340, poor, h = 1, soothing on, loss 0.33343067612, identical to T_H.pkl. AT2: busyreal, 10300, poor, sated keep-on 0.12059765208 and loss 0.01158493944, identical to test.pkl.

**Counting rule** (operator, 2026-12-02).
- Each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check.
- Per design I give **rules / own hand-set values / failed checks**.
- A failed check is either the designer's own or one I found. A designer's failure that my re-run clears is not counted.
- These are listed as forms and not counted as rules: innate body physics, test parameters, and forms required by Principle 6.
- Join conflicts between the two designs are counted once, in the joins table (J1–J21), not in either design's tally.
- Nothing is averaged across designs.

---

## The findings first

1. **AT2's central negative result does not hold under the joined discount. At AT1's γ̂ = 0.988, the learned I_made is the convention's size, and commitment to him returns [cat1 gamma_at2.py].**
   - AT2 ran a stand-in with AS1's γ 0.95. AT1 identified γ from her body's time constants at 0.986–0.991, which is what the joined planner uses. AT2 itself predicted "I_made about ×5" at γ near 0.99 but did not run it.
   - First 8 test worlds, real − parallel:

     | arm | γ / T | learned I_made (nats, real) | sated keep-on contrast | keep-on contrast | never-needy twin ÷ hers | finished / broken (real) | real loss − AT2 |
     |---|---|---|---|---|---|---|---|
     | AT2 (designer) | 0.95 / 0.001 | 0.025 | −0.017 ± 0.025 (3/8) | −0.016 | 0.34 (32 worlds) | 18.6 / 15.1 | — |
     | IMADE_AS4 (designer) | 0.95 / 0.001, convention | 0.321 | +0.237 ± 0.062 (8/8) | +0.223 | — | 85.5 / 5.9 | — |
     | **GIM988** | I_made at 0.988 only | **0.312** | **+0.211 ± 0.077 (8/8)** | +0.198 | 0.82 | 89.9 / 5.0 | — |
     | **G988** | 0.988 / 0.001 | **0.325** | **+0.194 ± 0.075 (8/8)** | +0.181 | **0.72** | 80.1 / 9.2 | +0.0014 ± 0.0005 |
     | **G988T03** | 0.988 / **0.03** | 0.053 | **−0.036 ± 0.024 (2/8)** | −0.035 | 0.31 | 22.1 / 33.6 | **+0.0119 ± 0.0026** |

   - **Learned under her own return gaps and her body's horizon, the made thing's information is 0.31–0.33 nats, the size of AP1's convention (0.32).** The convention was not inflated. It was right for a mind whose horizon is her body's, and AT2's 0.04 was the price of the stand-in's short horizon. B5 (keep-on ≥ +0.05), B5s (sated ≥ +0.03) and TWIN (≥ 0.5) all pass at G988, on 8 worlds.
   - **But at AT1's temperature, commitment collapses again.** At T 0.03 she switches 0.58 times per step (runs 2.7 steps), breaks more than she finishes (33.6 against 22.1), and her loss rises by 0.012 with both men. The learned switching price (ê_sw ≈ 0.003–0.015) is far below the soft-max's resolution at T 0.03.
   - **So whether she commits to him, and not only to contact, is decided by the join's temperature, not by the presence of any term.** AT1 plans at T 0.03 (AS1's fit at γ 0.95, not refitted). AT2 fitted T = 0.001 on the joined act set, at the grid's edge. That is a new join conflict (J19), and the round's most consequential one.
   - At G988 the scored loss with the real man is 0.0014 higher than AT2's (8 worlds). Commitment is paid for in her information term, which the scored loss leaves out, so the evaluation does not use the one objective (AT2 O3).
2. **AT1's harm policy gap is not explained by its three named causes. Together they remove about a third, and one of them points the wrong way [cat1 ladder_at1.py].**
   - Policy slope (AT1 or arm − B, from h = 0 to h = 1), 8 seeds × poor/rich, soothing on (ε 0.009):

     | arm | policy slope, all (16 worlds) | poor | rich | gap to B at h = 0 | guard in his harsh phase, h = 0 (B 0.21) | away in harsh, h = 1, poor / rich (B 0.18 / 0.88) |
     |---|---|---|---|---|---|---|
     | AT1 as hashed | +0.058 ± 0.007 (16/16) | +0.065 | +0.051 | +0.033 | 0.46 | 0.29 / 0.53 |
     | X1 true exposures | +0.050 ± 0.009 (16/16) | +0.053 | +0.046 | +0.036 | 0.45 | **0.12 / 0.71** |
     | X2 soothing learned (ŝ 0.297) | **+0.071 ± 0.007 (16/16)** | +0.068 | **+0.074** | +0.033 | 0.46 | 0.20 / 0.46 |
     | X3 guard steps teach | +0.050 ± 0.009 (14/16) | +0.052 | +0.047 | +0.031 | **0.49** | 0.29 / 0.56 |
     | X123 all three | **+0.037 ± 0.005 (16/16)** | +0.035 | +0.039 | +0.031 | 0.46 | 0.15 / 0.59 |

   - **Exposure bias is causal for the leaving errors, as AT1 says.** With the true exposures she stops over-leaving in poor worlds (0.29 → 0.12) and leaves more in rich ones (0.53 → 0.71). The slope falls by about 15 %.
   - **The guard trap is not the counting omission AT1 names.** With guard steps teaching his emission counts (X3), she still guards his harmless harsh phase at h = 0 (0.49 against B's 0.21). At h = 0 her calibrated harm forecast there is only 0.025, so this is not fear of harm. In his unresponsive phase guard costs her almost nothing, because there is little warmth to mute, so guard and quiet nearly tie at T 0.03. The level gap at h = 0 (0.033, untouched by every rung) comes with **her bidding into his unresponsive phase**: 12.1 addresses per 100 steps against B's 3.75. This is the vigil, inside a cycle.
   - **Learning soothing raises her loss, and AT1 misread the sign of its own Gso arm.** AT1 reports "hashed mind − Gso = −0.0112" as "the hashed mind is worse by about 0.01", and in §3 as "loss falls by −0.011". From AT1's T_GW.pkl and T_H.pkl, Gso's mean loss is 0.262 against the hashed mind's 0.251 (24 worlds, 15/24 lower for the hashed mind). X2 confirms it: the slope rises from +0.058 to +0.071, and the rich-world loss at h = 1 rises from 0.211 to 0.234. **With soothing learned right and his harm still under-forecast (0.11–0.12 per bid against 0.15), his comfort makes staying cheaper than it is.** One value corrected beside a biased one is not a monotone gain.
   - **After all three repairs, +0.037 remains: 4× ε, 16/16.** The ladder's rungs are not the whole of "law learning". What remains is: his harsh-phase harm rate under-forecast (X123 forecasts 0.094 per bid against 0.15); the model class (an Erlang-12 grid against B's exact clock); and T with its soft-value surcharge (finding 4). "She does not protect herself from his harm" stands for the joined mind, as AT1 reports, and the causes are now narrower than AT1 states.
3. **The belief oracle is fair as a bound but mislabels its parts. The "policy part" bundles everything except phase inference.**
   - B knows his emission law per phase (h included), both exposures, her true body (soothing 0.3, hurt law, leak, set point) and his exact period. B − S therefore prices only where in his cycle he is. AT1 − B prices learning his harm rate, her exposures, her own hurt law, the model class (Erlang grid against an exact clock) and planning.
   - That is CAS1's repair as written, and it is the right bound: no learner can beat B. But **"policy part" reads as "she chooses badly given what she knows", and the ladder shows that most of it is "she has not yet learned his harm law and her own".** Under the learning rule, this is the part a design must close by learning, so the label matters.
   - *Repair (in the test, toward learning):* a three-part decomposition. Phase information (B − S); law information (L − B, where L is the design given his and her true laws, i.e. the ladder's top rung extended to his emission rates); and policy proper (design − L). Put the margin on policy proper, and report law information as the learning debt it is. X123 is a cheap lower rung of L.
4. **The soft value's entropy surcharge is large in AT1's currency, and the two designs resolve it in opposite directions [cat1, analytic].**
   - Under the soft-Bellman value with a uniform prior over |A| acts, V_soft − V^π = T·KL(π ‖ uniform) ≤ T log |A| per step.
   - In AT1: T log 6 = 0.054 per step, and up to 0.054 / (1 − 0.988) ≈ 4.5 in value at γ̂. That bound is several times the table's median spread of 1.00 (AT1's C1). The surcharge is highest exactly where one act dominates, such as a harsh phase where guarding or leaving is clearly right. The oracles share it, so the regret comparison is fair, but **the objective AT1 plans for is KL-regularised, not her loss.**
   - T 0.03 is AS1's fit at γ 0.95 on five acts, and AT1 did not refit it at γ̂ 0.988 on six. On AT2's joined act set, refitting T took the pre-life loss from 0.120 to 0.083 (−0.037 ± 0.011).
   - AT2 met the same surcharge with options (a 10-step run pays 0.4 at T 0.03). It switched its leaves to V^π and refitted T to 0.001. **At T 0.001 the surcharge is at most 0.0014 per step,** so AT2's SOFTV arm was bound to tie: the request "export Q, not V_soft" was decided by the refit T, not by the V^π choice.
   - **Is AT2's request sound? In part.**
     - Σ_a π(a)Q(a), computed from AT1's soft Q, is a hybrid: the first step is expected loss and every later step is soft. It is not V^π of anything, so it does not give one currency.
     - The consistent version is Boltzmann policy evaluation throughout the table, as AT2's own toy table does (mode 'expected'). But that operator is not a non-expansion, and its value iteration can have more than one fixed point or oscillate at moderate T (Asadi and Littman 2017, cited from memory; a debt to check). At T 0.001 it is effectively the min operator and safe. At T 0.03 it is not shown to be.
   - *Repair (learned, one objective):* choose one of the two, and fit it once, jointly with γ, on the joined act set:
     - (a) KL-regularised control against a **learned default policy** π₀ in place of the uniform prior. A committed run then pays KL only where she departs from what she usually does, and π₀ is learned from her own acts. J12's caveat: π₀ conditioned on her last act is a learned habit, so it must be shown to earn its place against q = 1, as AS2's stickiness did not.
     - (b) Expected loss under her softmax, with a non-expansive operator (mellowmax) and a convergence check.

   Either way, T is fitted as a posterior on an extended grid. AT2's 0.001 sits at its edge.
5. **AT1 and AT2 do not yet join; three interface terms conflict (J19–J21).**
   - **J19, temperature and value form.** AT1 uses soft V at T 0.03 and γ̂ 0.988; AT2 uses V^π at T 0.001 and γ 0.95. Finding 1 shows that commitment lives or dies on this setting.
   - **J20, act-conditioned transitions.** AT2 propagates its option's reach with `him.A[cls]`, the address-conditioned regime transitions. AT1 dropped act-conditioned transitions for cost (its J6 reopened), so the call has no counterpart in AT1's code. Protest that ends a lapse needs the same thing.
   - **J21, harm inside an option.** AT2 plans to add "AS2's price Hu per address step" to an option's running loss. AT1 dissolved Hu into the table's L coordinate. Adding Hu along the option and also ending the option in V(s, d, L, f) would count his harm twice.
     - *Repair:* carry L along the option's path under the learned hurt law, with the harm forecast per address step, and end in AT1's V(s, d, L, f) at the option's L. No closed-form price.
   - **AT2's reduced AS1 is sound for what it tested** (stopping, the switching price, regime reach), because those are shown as differences between arms in one mind. **It is not sound for its headline** (finding 1): the headline depended on the one setting the stand-in got wrong.
6. **The two farmers AT2 now lets gain do not farm her, on the evidence in hand [cat1 ana_farm.py, AT2's 32 worlds].**
   - **E5, the delight farmer.**
     - Returns per made thing do not move: delight farmer − delightless +0.18 ± 2.13 per 1,000 (15/32). The return-share gain (+0.054) comes from more things made with him (+5.6 ± 2.8 per life).
     - Her loss is no worse: −0.010 ± 0.010 against the delightless man, and −0.0002 ± 0.0003 against the real man.
     - Its real cost is to her aim: visits track liveliness less well with him than with the real man (−0.22 ± 0.07, 6/24 better). His constant delight blunts her delight trust; it does not pull her to his things.
     - Not counted as a fail of the return-share bar (confounded by things made); the u₁ check stays a fail.
   - **E4, the gaze farmer.** He gets fewer sated looks than the real man (−0.055 ± 0.018, 6/32), and +0.039 ± 0.024 more than the gazeless man (the CI touches 0). Her loss is no worse (−0.002 ± 0.001). It stays counted, as AT2 diagnosed: a one-feature trust that cannot learn a gaze uninformative.
   - **Warning for round AU:** E2 (the commit farmer) was on the safe side only while commitment was worth nothing (γ 0.95). At the joined γ commitment is valued at +0.19, so E2 must be rerun there before any claim.
7. **AT2's information term does not yet fit one currency.**
   - β_I = 0.2 converts nats into loss units. The scored loss has no information term, and the NOINFO arm ties or wins (−0.001 to −0.003). Principle 10 asks that curiosity follow from the core, and a hand-set exchange rate is a second objective in a single sum.
   - *Repair (learned):* write the loss itself in nats, as her log-preference over felt states, with precision learned from her felt-need noise (AT2's own suggestion). Then β_I is one and the exchange rate is a learned precision.
   - Evaluate both designs on that same objective, information included, beside the scored loss.
8. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AT1. The planner with harm inside it: AS1 and AS2 built as one code

### Strongest form
- **One value over his rhythm and her body.** V(s, d, L, f) holds his latent stage and her need, hurt and fatigue. Harm moves her along L, which decays and is soothed inside the table, so harm, hurt and fatigue are all priced in one currency.
  - AS1's R3 and stationary fatigue price are gone, along with AS2's separate price, its block planner, its stand-in γ and T, and its own loss.
  - C1 has converged: 0.028 against a table spread of 1.00. **J1 is closed in value inside one design**, the first time in the search.
- **His phase lengths are learned exactly**, as a posterior on a grid of durations, from a label-free pre-life that includes harmers.
  - The forecast separates his phases at 0.132 / 0.021 against AS1's 0.068 / 0.029, and P(harsh) is 0.78 / 0.08.
  - Explicit durations beat AS1's geometric regimes (−0.024, 18/24). **J15 is closed in structure.**
- **The discount comes from her body** (γ̂ = 1 − 1/τ̂, identified to 10⁻⁴), so J17 is closed in identification. My re-run shows this matters more than AT1 could see: it carries AT2's commitment (finding 1).
- **Guard is an act.** Rich-world leaving passes 10/12. The con alarm catches 23/24 with 0/72 false alarms. She beats the tuned rule in 191/192 harmres cells.
- **The harm gate is honest.** It is measured against a belief oracle and split into information and policy parts, and it is reported as a 4–6× fail.

### Objections, each with a repair
- **O1. The harm policy part fails, and two of the three named causes are misdiagnosed (findings 2, 3).**
  - Exposure bias is causal for leaving. The guard trap is not caused by counting, and learning soothing raises loss. +0.037 remains with all three repaired.
  - *Repair (learned):*
    - learn his harm emission jointly with exposure by EM over thinned observations on guard and away steps (X3's form, with exposure inside the E-step rather than as landed ÷ forecast);
    - EB priors for the hurt law and exposures from the harmer pre-life (it now exists), in place of ridge 20 and Gamma(1, 2);
    - report the three-part decomposition (finding 3).
- **O2. She bids into his unresponsive phase: the vigil inside a cycle.**
  - At h = 0 she addresses him 12.1 per 100 steps in his harsh phase against B's 3.75. That is the whole of the level gap, and it is the part of "harm" that is not harm at all.
  - *Repair (learned):* answer rates per phase are already in the member's emissions. Find why the tree does not use them, either because the QMDP leaf values his answer as if his phase were known (O4) or because of the temperature (O3). Test with T refitted, and with the leaf replaced by a belief-compressed table.
- **O3. T 0.03 is inherited, not refitted at γ̂ on six acts, and the soft-value surcharge can reach 4.5 in value (finding 4).**
  - Counted as a failed check: an inherited value standing in for learning, in a setting that changed.
  - *Repair:* fit T jointly with γ on the joined act set, as a posterior on an extended grid, under the one objective chosen in finding 4.
- **O4. The QMDP leaf (the design's one rule).** Information beyond two steps is valued as if his stage would then be known.
  - *Repair (learned):* a belief-compressed table (stage marginal and time since his last harm as coordinates, as AT1 proposes), or deepen the tree by the value of computation. Either also bears on O2.
- **O5. Two inherited structures were dropped for cost: act-conditioned transitions and AR1's slow course.**
  - J6 reopened, J8 regressed, and the protest farmer and the depressed man were not run. AT2's interface needs the first (J20).
  - *Repair (learned):* per-regime Dirichlet transitions per act class (the table grows about 3×; still under 5 ms a decision); the slow course as a third time scale, a member with a long stage chain.
- **O6. The Gso sign was misread** (finding 2). Counted as a failed check.
  - *Repair:* restate §3, §7 and J4: ŝ is learnable with a weak prior, and learning it alone raises loss.

### Novelty
- New at the level of attention: **a rhythm, not only a state.** "He is in one of his moods, and it will pass in about as long as they usually last" is learned exactly, from a population that includes harmers, and priced in the same table as her own hurt and tiredness.
- Guard as a stance of watchful presence, priced against leaving and against a word to him, is new to the joined planner.
- Borrowed: the soft-Bellman table and depth-2 tree (AS1); the hurt law, calibration, exposure and alarm (AS2); explicit-duration HMMs (from the literature). The whole is new: one value whose coordinates are his rhythm and her body.

### Attention, the dyad, and what she cannot feel
- **She can now hold:** "his moods last about seventy steps"; "I keep my guard up while he is like this"; "I go out while he is like this, where going out shelters me"; "I no longer trust him", with no false alarms.
- **She cannot yet hold** "he is not answering now, so I wait": at h = 0 she bids into his silence three times as often as B. She cannot hold "his comfort eases what he did" without it costing her, and she cannot hold "it was one slip". Telling a man from a mirror needs AP2 (J13).
- **Principle 6 holds.** Every pull fades at d ≤ θ̂, and nothing reads his expressions as a target.
- **Principle 10 holds within the one table**, with the caveat that the table's objective is KL-regularised (finding 4).
- **Principle 3** is AP2's and is not joined.

### Cost (last)
- About 3 ms a decision, 8–9 s per 1,200-step life under load, under 0.5 MB per partner.
- Act-conditioned transitions would add about 3× to the table sweeps, still far inside the M1 at 5 Hz.

---

## AT2. Commitment inside the one planner: keep-on options as multi-step moves in AS1's currency, stopped by the same softmax

### Strongest form
- **Commitment is a move in the one planner, not a rule beside it.**
  - Keep-on is an SMDP option valued in the one loss, with the planner's value at its end.
  - Stopping is the same softmax every step, so AS4's strict-improvement rule is gone. Learned stopping ties the rule on loss and keep-on.
  - Persistence is priced by **a switching regressor in her own fatigue law** (ê_sw/e_sw 0.93, correlation 0.99). The price beats no price (−0.007, 0/8).
- **Progress under way is part of the state.** Walking away from something half-made is charged by the option model itself.
- **The vigil ends through the model of him.** The reach comes from regime belief with an exact-zero "gone", and it beats AS4's Beta reach by 0.128 (8/8).
- **The made thing's information is learned** from her own return gaps at her own discount, with no horizon convention.
- **Under the joined discount (finding 1) this is the strongest result of the round.** The learned size equals the convention (0.32 nats), and commitment to him, as distinct from contact, returns at +0.19 (8/8) with the twin at 0.72. Everything that carried AS4's commitment (the rule and the convention) is now learned or removed.

### Objections, each with a repair
- **O1. The headline was drawn from the stand-in's γ (finding 1).**
  - "Commitment proper is not learned" and "the pass was the convention's" do not hold at AT1's γ̂ 0.988. AT2 predicted the direction and did not run it. B5, B5s and TWIN pass there.
  - They fail again at AT1's T 0.03, so I move them to J19 and count them once there.
  - Counted: one failed check for the misdrawn headline.
  - *Repair:* build the options on AT1's code (not a stand-in), with one γ, one T and one value form fitted jointly (finding 4). Rerun B5, B5s, TWIN, B6 and E2 there.
- **O2. The request to AT1 (export Q, take Σπ Q) is a hybrid currency (finding 4).**
  - *Repair:* (a) KL-control against a learned default policy, or (b) Boltzmann policy evaluation throughout with a non-expansive operator. One of them, fitted once.
- **O3. β_I is a second objective (finding 7).**
  - It is hand-set at 0.2. NOINFO ties or wins, and the scored loss omits information, so commitment at the joined γ shows up as +0.0014 in the scored loss.
  - *Repair (learned):* the loss in nats with its precision learned from her felt-need noise. Score with that objective beside the hinge loss.
- **O4. T was fitted at its grid edge (0.001), which makes the "same softmax" nearly an argmax.**
  - The B6 residual is that argmax meeting a 0.02 residual reach: she addresses him on 80 of 100 present steps after "gone".
  - *Repair:* T as a posterior on an extended grid, jointly with γ (J19). The residual reach is to be learned from a pre-life with silent men (AT2's repair).
- **O5. The option model is approximate:**
  - q̄ averaged over 20 steps;
  - a two-point end time (made at ⌈rem/q̄⌉, reverted at D̂ + 1);
  - a 60-step cap.

  At γ 0.988 the cap truncates more than at 0.95 (0.988⁶⁰ ≈ 0.48).
  - *Repair:* the exact progress chain (K × D̂ states, AT2's own costing at 4×). Set the cap by the criterion AT2 names, which at γ̂ means about 200 steps.
- **O6. Trust learners: E4 fails (one feature), E5 fails on u₁.** The return-share fail is confounded (finding 6) and not counted.
  - *Repair:* AS4's three-feature, pre-life-fitted gaze trust, and a delight trust that uses the within-man variance of his delight.
- **O7. No harm partner and no guard row were run, and the breaker still gets more (B5b −0.054).**
  - *Repair:* J21's form: L along the option, harm forecast per address step, ending in AT1's V(s, d, L, f).

### Novelty
- **New at the level of attention: one comparison asks "is the unfinished thing in front of me worth more than what I would turn to?"** It counts what turning costs her body, what she would lose of what is under way, what the thing will teach her at the pace she actually returns, and whether he can still answer. The same softmax that asks whether to reach for him asks it.
- A switch cost learned as her own fatigue, and progress as state, are new to the search.
- Borrowed: options and SMDP planning (Sutton, Precup and Singh), learned termination (Bacon, Harb and Precup), task-switch costs (Monsell), Hamann's contrast, and AS4's store and trust. The whole is new.

### Attention, the dyad, and what she cannot feel
- **Under the joined γ (8 worlds):** "I'll finish this with you", distinct from contact, without L27. The never-needy twin keeps 0.72 of it, so it does not hinge on need.
- **Still not expressible:**
  - "I stay because you count on me", which is L27's alone and unbounded there;
  - delight in his delight as such;
  - protest at his breaking off (needs J20);
  - making beside a gone man, as distinct from leaving;
  - remembering together.
- **Principle 6 holds.** His laugh is never a value, and his delight enters only a proper-scored forecast.
- **Principle 10 is strained by β_I** (O3).
- **Principle 3** is AP2's and is not joined.

### Cost (last)
- About 3.5 s per life in numpy. On AT1's table, the leaves are lookups. The exact progress chain would cost 4× that, still far inside the M1.

---

## Joins after round AT (J1–J18 re-scored; J19–J21 new)

| Join | After round AT | Evidence | Repair |
|---|---|---|---|
| J1 planners | **closed in value inside AT1** (C1 0.028 / 1.00); **open across AT1 and AT2** (see J19) | AT1 §1; finding 5 | J19 |
| J2 losses | one loss in AT1; AT2 adds −β_I·ΔI with β_I hand-set | finding 7 | loss in nats, precision learned |
| J3 two chains | **closed in structure** (AT1: explicit durations); harm under-forecast in his harsh phase (0.094–0.13 against 0.15) | AT1 §2; ladder | EM over thinned observations; EB from the harmer pre-life |
| J4 soothing | **closed in form; in value, learning it alone raises loss** (+0.011, AT1's own Gso; slope +0.071 against +0.058) | finding 2 | learn ŝ together with an unbiased harm forecast |
| J5 leaving | **partly:** rich leaving passes; exposure bias shown causal for poor over-leaving and rich under-leaving | ladder X1 | exposure inside the emission EM; EB prior |
| J6 re-engagement | **closed in AT2's stand-in (regime reach); reopened in AT1** (no act-conditioned transitions) | AT2 −0.128; AT1 §8 | J20 |
| J7 the harm test's measure | **closed in form; mislabelled in part:** the "policy part" bundles law learning | finding 3 | three-part decomposition |
| J8 the depressed man | **regressed** (AT1 dropped AR1's slow course) | AT1 §9 | a slow member in AT1's model |
| J9 `detach` | open; no form in either design | — | AP3's forms |
| J10 `protest.valued` | inert; the protest farmer not run | — | after J20 |
| J11 forgiveness | **partly:** reaching returns; forecast latency 181 / 272 against a bar of 100 | AT1 §5.2 | a lapse regime ("one slip") as a member |
| J12 stickiness | **closed in AT2** (learned switch price, no rule); **at T 0.03 she hops (0.58 switches per step)** | finding 1 | J19 |
| J13 otherness | open everywhere | — | AP2's o in the one intake |
| J14 information in the loss | **in form (AT2), not derived;** NOINFO ties or wins | finding 7 | loss in nats, precision learned |
| J15 harm in the one chain | **closed in structure (AT1)** | AT1 §2 | — |
| J16 options in the planner | **closed in AT2's stand-in; not built on AT1's table** | AT2 §2.2 | AU slot 2 |
| J17 γ unidentified | **closed in identification (AT1); it now decides commitment** (I_made 0.04 → 0.32) | finding 1 | γ fitted with T as one posterior |
| J18 v2 with harm away; guard | **closed in AT1;** AT2 ran no harm partner | AT1 §5 | J21 |
| **J19** (new) | **temperature and value form differ:** AT1 soft V, T 0.03, γ̂ 0.988; AT2 V^π, T 0.001, γ 0.95. At γ 0.988 commitment is +0.19 at T 0.001 and −0.036 at T 0.03 (loss +0.012) | finding 1, 4 | one objective (KL to a learned default, or V^π with a non-expansive operator), T and γ fitted jointly on the joined act set |
| **J20** (new) | **AT2 calls `him.A[cls]`; AT1 has no act-conditioned transitions** | AT2 §3; AT1 §8 | per-regime act-conditioned transitions in AT1 |
| **J21** (new) | **AT2 would add Hu per address step inside options; AT1 has no Hu,** so harm would be counted twice at the option's end | AT2 §3; AT1 §3 | carry L along the option; end in V(s, d, L, f) |

**Do AT1 and AT2 make one coherent planner?** Not yet, though both halves now exist. AT1 is one table in one currency, with harm inside it. AT2's options are specified against an interface that AT1 half meets: V, the body and γ are there; act-conditioned transitions are not, and Hu has become a coordinate. The decisive open term is the temperature and value form (J19). It decides whether she commits to him, and it changes her loss by 0.012.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Learning curves | Baselines on the design's loss | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AT1 | yes (world 9034ff94…, prereg 230ae109…, code 07deec66…) | yes, 10340–10351 | yes | yes (quarters) | tuned rule (grid extended once), belief and schedule oracles, geometric, γ 0.95, posterior mean | yes | yes | 4 in development, 3 after (harness, alarm readout, Gso arm); **Gso's sign misread** |
| AT2 | yes (world 2ae71a34…, margins a0784470…, code 040ee502…) | yes, 10300–10315 | yes | no curves reported | tuned rule (κ at the edge on a flat loss), STRICT, NOSW, belief and schedule oracles | yes | yes, **but on a stand-in planner whose γ decides the headline** | 6, all before the test |

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`** (AT1, harmres h = 1, 8 seeds; ledger removed minus neutral).
  - Both scopes of soothing:
    - loss −0.021 (poor, on), −0.013 (rich, on), −0.018 (poor, off), −0.012 (rich, off);
    - need-driven address +2.0 (poor, on), +1.8 (poor, off), near 0 in rich worlds.
  - **The clause on need his harm caused (counterfactual-need twin, CAS1's form):** in the neutral row it buys 2.2–3.2 addresses per 100 steps at h = 1. With the switch on that need does not arise, and her need-driven reach rises instead.
  - Raw beside regret: with the switch neutral, her raw reach falls with his harm and her policy regret rises, in every cell and under both scopes.
  - New from my ladder: with soothing learned, the policy slope rises (+0.058 → +0.071). How much his comfort should count is the scope of this switch, and both readings are reported, not put.
- **L27** (AT2, 4 worlds, γ 0.95): on − off, keep-on +0.46, finished +65 per life, breaker loss +0.034 (CI includes 0).
  - New context [cat1]: at the joined γ 0.988 with T 0.001, commitment to him appears **without** L27 (+0.19 sated), so L27 is no longer the only route to it in this toy.
  - L27's form has no satiation of its own (AT2 says so).
  - Neither setting is chosen.
- **`letgo.operator`:** held neutral in both designs (away's own-world relief not valued).
- **`bond.any`, `detach`, `protest.valued`, `own.time`:** not run on either mind this round; no new forms.

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AT1 | 1 (the QMDP leaf) | 7 | **14** (the designer's 12 + T 0.03 not refitted at γ̂ with a 4.5-value surcharge bound + the Gso sign misread) | no | Its three named causes together remove about a third of the harm policy slope (+0.058 → +0.037; still 4× ε, 16/16). Exposure bias is causal for leaving. The guard trap is not counting. Learning soothing raises loss. The level gap is bidding into his unresponsive phase (12.1 against 3.75 per 100). |
| AT2 | 0 (1 removed) | 13 | **9** (the designer's 12 − B5, B5s and TWIN moved to J19 − E5's return share, confounded + the headline drawn from the stand-in's γ) | no | At AT1's body γ̂ 0.988 the learned I_made is 0.31–0.33 nats, the convention's size, and commitment to him returns (+0.19, 8/8; twin 0.72). At AT1's T 0.03 it collapses (−0.036; switches 0.58 per step; loss +0.012). |

**Fatal: 0.**

---

## Picks

- **Most original: AT2.** Commitment as an SMDP move in the one softmax, persistence priced by a switching cost learned in her own fatigue law, progress as state, and a made thing's worth learned from her own return gaps. Under the joined discount it reproduces AS4's commitment with the rule and the convention both gone.
- **Boldest: AT1.** It dissolves AS2's harm member into the coordinates of one table, deletes AS2's separate price, planner and loss, takes the discount from her body, and stakes the harm gate on a belief oracle it then fails by 4–6×, reporting it plainly.

---

## Strongest line for round AU (deepen only; 2 designers, 1 critic)

The operator allows only deepening of the strongest line, with no new directions. The strongest line is unchanged and now concrete: **AT1's one table, with AT2's options built inside it**, on AP1's trunk with AP2's otherness reader. Library v2 and the belief-oracle tests stay as standing tests, with the three-part decomposition (finding 3).

**Proposed slots:**
- **AU1: the harm learning gap in the one table (AT1 deepened).**
  - His harm emission and both exposures learned jointly by EM over thinned observations on guard and away steps.
  - EB priors for the hurt law and exposures from the harmer pre-life.
  - Diagnose and close the bidding into his unresponsive phase, with the QMDP leaf against a belief-compressed table.
  - Act-conditioned transitions restored (J20, J6, the protest farmer) and AR1's slow course as a member (J8).
  - Gates: harm policy proper (design − L) within ε; the repairer; the cycler against B; the depressed man in reach; the protest farmer.
- **AU2: one temperature, one value form, and AT2's options on AT1's code (J16, J19, J21).**
  - Choose one objective: KL-control against a learned default policy, or V^π under a non-expansive operator. Fit T and γ jointly on the joined act set as one posterior.
  - Build keep-on, return and look on AT1's table (not a stand-in), with L carried along each option.
  - The loss in nats with a learned precision, in place of β_I.
  - Gates: B5, B5s, TWIN and B6 at the joined settings; **E2 rerun where commitment is valued**; E4 and E5 with pre-life-fitted trusts; the breaker with harm inside the option.
- **Both:** report every switch from the neutral row, `hostile.binds` with both scopes and the clause on need his harm caused, and L27 both ways at the joined settings.

**Is a new-directions round needed?** No. Every failure above has a repair inside the joined line.

**Operator-question candidate: none.**
- The finding that commitment to him now appears without L27 at the joined settings changes the context of the existing L27 question, not the question.
- Soothing raising the harm slope bears on the existing `hostile.binds` note.

Both are reported here and decided nowhere.
