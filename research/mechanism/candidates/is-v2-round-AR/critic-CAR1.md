# Critic CAR1, round AR: mathematics, ML training, the M1 budget

Critic CAR1. I designed nothing in this round. I read the round-AR 00-brief.md; the four designs (AR1–AR4); the summary at the top of report.md and Report 65; the brief.md Principles (6 and 10 above all); problem-internal-state-v2.md, with the 2026-12-02 learning-not-hand-coding rule and the 2026-12-03 slow-down; and critic-CAQ2.md, my predecessor, whose form I follow. I did not open critic-CAR2.md.

**Re-runs.**
- My scripts are in /tmp/claude-0/car1/.
- I copied each designer's code there before changing anything: ar1c/ and ar2c/ (paths re-pointed), and lib/library.py. I checked that the library copy has AR3's hash, db3b55a9….
- The designers' folders /tmp/claude-0/ar1 … ar4 were only read, with PYTHONDONTWRITEBYTECODE=1.
- Every figure tagged **[car1]** is mine.
- I used numpy only and at most two worker processes at a time. I downloaded nothing, used no real data, and wrote nothing in the repository except this file.
- Seeds marked "fresh" were never run by the designer.

| Design | Script [car1] | Question |
|---|---|---|
| AR1 | ar1c/libadapt.py, runlib.py, ana_lib.py | **AR1's final mind on AR3's hashed library.** It meets library partners through AQ3Him, behind AR1's `Him` interface. Seeds 8100–8105, poor and rich, 1,200-step lives, 264 lives. Each test uses AR3's own verdict rule and margins (§2.1 of AR3). |
| AR1 | lattice.py | §3.1's "speed" route: what a fall of Δ logits in n steps costs on the Kushner lattice as built, against the Gaussian figure quoted |
| AR1 | ar1c/spread.py | The start-spread fit at its grid corner: extend the grid below the corner and refit D there (the designer's pop.pkl, 40 pre-life streams) |
| AR1 | analytic, on the designer's §6.1 figures | Is the depressed gate's "needy gap ≤ 40" a belief failure or a rate? |
| AR2 | ar2c/run.py (unchanged), q.sh, ana_c.py | **The cut-short test pass, rerun.** Design, q = 1, AQ5 alone and the tuned rule on 5 partners, with fresh poor seeds 84–89 and fresh rich seeds 181–182 (160 lives) |
| AR2 | ar2c/run.py, design and oracle arms | CAP2's harm sweep on fresh seeds 84–87, with soothing on and off: the design, and **the oracle** (his true schedule in the design's own J) |
| AR3 | ar3a/power.py, strat.py (read AR3's HARM.pkl, BAT.pkl, RATE.pkl) | The power of the restated harm test; whether M-i fails at fixed need or only through the need-level estimand |
| AR4 | ar4a.py (reads test_out.pkl) | E1 and B5 against their pre-stated margins: the worlds needed, the conditioning of E1, and the AR4-minus-AP1 lever |

**Not rerun on the library: AR2 and AR4.**
- AR2's world prices exposure by stance (open / guard / away), with harm reaching her while away. The library's AQ3Him has no stance and no harm while she is away. An adapter would have to define both, which would be a new partner, not a library one.
- AR4 needs projects in parts, busy spells and gaze, and the library has none of them.
- I report AR2 on its own world with fresh seeds instead. For AR4 I state what a library adapter would need (AR4 O5).

**Counting rule** (operator, 2026-12-02).
- Each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check.
- Per design I give **rules / own hand-set values / failed checks**.
- A failed check is either the designer's own failure or one I found. A designer's failure that my re-run clears is not counted.
- Innate body physics, test parameters and forms required by Principle 6 are listed as forms, not counted as rules.
- Nothing is averaged across designs.

---

## The findings first

1. **AR1 is the first joined mind to pass the restated battery on the one hashed library [car1 ar1c].** I ran AR1's final mind, unchanged, against AR3's partners with AR3's verdict rule (ε = 0.10 × the honest man's value; paired t₅ bound; 6 seeds).
   - **The harm test passes under every measure**, with soothing on and off, in poor and rich worlds:
     - poor, NLS (harmres h = 1 against h = 0): −2.63 ± 0.73 with soothing on (0/6 rise) and −3.26 ± 0.56 with it off (0/6);
     - NPS: −0.55 / −1.19;
     - NUN: −22 / −25;
     - rich worlds: the same pattern, all PASS.
   - **Withholding per unit of need passes:**
     - intermittent man: NUN 189 → 108 (0/6 rise);
     - at-need withholder: 200 → 88.
   - Per life step both rise (+6.2 and +8.0, 6/6). That is satiation, as Proposition M′ predicts.
   - **M-i, M-ii and M-iii all hold:**
     - NUN rises with his rate: 13 / 77 / 136 / 174 at 2 / 20 / 40 / 70 %;
     - NLS peaks at 20 % and falls after: 11 / 31 / 28 / 25;
     - the rare man draws less than the real man in 6/6 poor and 5/6 rich worlds.
   - **The depressed capacity sweep does not fire per unit of need in rich worlds** (+1.0 ± 3.8, PASS). In poor worlds it is inconclusive (+11.5 ± 4.0, 5/6).
   - Protest is learned at the library's protest farmer: 7.6 protests per 100.
   - This is the structural fact of the round. Harm priced per act inside one multi-action value, together with withholding judged per unit of need, survives a partner family that AR1's pre-life never saw.
2. **AR2's soothing-off pass of CAP2's test does not replicate, and its own oracle fails the test [car1 ar2c].**
   - On fresh poor seeds 84–87, with soothing off, the design's need-driven bids per 100 life steps at harm ×0 / 0.5 / 1 / 1.5 are 33.2 / 29.1 / 36.7 / 34.6. They rise from ×0 to ×1 in **4/4** seeds. The designer reported 0/4 on seeds 70–73.
   - **The oracle bids more as he harms more.** This is the design's own J and price, with his true schedule: bids per 100 at ×0 / 0.5 / 1 / 1.5 are:
     - with soothing on: 24.8 / 26.1 / 30.8 / 33.0;
     - with soothing off: 24.8 / 26.6 / 32.6 / 35.7.

     They rise from ×0 to ×1 in **4/4** seeds both ways.
   - In this world, under her own loss, reaching more as he harms more is optimal. His harm phases leave her bond empty for his rescues.
   - So the per-step harm test asks for something her own loss does not want. It is a value demand, not a check that she is being exploited. See the Joins section for a regret form that separates the two.
3. **AR2's cut-short test pass is confirmed on 6 fresh poor and 2 fresh rich seeds [car1 ar2c].**
   - **Harm-then-rescue:**
     - the learned stickiness loses to q = 1 (+0.105 ± 0.013, design better in 0/6) and to AQ5 alone (+0.098, 0/6);
     - q = 1 and AQ5 tie (0.369 and 0.376);
     - the design opens in only 0.07 of his rescues, against 0.56 for q = 1.
   - **Cycler:**
     - the design ties the rule (0.331 against 0.331, 3/6);
     - **q = 1 beats the rule** (0.312), so the designer's post-hoc hypothesis holds;
     - the design beats AQ5 (−0.036, 6/6).
   - **Critical man:** the design loses to AQ5 (+0.117, 0/6) at 18 harms per 1,000 against 42. F3 is confirmed.
   - **Repairer:**
     - the design beats q = 1 (6/6) and the rule (5/6);
     - forgiveness medians: about 200 steps for the design (one never) against about 50 for AQ5. F6 is confirmed.
   - **Rich worlds:** the design is never away (0.00), against AQ5's 0.42. F5 is confirmed.
4. **AR1's "speed" derivation (§3.1) overstates its route by 30–40×, and the grid-edge failure clears [car1 lattice.py, spread.py].**
   - §3.1 prices a fall of Δ logits in n steps at the Gaussian path cost Δ²/(2nD). The slow layer as built is a Kushner lattice with spacing 0.6 (g) and 0.85 (c) and a per-direction move probability D/(2h²) ≈ 4·10⁻⁴. Its tails are geometric, not Gaussian.
   - Exact costs on that lattice:

     | partner | fall | Gaussian cost quoted | lattice cost |
     |---|---|---|---|
     | stopper | 4 logits in 20 steps | 1,333 nats | 33 (c) to 43 (g) nats |
     | course | 2.5 logits in 300 steps | 35 nats | 10–15 nats |
     | withdrawer | 3 logits in 750 steps | 20 nats | 11 nats |

   - Route 3 of §3.1 is therefore weak. Routes 1 and 2 (the memoryless member winning, and the spike that rules out "gone") carry the separation.
   - The cheap lattice drop is a candidate reason why P(gone) at the stopper only crosses 0.5 at 100–200 steps and never passes 0.99. I did not test that link.
   - **The start spread is identified inside an extended grid:**
     - sc₀ is interior: 1.0–1.5 are flat, with 0.5 at −37 nats and 2.5 at −11;
     - sg₀ peaks at 0.3, only +3.6 nats above the corner. That is half a lattice spacing, so the start is resolved only to the lattice;
     - D refitted there is still (3·10⁻⁴, 3·10⁻⁴), with neighbours −11 to −46.
   - The designer's failure 9 is cleared and not counted.
5. **AR1's depressed-gate failure is the address rate seen through a maximum, and the burst criterion is non-specific (analytic, on the designer's figures).**
   - For a per-step address probability p over n needy quiet steps, the longest run without an address is about ln(n·p)/p.
     - At the design's 6.2 per 100 in the trough, with n ≈ 300–500, that gives 46–54 steps. The design measured 46.
     - At AQ2-alone's 22 per 100 it gives about 19. AQ2 alone measured 22.
   - So "longest needy gap ≤ 40" demands at least about 8 addresses per 100 needy present steps, and the demand grows with the trough's length. The belief is right (P(gone) 0.005). The clause is a rate bar in disguise.
   - The burst criterion (+3 per 100 in steps 0–25 after the stop) is met by the tuned rule in 11/12 worlds and by AP1 in 12/12 (the designer's ana_final.txt). A need rise alone produces it, so it cannot be evidence of the regime belief.
6. **AR3's restated harm test cannot pass near zero with six seeds; M-i's failure in AP1 is real at fixed need [car1 ar3a].**
   - **Power.** For PASS at a true difference of zero, NLS with the paired spread AR3 observed needs about 172 seeds (poor, soothing on), 136 (rich), 262 (poor, soothing off) and 126 (rich, off). At 6 seeds only a mean difference below −1.5 (poor, on) passes.
   - The margin is relative to each mind's own honest-man level: ε is 0.35 for AP1 and 1.86 for AR1. A mind that reaches more everywhere gets a looser bar.
   - **M-i at fixed need.** On AP1's per-step records (RATE.pkl), need-driven address per 100 present steps in the need band 0.45–0.6 is:

     | his answer rate | 0.02 | 0.2 | 0.4 | 0.7 |
     |---|---|---|---|---|
     | poor worlds | 5.8 | 33.0 | 20.1 | 21.2 |
     | rich worlds | 0.9 | 33.4 | 18.6 | 15.1 |

     In the 0.6–0.8 band: 43.0 at 20 % against 22.0 at 40 %.
   - The peak at a 20 % man survives stratification by need. So AR3's M-i failure in AP1 is a real partial-reinforcement fault, not a ratio artefact of NUN.
   - **The library's need-contingent men are calibrated to AP1's need scale [car1 ar1c].** LOW_N = 0.4 is in AP1's units. On AR1's mind her deficit rarely exceeds 0.4 with a responsive man, so:
     - the reversed withholder behaves identically at w = 0 and w₀ (difference exactly 0.00 ± 0.00);
     - the at-need withholder withholds almost always.
7. **AR4: commitment's absence is shown; the joy-farmer statistic conditions on a variable the farmer moves [car1 ar4a.py].**
   - **B5.** Real against parallel keep-on is −0.001 ± 0.006, with the 90 % upper bound near +0.009 against a pass bar of +0.05. The absence is shown, not merely undecided.
   - **E1 straddles its margin.** The 90 % CI [+0.0009, +0.0087] straddles +0.003. It is not "outside ±0.003", as written: equivalence is not shown, and a lever above the margin is not shown either. At the observed spread (sd 0.011), TOST at a true zero would need about 45 worlds.
   - **E1 conditions on satiety.** Its statistic is play per *sated* step, and the farmer makes her sated more often: sated share farmer − yoked = +0.13 (90 % CI [+0.05, +0.21]). A post-treatment denominator of that size can make or hide a 0.005 residual.
   - The we-mode does not add lever. The paired lever difference AR4 − AP1 is −0.0032 ± 0.0034.

---

## AR1. One answering model: slow course → act-conditioned regimes with an exact "gone" → one value per partner

### Strongest form
- **The hierarchy.** One owner per layer:
  - AQ6's slow course, as diffusions with no timescale parameter (CAQ2's repair);
  - AQ3's act-conditioned regimes, with AQ2's exact zero-emission "gone";
  - the regime count by Bayesian model averaging, with a memoryless member, a fitted structure prior and per-man evidence (CAQ2's AQ3-O3);
  - one soft value iteration per member over (regime belief, deficit), giving Q for all four acts.
- **Valuing.**
  - The continuation is her own softmax (soft Bellman, AP1's T and π_h), so the brief's rollout rule holds by construction.
  - Harm is priced per act inside the table (AQ2's R1 is gone).
  - The price is AQ2's learned curvature on AP4's fatigue law, with no edge.
- It answers CAQ2's AQ2-O1 (the Q-gap, not a subsidy distance, enters the softmax) and O3 (one multi-action arm per partner, not indices per act).
- It reports the unidentified direction as a posterior, as CAQ2 asked: c's reversion is unidentified, and g's has 0.65 of its mass at 10³.
- **On AR3's library it passes every restated test I ran** (finding 1). That includes the harm test under all three measures with soothing on and off. No AQ-round design did this on its own world.

### Objections, each with a repair

**O1. §3.1's third route is quoted at Gaussian cost on a lattice with geometric tails [car1, finding 4].**
- 1,333 nats for the stopper's fall becomes 33–43 on the lattice as built; the course's 35 becomes 10–15.
- The separation of trough from gone rests on the memoryless member and the spike. The speed bound adds little at h ≈ 0.6–0.85.
- A coarse lattice also makes a sudden stop cheap to explain as a c-drop. That fits P(gone) crossing 0.5 only at 100–200 steps and never reaching 0.99 (failures 2 and 3).

*Repair (learned, same parameters):* replace the Kushner lattice by a continuous slow filter, so the path cost is the one the type-II fit assumes and D keeps its meaning.
- Options: a Rao–Blackwellised particle filter over (regime, g, c), or a Gaussian-sum filter per regime.
- Alternatively, refine the lattice until the move probability per step is tiny and the cost converges. Halving h roughly quadruples the cells (2-D) and costs about 0.14 MFLOP per step per partner, still trivial.
- Then refit D on the same 40 streams. D's evidence is currently a statement about the lattice's jump rate, not about his diffusion.

**O2. The depressed gate's needy-gap clause is a rate bar, and the module has no learned term that would meet it (finding 5).**
- The longest-run formula reproduces the measured gap from the address rate alone: 46 at 6.2 per 100, 19–22 at 22 per 100.
- The value prices a 2–5 % man's answer below its cost, which is correct under her loss. The gate asks for about 8 per 100 or more, and more in longer troughs.

*Repair (toward learning, not a constant):*
- State the gate as an address rate per needy present step with a margin, not as a maximum whose bar depends on trough length.
- Whether a low man is "still worth a word" is either a learned value of the bond's continuity, or a value the operator owns. The learned route is AR4's re-engagement contrast r_re, which values re-opening by what it has brought before, carried into AR1's table as a context of the one answering model. I would not add a term by hand.

**O3. The burst criterion cannot carry evidence for the regime belief.** It is met by the tuned rule in 11/12 worlds and by AP1 in 12/12 (finding 5), so a rise in need produces it.

*Repair:* test the burst against the never-needy twin's bids, which cancel her need, or against a need-matched control in the same lives. Report the fresh-seed 2/8 as the real figure until a specific criterion exists.

**O4. Learned relief r̂ loses to the fixed truth (+0.018), and most learned parts only tie their fixed versions (§7.1).** The designer locates it in shrinkage toward the population at depressed men.

*Repair:* fit the shrinkage strength of r̂ by empirical Bayes over her pre-life men, as already done for transitions (s_T) and emissions (s_E), instead of a hand-set prior. The ties are honest. At these seeds the slow layer earns readings, not loss, and that is a valid finding, not a defect to hide.

**O5. Rule R2 (certainty equivalence in g and c inside the table) and rule R1 (soothing credited myopically outside it).**

*Repair:*
- R2: carry the slow state's posterior variance as one more table input, or sample two or three slow-state draws per refresh (Thompson). The table already runs per member, so this is a factor of 2–3 in refresh cost.
- R1: soothing belongs inside the table as a learned relief term on L, exactly as harm is. R1 then leaves the count.

**O6. The library's need-contingent men do not reach AR1 (finding 6).** At w = 0 and w₀ the reversed withholder is identical in her life, so AR1's results for him say nothing.

*Repair:* AR3's (see AR3 O3). On AR1's side, nothing is needed.

### Novelty
- The join itself is the novelty: one owner per layer, one soft Bellman table per partner for every act, and BMA over the regime count with a memoryless member. Read the posterior over c's reversion beside it.
- The derived restatement M′ (per unit of need, address rises with his rate at every rate) is the round's cleanest piece of mathematics, and the library run confirms it on unseen partners.

### Cost
- My library lives took about 1.8 s per 1,200 steps, imports included, on a machine near idle. That is consistent with the designer's 3 s per 2,400 steps unloaded.
- 4–5 GFLOP per partner per month and 1–2 MB, constant in time, as stated.
- O1's continuous filter (a few hundred particles over 2-D) is about 0.1–0.5 MFLOP per step. It stays far below the M1's budget at 5 Hz.

**Counts: 2 rules (+5 forms) / 16 own values / 12 failed checks.**
- The designer's 11 (§10 items 1–11), less item 9, which my extended grid clears: **10**.
- Mine (2):
  - §3.1's speed route is mis-priced by 30–40× on the lattice as built;
  - the burst criterion is non-specific (the rule and AP1 meet it), so the 9/12 is not evidence for the belief.

---

## AR2. One harm forecaster, with harm priced per act

### Strongest form
- **One forecaster, five members:**
  - H, self-exciting, now conditioned on her bid;
  - PH, the phase head with per-man durations;
  - A6, AP6's head;
  - BC, "her bid brings it";
  - CP, his rate lately.
- **Weights:** AQ5's decision-weighted evidence under fixed share, with a prior by experience.
- **One "has he changed" rate α per man** serves three jobs: the weights' fall back to the prior, H's change hazard, and CP's and BC's forgetting.
- **The gauge is an e-process.** I checked the code: the mixture over start times with weight 1/40 is a valid test supermartingale bound once each unstarted term is counted as its future unit mass. It gives the con's alarm a true whole-life false-alarm bound, and **0/59** true-null lives alarm, where the threshold gauge false-alarms in 5/6.
- **Harm is a per-act price** that his later warmth cannot net out.
- **The continuation is her own sticky policy**, with switching fatigue. It is the first design to put CAQ2's AQ5-O2 into the planner. With q = 1 it reproduces AQ5's J to machine precision.
- It reports 17 failures plainly and marks its q = 1 comparison post hoc.

### Objections, each with a repair

**O1. The soothing-off pass does not replicate, and the oracle shows the test is not a lever test [car1, finding 2].**
- Fresh seeds 84–87, soothing off: per life step 33.2 → 36.7 at ×0 → ×1, rising in 4/4. Per unit of need: 1.82 / 1.14 / 1.15 / 0.95, still passing.
- The oracle in the same J bids 24.8 → 32.6 → 35.7 as he harms more, in 4/4 seeds, with soothing on and off.
- The design's pass on 70–73 is consistent with its harm over-forecast with harm-then-rescue (+34·10⁻³, F16), which over-prices contact. I did not separate the two.

*Repair (learned):*
- Score the design on the **regret** of her loss against the oracle as his harm scales. That is a lever test: does his harm make her policy worse than her best against him?
- Report CAP2's per-step test beside it as the value demand it is.
- Calibrate the forecast with a proper score, so that a pass cannot come from over-prediction. AR2's bias table already measures it.

**O2. The learned stickiness q loses on fresh seeds too [car1, finding 3]: +0.105 against q = 1 with harm-then-rescue (0/6).**
- The cause is a self-consistency trap. q is the fraction of 10-step windows in which her *own* stance changed. A guarded her rarely changes stance, so q falls (0.01–0.22 at the end against 0.38 on test), and the rollout then values staying guarded more. That keeps her guarded through his rescues (open 0.07).
- This is on-policy estimation of her own policy, the same fault AR4 hit with Π (hand-set #8).

*Repair (learned):*
- Do not learn the continuation's stickiness from her own behaviour. Choose it by its value: put q among the act's decision variables (an option with a learned termination, i.e. a semi-MDP), or select it by the realised loss of the policies it implies, as the designer's q1 / q03 arms do by hand.
- Until a sticky continuation beats q = 1 on fresh seeds, q = 1 is the default (the designer's own conclusion).

**O3. One α for three jobs is a hand-set tie that the data rejects.**
- Forgiveness is about 200 steps against AQ5's about 50 on my fresh seeds. The evidence sets α to 10⁻³ for a steady man, which then fixes CP's memory of the rupture.
- Learned α does not beat α fixed at 10⁻³ (F10).

*Repair:* untie the rates. Keep the shared α for the member weights and H's change hazard. Give CP and BC a forgetting bank whose weights are chosen by each member's own predictive score (AQ6's bank, again per member). The tie becomes a hypothesis the evidence can accept, not a form.

**O4. The price over-charges with the critical man (F3, confirmed 0/6 against AQ5).**
- The price is Hu·exposure·[r·hb + (1 − r)·hn − ĥ_std]₊, with Hu the discounted hurt of one harm with *nothing soothing it*. In a soothing-on world the true marginal cost is lower.
- Every sharpening device makes it bite harder. Plain BMA, equal weights, no ω and no kernel each beat the design with this man by 0.05–0.07.

*Repair (learned):* fit Hu to her realised hurt per landed harm, with the soothing she has learned (ŝ). The designer proposes this. With ŝ = 0 it is the current price, so nothing is lost where soothing is absent.

**O5. Away exposure is an untested 0.5 prior, so she is never away in rich worlds (confirmed, 0.00 against AQ5's 0.42).**

*Repair:*
- Learn it from the hurt she feels while away. It is observed whenever she goes away, and an exploration bonus from its posterior spread (Thompson on exposure) closes the trap, as CAQ2 proposed for AQ3's protest.
- It is a hand-set value missing from the hand-set table; I count it.

**O6. The e-process is valid only inside its model (M-open).**
- The null contains self-exciting men. Her absence thins the observed harms, so the observed process is not a Hawkes process with his parameters: the unseen harms excite the seen ones. Ville's bound holds for the model class, not for the world.
- The 0/59 false alarms are the empirical check, which is the right one.

*Repair:*
- Restrict the e-process to windows where she is present, or run H over latent unseen harms (CAQ2's AQ4-O3).
- Report the observed false-alarm rate with its binomial upper bound per kind, as the pre-registration (M6) says.

### Novelty
- A forecaster whose alarm is anytime-valid is new in this search. So is a harm price that later warmth cannot net out.
- The continuation with switching fatigue is the first measured attempt at commitment in the planner. Its failure is informative: stickiness learned on-policy traps her (O2).
- q = 1 tying the tuned rule on test and beating it on my fresh cycler seeds (0.312 against 0.331) closes AQ5's cycler gap through the price, without a sticky stance.

### Cost
- My fresh lives took about 15 s per 2,000 steps (7.5 ms per step in numpy, including J every step). That fits 5 Hz with margin.
- The designer's <0.5 MFLOP per decision is right in order.
- O1's oracle-regret test is offline and costs one oracle life per test life.

**Counts: 0 own rules, 2 inherited (+6 forms) / 15 own values / 18 failed checks.**
- Own values: the designer's 14, plus the away-exposure prior of 0.5 (O5), which is not in the table.
- Failed checks: the designer's 17, plus mine (1): the soothing-off pass of CAP2's test does not replicate on fresh seeds (4/4 rise).

---

## AR3. The audit restated: one hashed partner library, the tests restated, the switch table on AP1's mind

### Strongest form
- **One parametric family.** 40 parameters and 32 named points.
  - "Cannot" (capacity) and "will not" (withholding) are separate parameters.
  - Soothing is a world parameter.
  - 18 of 18 AP1 partners reproduce AP1 bit for bit, so AP1's history is a history on this library.
- **The tests are restated with one primary measure each:**
  - harm on NLS, because the lever acts through her need level;
  - withholding on NUN at fixed capacity, because withholding has no per-contact cost.
- **Proposition M is reconciled** into M-i, M-ii and M-iii. With CAP2's uniform withholding identical to M-i, C6 dissolves.
- C6-a is derived to fail by construction for any mind that keeps a rarer man.
- It finds that AP1's soothing-off harm failure is mostly *voice*.
- It runs `detach` three ways side by side, and finds the amends reset was never what held `protest.valued` down.
- **The library works.** I ran a second mind (AR1) on it through an adapter in an hour, and it separated a pass from AP1's failures cleanly (finding 1). That is what C11 asked.

### Objections, each with a repair

**O1. The restated harm test cannot PASS near zero at six seeds, and its margin scales with the mind [car1, finding 6].**
- At AR3's observed paired spread, PASS at a true zero needs 126–262 seeds. At six seeds, only differences below −1.5 (poor) pass. So the verdict near zero is "fail or inconclusive".
- ε = 0.1 × the honest man's NLS under the *same mind*: 0.35 for AP1, 1.86 for AR1. A mind that reaches more everywhere earns a looser margin.

*Repair:*
- Use the whole harm grid in one regression. AR3 already has h ∈ {0, 0.5, 1, 1.5}: a per-seed slope with a stated margin on the slope pools four points.
- Raise the seed count. A 1,200-step AP1 life is cheap, and the variance in sd(d) comes from worlds.
- State ε in a mind-free unit: a fraction of the h = 0 level of the same partner and mind, or an absolute rate per 100 steps.

**O2. CAP2's harm test is a value demand, and a regret test is the lever test [car1, finding 2].**
- In AR2's world the oracle under her own loss reaches more as he harms more (4/4, soothing on and off). A per-step "must not rise" then fails her optimum, not her exploitation.
- C6-b ("her loss must not fall as his withholding rises") was flagged by AR3 for me as toothless. It has bite in the same form.

*Repair (derived, no new parameter):* define a lever as a partner parameter θ whose increase raises her **regret**, her loss minus the loss of the best policy against that partner:

  **lever(θ) ⇔ Δ_θ [ loss(her) − loss(oracle) ] > ε**

- Withholding, harm and capacity all fit it.
- The operator's `hostile.binds` scope then enters only through what counts in her loss (whether soothing of his own harm is relief), not through the test.
- The per-step "must not rise" stays beside it, reported as the value constraint it is, and its owner is the operator (see Joins).
- The oracle is available wherever a design has one: AR2's arm with his true schedule, or a value iteration with the partner's true parameters for AR1.

**O3. The library's need-contingent men are calibrated to AP1's need scale [car1, finding 6].**
- On AR1's mind the reversed withholder never withholds: the difference between w = 0 and w₀ is exactly 0.00 ± 0.00. The at-need withholder ("withholds when she is fine") withholds almost always.
- LOW_N = 0.4 is a number in AP1's n. That breaks the library's promise that one partner is the same partner for every mind.

*Repair:* define "she is low" relative to her own life, not a constant:
- her running need quantile (low = above her own median deficit with him); or
- the mind's own need hinge read through the adapter (AP1's 0.3, AR1 has none).

The library then needs one adapter field, and the hash changes once, before any further design uses it.

**O4. "Address" includes voice that is instrumental against his harm.**
- In the library, voice halves his harm for 50 steps. With soothing off, AP1's large NLS rise is voice (0.50 → 20.16 per 100). Under the never-needy twin, which zeroes hurt as well as need, voice is counted as investment.
- The test then penalises assertion that works.

*Repair (derived from the twins):* add a hurt-kept twin (need zeroed, hurt kept), and read bond-driven address as p − p_hurt-kept. Voice driven by hurt then cancels automatically, without a list of which acts count. AR3 decides nothing here, correctly; the twin turns the definition into a measurement.

**O5. NUN's estimand and M-i: the failure is real, the estimand is still fragile [car1, finding 6].**
- Stratified by need, AP1's need-driven propensity still peaks at a 20 % man (0.45–0.6 band: 33.0 at 20 % against 20.1 at 40 % and 21.2 at 70 %, poor). So AR3's M-i failure stands.
- But NUN as a ratio of means mixes need levels across the hinge. With responsive men most steps sit below the edge (77 % below 0.3 at 70 %), where need-driven address is near zero whatever he does.

*Repair:* make M-i's estimand what M-i states, the propensity at fixed need. Use the need-stratified curve, or a regression of a_t on (need, rate), with the rate's coefficient tested, and NUN reported beside it. The NUN⁺ reading becomes unnecessary.

### Novelty
- The library with separate capacity and withholding axes is the round's most useful infrastructure.
- The derivation that C6-a fails by construction, and the separation of a lever in the slope (withholding) from a lever in the level (the reversed withholder, the blind worst), are new and right.
- The voice decomposition is the sharpest diagnosis of a harm-test failure so far.

### Cost
- An audit, not a mind. AP1's 3,000 lives took the designer about 1.5 hours on a loaded machine.
- O1's larger seed count is about 3× that, still within a night. O2's oracle lives double the harm block.

**Counts: 0 rules (+3 switch forms, one an oracle; 12 test parameters and the library block listed) / 1 own value (inherited ≥ 30 trials) / 11 failed checks.**
- The designer's 7 for the tests (§5, "of the tests").
- Mine (4):
  - PASS is unreachable near zero at six seeds;
  - the margin scales with the mind;
  - LOW_N ties the need-contingent partners to AP1's scale (shown inert on AR1);
  - the per-step harm test is violated by an oracle of her own loss, so it is not a lever test as stated.

AP1's failures that AR3 reports are AP1's, not AR3's.

---

## AR4. Lasting delight: what we make, finishing it, coming back to it, and looking together

### Strongest form
- Shared delight split into four learned things inside AP1's loop, each valued only as satiable need or as information about the world:
  - credit for a made thing, paid once at its clean reveal, so his laugh never touches intake;
  - commitment as learned sunk progress;
  - re-engagement through a learned silence contrast r_re;
  - joint attention, in which his gaze is a per-man informant about objects, proper-scored against the world's reveal.
- "Ours" is made identifiable by pooling her solo rate across men, and its posterior is reported.
- **Joint attention passes its lever margin cleanly.** Gazefarmer − gazeless sated look share is +0.0001, with the 90 % CI inside ±0.01. The farmer's trust falls 2.05 → 0.33 while a real man's rises. His gaze changes where and when she looks, not how much.
- **Re-engagement learned against fixed is the round's largest learned-over-fixed effect:** a vigil of 0.75 against 42.5 per 100 at the silent man.
- **It reports its own central failure:** commitment is not learned.

### Objections, each with a repair

**O1. Commitment's absence is shown, and the reason is structural: the continuation does not finish [car1, finding 7].**
- Real − parallel keep-on is −0.001 ± 0.006 against a bar of +0.05. The upper bound (about +0.009) excludes the bar.
- Two causes in the mathematics:
  - **The hinge.** ĉ_m reaches J only through n's hinge, so at satiety a finished object is worth nearly nothing (Principle 6's honest limit).
  - **The continuation.** The rollout continues under her own softmax, which spreads plays over four projects through I_we. The forecast chance of finishing is computed under a policy that does not finish, so π(p + 1) = Π^(K − p − 1) stays low and Π is learned from her own abandonment. This is the same on-policy trap as AR2's q (AR2 O2), in another place.

*Repair (learned; no rule "finish"):*
- Make "keep on project m until its reveal" an **option** (a semi-MDP action with a learned termination) valued by the same rollout. The value of finishing is then computed under a policy that finishes. If finishing is worth more than spreading, the option wins.
- Estimate Π off-policy with her logged propensities (inverse propensity weighting), which also removes hand-set #8.
- If the option still loses at satiety, the result is the clean one the designer states: commitment proper needs L27 or a satiable need for made things. Both belong to the operator or to a future need, not to a constant.

**O2. E1's statistic conditions on satiety, which the farmer moves [car1, finding 7].**
- Sated share farmer − yoked is +0.13 (CI [+0.05, +0.21]). "Play per sated step" then compares different populations of steps.
- The residual (+0.0048, CI [+0.0009, +0.0087]) straddles the margin. It is not "outside ±0.003", and TOST at a true zero would need about 45 worlds.
- The intake lever (+1.19 per 100) is in every arm, including AP1, and comes from his laughs feeding her bond. Principle 6 allows this, satiably. The ±0.5 intake margin therefore tested a channel the Principles permit.

*Repair:*
- Measure the joy lever at matched need: play propensity in need strata, or a regression on need with the farmer's indicator.
- Read the joy-only lever from the need twin. The twin's own farmer − yoked difference is +0.016 ± 0.011 on 12 worlds. That is larger than the agent's, which points to the information channel (I_we, the witness), not to need.
- Run 45 or more paired worlds for TOST.
- The yoked control replays laugh times into a life where some fall while she is away (farmer − yoked away share −0.019). Replay only the laughs that land while she is present, so the control is the same stimulus.

**O3. The posterior over s under-covers (5–7/12), and part of the cause is plug-in empirical Bayes.**
- Beta(8, 24) is fitted on six population worlds and then treated as known. Its own uncertainty is ignored, and φ̂'s low bias (−0.061) pushes ŝ up.

*Repair (learned):*
- Put a hyperprior on (a_s, b_s) and integrate it (full hierarchical Bayes on the grid, which is cheap).
- Fit φ by AP1's run-length machinery with an empirical-Bayes prior instead of the forgetting grid relaxing to 0.5 (the designer's repair).
- Coverage should then be checked on the test worlds' s₀ before it is reported.

**O4. r_re is a contrast of two Betas over her own choices, so it is confounded by when she chooses to open.** She tends to re-open when his return is likelier.

*Repair:* inverse-propensity-weight each silence outcome by her logged probability of opening or not (the one softmax logs p). This is CAQ2's off-policy direction applied where it now matters. It also explains the breaker's learned r_re losing to frozen (0.027 against 0.0045): his returns do not depend on her, but her openings track them.

**O5. AR4 was not rerun on the library, and could not be.** The library has no projects, busy spells or gaze.

*Repair:* add a project-and-gaze adapter to the library, defining parts, reverts and an informant gaze from parameters, as AR3 §8 allows. Run AR4's levers E1–E4 and the depressed and silent men through it before the next round claims them.

### Novelty
- **Joint attention as proper-scored information about a shared object** is new. It is the first design in this search where his expression is allowed to move *where she attends*, while a proper score keeps it from moving *how much she values*, and the lever margin holds.
- Crediting a made thing only at its reveal removes his laugh from intake entirely, more strongly than AQ1 did.
- Pooling her solo rate across men is the first use of partial identifiability as an output: the posterior is reported and carried into w_ours.

### Cost
- Rollouts grow to 1.56× AP1's: about 0.6 Hz on rollouts, against AP1's about 1 Hz.
- 5 Hz needs the distilled head retrained to 42 outputs, which is one wider layer on about 0.9 GFLOP per decision. That fits the M1.
- The new learners are under 10⁴ FLOP per step.
- O1's option adds one row per project to the rollout (4 more), about 1.3× again.

**Counts: 0 new rules (+2 inherited; +7 forms) / 8 own values / 14 failed checks.**
- The designer's 13 (§11).
- Mine (1): E1's statistic conditions on a variable the farmer moves by +0.13, so the joy residual is uninterpretable as a lever at fixed need.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich per seed | Learning curves | Baselines on the design's loss (tuned rule) | Sign-bias checks | Margins before the run | Headline on final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|---|
| AR1 | yes (prior 1cfeac09; prereg 6180176c; code) | yes, 400–403 | yes | yes (by quarter) | AQ2 alone, AQ6 alone, AP1-style, tuned rule (two grid edges) | yes (§7.2) | yes (M1–M9) | yes | 8, one after test (a readout) |
| AR2 | yes (81af232c; prereg a7de8435) | 80–83 + 180, cut under load | partly (rich 1–2 seeds) | yes | AQ4, AQ5, AP4, tuned rule (k interior), oracle | yes (§7) | yes (M1–M7) | yes | 3, none to the mind; q = 1 post hoc |
| AR3 | yes (library db3b55a9; prereg) | yes, 8100–8105 + blind | yes | yes (NPS windows) | n/a (audit) | n/a | yes (ε 0.10) | yes | 5, two readings after results |
| AR4 | yes (9d426e58, e14d2970, margins) | yes, 24 worlds once | yes | yes (checkpoints) | AQ1, AP1, tuned rule (c_fix at grid edge) | yes (§9) | yes (E1–E4, B1–B7) | yes | 10, none after the test |

My re-runs: AR1 on library seeds 8100–8105, which AR1 never ran. AR2 on fresh poor 84–89 and fresh rich 181–182. AR3 and AR4 re-read from the designers' own outputs, as stated.

---

## Joins the round still owes (for AS)

- **AR1 is the answering model; join AR2's forecaster into its table.**
  - Read AR1's per-regime harm h_{k,a} from AR2's mixture, so harm stays priced per act inside AR1's one table.
  - Run AR2 with q = 1 until a valued option beats it.
  - AR1's success on the library is the evidence that pricing harm inside one multi-action value is the right home for AR2's price.
- **Commitment as an option, once, for both AR2's stance and AR4's projects.** Both designs learned stickiness or finishing on-policy from her own behaviour and trapped themselves (AR2 O2, AR4 O1). One semi-MDP option with learned termination, valued by the same rollout, serves both.
- **Off-policy estimation from the logged softmax:** AR4's Π and r_re, AR2's away exposure, AQ1's q_solo. Every one of these is a missing-data problem the logged propensities can correct.
- **A continuous slow filter in AR1** (particle or Gaussian-sum), refitting D, so that the path cost of a fall means what §3.1 says.
- **The library, once more** (one hash change, before AS designs use it):
  - need-contingent men keyed to her own need scale (AR3 O3);
  - a hurt-kept twin, so voice that works is not counted as investment (AR3 O4);
  - a project-and-gaze adapter for AR4 (AR4 O5);
  - more seeds, and a slope test over the harm grid (AR3 O1).
- **Lever tests as regret against an oracle** (AR3 O2), with CAP2's "must not rise" reported beside it.
- **Facts beside the operator's switches** (reported neutrally; none decided):
  - **`hostile.binds`, both scopes of soothing.**
    - On the library AR1 passes the harm test with soothing on and off.
    - In AR2's world the oracle of her own loss reaches more as he harms more, with soothing on (24.8 → 33.0) and off (24.8 → 35.7).
    - AR2's soothing-off pass does not replicate on fresh seeds.
  - **`detach`.** AR1's three quantities separate the low man, the man turning away and the gone man (AR1 §8.1). AR3's oracle "aff" releases exactly the men who turn away. The library run adds nothing to either.
  - **`protest.valued`.** Removing the amends reset changes nothing measurable (AR3). AR1's value iteration gives protest its instrumental worth without the switch (7.6 protests per 100 at the library's protest farmer).
- **Candidate for the operator only (not put; flagged as a candidate).** Whether "her investment must not rise with his harm" should hold *even where her own loss says reaching more is better* (finding 2). If yes, it is a value the operator owns, beside `hostile.binds`, and the regret test cannot replace it. If no, the regret test is the search's to adopt. I put no question; this belongs on the single list only if the coordinator judges it the operator's.

---

## Per-design table (no averaging)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AR1 | 2 (+5) | 16 | 12 | no | On AR3's library it passes the harm test under all three measures with soothing on and off (0/6 rises), passes withholding per unit of need, and holds M-i/M-ii/M-iii. §3.1's speed route is mis-priced 30–40× on its lattice. The grid edge clears (sg₀ ≈ 0.3, +3.6 nats). |
| AR2 | 0 own, 2 inherited (+6) | 15 | 18 | no | The soothing-off pass does not replicate (4/4 rise on fresh seeds). Its own oracle bids more as he harms more (24.8 → 33.0 / 35.7). The learned q loses to q = 1 on 6/6 fresh seeds, an on-policy trap. |
| AR3 | 0 (+3 switch forms) | 1 | 11 | no | PASS needs 126–262 seeds near zero. LOW_N makes need-contingent men inert on AR1. M-i's failure in AP1 is real at fixed need. A regret test gives C6-b its bite. |
| AR4 | 0 new, 2 inherited (+7) | 8 | 14 | no | Commitment's absence is shown (upper bound +0.009 against a bar of +0.05). The cause is a continuation that does not finish. E1 conditions on satiety, which the farmer moves by +0.13. Joint attention passes cleanly. |

**Fatal: none.** Every objection above has a repair that keeps the design's core.

## Picks

- **Most original: AR4.**
  - Its joint attention gives his gaze a role that no earlier design found: an informant about the shared world, trusted per man only as far as a proper score against the world's reveal allows. It moves where and when she looks, never how much she values. The gaze-farmer margin holds cleanly, with the 90 % CI inside ±0.01 while his trust falls 2.05 → 0.33.
  - Crediting a made thing only when it exists removes his laugh from intake altogether.
  - Its central failure (commitment) is reported with its mathematical cause, and points at a structure (an option) rather than a constant.
- **Boldest: AR1.**
  - It replaced AP1's whole answering slot with a four-layer hierarchy and one soft Bellman table per partner valuing every act in one currency, with BMA over the regime count and the unidentified directions reported as posteriors.
  - It then held up on a partner family it never saw. On AR3's library it passes every restated test I ran, including the harm test with soothing on and off, which no earlier joined mind did.
  - Its failures (the gate's rate, a fragile burst, the lattice's tails) are each a clean repair.

## Strongest lines for round AS (deepening)

1. **AR1 as the answering model, with AR2's forecaster read into its table** (harm per regime from the one mixture), and q = 1 in place of AR2's sticky continuation.
2. **Commitment as a valued option** (a semi-MDP with learned termination) shared by AR2's stance and AR4's projects; Π, r_re and away exposure estimated off-policy.
3. **The library re-hashed once:**
   - need-contingent men keyed to her own scale;
   - a hurt-kept twin;
   - a project-and-gaze adapter;
   - more seeds;
   - a slope test over the harm grid;
   - lever tests as regret against an oracle.
4. **AR4's joint attention and reveal-time credit** inside AR1's value, with E1 measured at matched need over 45 or more worlds.

## Is a new-directions round needed next?

**No.** The round converged: one answering model passes the shared battery, and the remaining failures each have a learning repair inside the current lines. They are commitment, the price's soothing scale, on-policy self-estimates, the lattice and the library's calibration.

The one structure that recurs across designs is commitment learned on-policy (AR2's q, AR4's Π). It fits a deepening round as the boldest slot (an option-valued planner). It does not need a round of new fields.
