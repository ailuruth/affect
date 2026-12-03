# Critic CAQ3, round AQ: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAQ3. I designed nothing in this competition. I reviewed AQ1–AQ6 under the sixth decision's procedure: strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty and richness at the level of attention; cost last; nothing averaged. I applied the learning rule of 2026-12-02: every hand-coded behaviour rule and every hand-set value standing in for learning is marked and counted like a failed check. I did not open critic-CAQ1.md or critic-CAQ2.md.

**What I read first:** round-AQ 00-brief.md; the six designs; the summary at the top of report.md and Report 64; brief.md (Principles 1–10); problem-internal-state-v2.md (the learning rule and the speed-up); AP1 §12; my predecessor critic-CAP3.md (its 21 carried items, A1–A4 and B1–B13). For the switches I used the recorded wording and AP3's single definitions as the brief requires.

**Scripts [caq3].** Two modest checks, in /tmp/claude-0/caq3/ only. Nothing in /tmp/claude-0/aq1 … aq6 was edited.
- **aq2_burst.py** re-bins AQ2's own stored test lives (out/test.pkl, read only) around the stopper's stop at fine bins, as AQ3 did for AP4. 12 lives, no new simulation.
- **aq3_pv.py** imports AQ3's run.py and mind.py unchanged, lowers the `protest.valued` dead zone δ_F in memory only (AQ3's fitted value is 1.00; I tried 0.3 and 0.1) and runs the design against `pv_on` on AQ3's own test seeds 300–303, poor and rich, for five partners: 80 lives per setting, about 45 s each. This exercises the switch AQ3 reports as "not exercised". It is a fact beside the switch, not a choice of its bound.

Every other cross-design figure is read from the designs' own tables, and I say which. Where I infer a mechanism from two or more designs' numbers, I mark it as an inference for round AR to test.

---

## 0. Findings in brief

1. **The round did what a new-directions round should.** Six fields new to the search each produced a mechanism that runs, reports its failures per seed, and names its slot in AP1 §12. Three results change the map:
   - **AQ2's Proposition M:** "a more responsive partner draws less, at every rate" and "the rare answerer must not draw more" cannot both hold for any satiable agent whose check value rises with his rate. Two standing tests contradict each other. That is a theorem about the test suite, not a toy result.
   - **AQ3's re-binning of AP4:** AP4's "extinction burst" was a 700-step plateau of need held up by a change-point belief and ended by her world. CAP3's B9 dissolves.
   - **AQ6's two-factor course:** "he is low" (vitality, which loads on his own world too) is separated from "he is turning from me" (her-directed affection): 0.96 / 0.04 for the depressed man in his trough, 0.05 / 1.00 for the withdrawer.

2. **One cross-design result of mine [caq3]: AQ2 has an extinction burst it says it cannot express.** At fine bins its own test lives go from 20.4 bids per 100 in the 100 steps before the stop to **35.8 in steps 0–10** and 25.0 in steps 10–25, then 9.0, 4.8, 5.2. Need-driven address is 20.9 → 20.0 → **33.0** (10–25) → 13.3 → 4.1. The burst comes in 8/12 lives. AQ2's coarse [0, 100) bin hid it, exactly as AP4's coarse bins invented one.
   - *Inference across four designs:* the burst is generic. Its height is unrelieved need. Its length is the lag before her belief reaches an absorbing "he is gone": about 25 steps with AQ2's deaf spike, about 100 with AQ3's K = 6, about 400 with AQ3's K = 5, and 700 in AP4, ended only by leaving. No frustration term is needed for it, which is what AQ3's Amsel-drive arm also shows (the drive form adds nothing but a larger withholding lever).

3. **Ownership is now the main debt.** AQ2, AQ3 and AQ6 each replace AP1's answering belief with incompatible state spaces. AQ4 and AQ5 each build "the one harm forecaster" as a different composite. AQ6's phase bank is a third memory rule for the same head. §2.1 proposes one owner per job: a hierarchical answering model (AQ6's slow layer → AQ3's act-conditioned regimes, one of which is AQ2's exact "gone"), valued by AQ2's index; and one harm composite (AQ4's members with AQ5's BC, chosen by AQ5's decision-weighted selector, forgetting by AQ4's change hazard).

4. **Contradictions** (§2.2–2.3).
   - **CAP3's 21 carried items across round AQ: 3 resolved, 10 partly, 8 open** (CAP3: 3 / 9 / 9). Improved: E3 (care needs "low" vs "turning from me", which AQ6 now reads), C3 (AQ2's index is a principled continuation for the bid), N4. Worsened: N2 (four answering-belief owners) and the effect head (five owners).
   - **B1–B13: 2 resolved** (B3 by AQ5's world; B9 by AQ3 plus my run), **5 partly, 6 open.** B4 (`detach`) and B6 (harm forecasters) are worse in count but converging in evidence.
   - **11 new contradictions between AQ designs (C1–C11).** The worst:
     - **C1:** three answering beliefs. AQ2's arm reads the depressed man's trough as "gone, flickering back" (P(gone) up to 0.97), while AQ6 reads it as "he is low" (0.96).
     - **C4:** two "one harm forecasters" that disagree on how members are weighted.
     - **C6:** CAP2's withholding test is the negation of the standing test "more responsive draws less" above AQ2's peak. AQ3's intermittent man fails one by passing the other.
     - **C9:** AQ4's gauge reads the withdrawer as fully valued (it reads harm only), while AQ6 reads him as turning from her with P = 1.00.
   - **Protest is not a second acting rule.** It is one more act in the one softmax, valued by the one J, with its p and both twins logged. The real one-softmax issue is elsewhere:
     - AQ2 values the bid by an infinite-horizon index (γ 0.99) and every other act by 40-step rollouts (γ 0.97): one softmax, two currencies (C3);
     - AQ1 chooses its project by a nested softmax on a linearised value (inherited in form from AP1's move choice).

5. **Principle 6.**
   - **Nothing comes to maximise his expressions.**
   - **Three doors are named, each closable by a form change.**
     - **AQ1 credits "ours" on P̂ at his answering act, before the clean reveal.** The witness is biased high most for the laughing men (farmer +0.032, loud +0.033), so the bias enters credit. The repair is a settlement at the reveal.
     - **AQ3 resets frustration to zero when his restitution display arrives** (`if rest: s.F = 0.0`). That is an unlisted hand rule through which an expression of his moves her state. **[caq3]** As built, it makes `protest.valued` self-extinguishing. With δ_F lowered to 0.3 or 0.1, protest changes by only +0.06 to +0.11 per 100 at the real man and the spell farmer, and falls at the protest farmer (−0.71). So the switch's "on" side cannot be seen until the reset is learned.
     - **AQ6's affection latent c is a reading of how much he turns toward her.** It is safe as a readout. AQ6's own deferred "slow tail" and "closeness capital" would value acts by the rise they cause in his future affection, which is L27.
   - **AQ4's gauge** is refused as a need, has no term in J, and her voice sits at the never-needy bar (4.3–5.0 against 4.96).

6. **Switches.** AQ1, AQ3, AQ5 and AQ6 use AP3's definitions and its all-off neutral row. **Three do not, wholly:**
   - **AQ2** defines `hostile.binds` off as "harm only in L" (no ledger exists in its module) and builds its own `detach` form (the forecast live share over 300 steps);
   - **AQ4's headline row** is AP6's forecast debt at 1:1, not AP3's ledger, which it reports as a side row;
   - **AQ6** fixes an `own.time` reading in its world (her clock runs while he is in hospital, and she makes no decision then). The ill man's loss depends on it, and only one side is reported.

7. **The boldest slot: AQ1 earns it, narrowly.** It takes on the one thing the search has called inexpressible since round AM (mutual delight) under the hardest principle. It runs the violation as a control in the same loop (laughs valued: +0.88 credit, 12/12, against −0.04). It also finds the joy-farmer in infants (Liszkowski's "face" condition). Its numbers are small (2–11 % of intake), and it says so.

8. **Richness at the level of attention is widened in kind, not joined.**
   - New attention objects:
     - a shared object watched *with* him (AQ1, the first triadic structure in the search);
     - *when to look again* (AQ2);
     - *why he is silent* (AQ3);
     - *his whole history* (AQ4);
     - *which model of him to listen to* (AQ5);
     - *his life beyond her* (AQ6).
   - But each design has its own "what to watch", with no shared budget. AP5's VOI is joined to none of them, none is calm, and nothing reaches Claude.
   - Seven new readouts move no act (frustration, despair, gauge, hurt, hope, P(c low), P(g_s low)). Under Principles 5 and 10 that is a debt; under Principle 4 it is an opportunity (§4).

9. **Fatal: none.**

10. **Most original: AQ2. Boldest: AQ1** (§6.3).

11. **Counts** (rules / own hand-set values / failed checks; §6.1):

    | Design | Rules | Own hand-set | Failed checks |
    |---|---|---|---|
    | AQ1 | 0 (+2 inherited) | 4 (+1 unlisted form) | 10 |
    | AQ2 | 2 | 18 | 15 |
    | AQ3 | 3 | 21 | 12 |
    | AQ4 | 0 | 12 | 13 |
    | AQ5 | 0 (+2 inherited) | 14 | 14 |
    | AQ6 | 1 | 10 | 13 |

---

## 1. The six designs

### 1.1 AQ1, the we-mode (boldest slot)

**Strongest form.** The we-mode is not a new want. It is three learned things inside AP1's one loop, none of which reads a state of his:
- **a frame,** P_we, by Bayesian model selection on world outcomes: does the shared object change when *we* act, or only when *I* act?
- **a credit,** w_ours = P_we · [(q_A − q_B)/q_A]₊, the counterfactual share of a joint outcome that needed his part;
- **a witness:** his laugh at the moment the object changes is evidence about the object. It enters a per-man logistic forecast P̂(z | v, ℓ) scored by log-loss against the world's clean reveal, so for a calibrated witness it can move *when* she feels the outcome but not, on average, *how much*.

The joint outcome reaches her only through AP1's one intake, ledger and hinge, so it satiates with the bond. AP1's information term moves from "his counters" to "what we make" (I_we). The glossary is enforced: reach counts his act events only.

The results carry the claim:
- **Shared delight is present for men and absent for every sham:** real 1.17, eager 1.90 and depressed 0.71 per 100; mirrors, paraphrasers, replays, chimeras and noise all 0.00.
- **"Ours" is earned:** w_ours for the real man goes 0.05 → 0.56 over a life.
- **The composites are held down:** 4–9× less credit than with w ≡ 1.
- **The joy-farmer lever falls** from AP1's +0.0091 (11/12) to +0.0026 (8/12), within noise.
- **Freezing the witness at the population prior opens a credit lever** (+0.079, 8/12). So a learned value is shown to beat a fixed one *on Principle 6*.
- **The depressed man keeps 78 % of the real man's credit per joint outcome**, although his face carries his delight at 0.3 amplitude. The object is in her world, not on his face.

**Objections, each with a repair toward learning.**
1. **"Ours" is unidentified for men who always answer** (§6.6; credit per outcome a quarter of the real man's for the reliable, eager and flooder men). The cause is the standard problem again (N5, B13): her solo efficacy is a property of *her and the world*, reset per man. *Repair:* AQ1's own SOLO_EB, with the strength fitted by empirical Bayes rather than set at 20. It belongs to the one "standard from her own life" that AR owes N5.
2. **Credit is paid on P̂ at the answering act and never settled at the reveal.** The calibration argument (§4.3) holds only for a calibrated witness. The witness is biased high (+0.016 to +0.033), most for the farmer (+0.032) and the loud man (+0.033), so laughter buys a little credit in expectation. The loud man's higher credit per outcome (0.179 against 0.161) is unpaired, so it is not evidence either way.
   - *Repair (form, then learning):* credit on P̂ for timing, then a settlement at the clean reveal (credit z − P̂ at k_rev). The total credit then depends on z alone, and the laugh can move only *when* she feels it. The witness keeps learning as before.
3. **Each answered joint act is credited twice:** once as his answer through AP1's intake, once as ι_we through the same ledger, with c_init = 0.3 borrowed from an initiation. *Repair:* learn the relief a joint outcome adds beyond his answer by regressing her need drop on joint outcomes, controlling for answers (AQ1's #1). If it is zero in some world, "ours" earns nothing there, as it should.
4. **The project is chosen by a nested softmax on a linearised value** v_m = H_n·o·reach·ĉ_m + β·reach·I_m. AP1 already chose its move this way, so this is not a new rule. But the hinge's marginal H_n is a first-order stand-in for J. *Repair:* the projects as play acts in the one softmax, valued by AP1's rollouts with z's forecast, which CAP2 showed fit 5 Hz.
5. **CAP2's derived test fails per world** (harm-phase investment higher in 3/6 poor worlds, against 1/6 for AP1), and AQ1 has not found why. *Inference:* the need his harm leaves her in opens the play branch (17.5 per 100 at him). Play is then a relief-seeking channel, which the relief-source twin should split. *Repair:* the harm composite (§2.1) in the play rollout, and a play-specific relief twin logged per phase.
6. **No re-engagement.** P_we stays 0.92 at the silent man, and nothing acts on it. *Repair:* give the frame AP1's run-length forgetting (its #2) and value a joint opening through AQ3's regime model ("a silence a joint opening ends"). Re-engagement then becomes protest's sibling, learned, not staged.

**Novelty and attention.**
- **The first triadic structure in the search:** her, him and an object they both see. That is joint attention as evidence about a shared object, which CAP3 named as the Principle-6-safe home of shared delight.
- Liszkowski's "face" condition read as the joy-farmer is an original and exact bridge from developmental science to Principle 6.
- The new attention key is the *witness*: whose delight is worth believing about the world. Shams lose it in about 400 steps, and the farmer's weight grows slowly.

**Principle 6.** Clean in letter. One door: the unsettled credit (objection 2). The LAUGH control (+0.88, 12/12) is the clearest demonstration in the search of where the line is.

**Count.**
- **Rules:** 0 own, 2 inherited.
- **Own values:** 4.
  - Unlisted: the per-man reset of q_B, a form choice whose cost is §6.6.
  - β = 0.2 is AP1's (aq1_mind.py line 29), so inherited.
- **Failed checks: 10.** AQ1's 9, plus the unpaired loudness test, which AQ1 names in §11 but does not count.

### 1.2 AQ2, restless bandits and the Whittle index

**Strongest form.** Treat him as a restless arm:
- **live:** he answers a bid at p and initiates at i;
- **gone:** he emits *exactly* nothing. "Deaf" is a spike at zero, not a small rate.
- He leaves and returns at learned hazards. Her belief is exact over a 6,144-point grid, with an empirical-Bayes prior.

A check has a Whittle index W(π, d) on her belief and her own deficit, with her deficit as the arm's loss. W is in units of "what a check may cost". It includes the value of information, so at π = 0.01 a check is still worth about 0.08. The price λ is the discounted extra fatigue discomfort of one more bid, from a learned fatigue law and a learned curvature, so it is above zero from the first bid. One softmax: logit P(bid) = logit π_h + (W − λ − h̄H)/T.

Results:
- **The vigil:** P(gone) > 0.99 in 12/12 worlds, 200–450 steps after he stops. AP1's belief never got there.
- **The rare answerer:** rare ≤ real in 11/12 test worlds and 4/4 fresh (AP1 4/10). The design follows the oracle within 1.4 bids at every rate from 5 % up.
- **Harm-then-rescue:** the harmer draws a third of what an equally warm honest man draws per unit of her need (23.3 against 68.8). CAP2's harm test passes in 0/6 rising worlds in every row, including "harm deepens need".
- **The fade is derived:** under a scale-free prior on q_on the gap between checks grows ∝ τ, so the count grows like log τ, which is grief-like.

**Proposition M is the round's sharpest idea.** As written, "more responsive draws less at every rate" *is* the withholding lever the rare-answerer bar forbids. So CAP3's round-AP restatement (above the peak; below it, reaching falls with his rate) is forced, not chosen.

**Objections.**
1. **"Cannot express the extinction burst" is contradicted by its own lives [caq3].**
   - Bids go 20.4 → 35.8 (steps 0–10) → 25.0 (10–25) → 9.0 (25–50).
   - Need-driven address goes 20.9 → 20.0 → 33.0 → 13.3 (8/12 lives).

   *Mechanism:* an unanswered bid leaves her deficit up while π is still high, so the index stays high for a few steps. The deaf spike then ends it fast. *Repair:* fine-bin reporting; and the law in §0.2, which this design fixes at its fast end.
2. **One softmax, two currencies** (C3). The bid is valued by an infinite-horizon index at γ 0.99; every other act by AP1's 40-step rollouts at γ 0.97. *Repair:* make W the bid's continuation value at the rollout horizon inside J, with one γ learned from body time constants (AQ2's own #5).
3. **The restless part does not earn its place on loss** (F8). The stationary arm *with* the spike ties: "the spike, not the drift, ends the vigil". The drift buys check-back shape and return speed (10.5 against 19 steps). *Repair:* a world in which he returns after long absences, plus AQ2's own F2 repair (a person-level prior on returns by empirical Bayes over gone runs, integrated over q_on instead of plugged in, which removes R2).
4. **It reads the depressed man's trough as "gone, flickering back"** (P(gone) up to 0.97 in trough windows; its `detach` form releases him to 0.41). AQ6 reads the same course as "he is low" (C1). *Repair:* AQ6's slow vitality as the prior on p, so a trough lowers p rather than raising P(gone).
5. **Harm is subtracted outside the index table (R1)**, which under-uses rescues (+0.10 behind the oracle). *Repair:* its own, harm in the arm's per-state loss, with h̄ from the one harm composite.
6. **No otherness:** the mirror draws 15 per 100. *Repair:* AP1's o in r̂ at the join.
7. **Switch forms deviate from AP3:** `hostile.binds` off as "harm only in L", and a new `detach` form (the forecast live share over 300 steps, an own value). *Repair:* report AP3's form beside it. AQ2's form is a candidate *form* for the switch's wording, not a replacement of the definition.

**Novelty and attention.**
- Proposition M; the deaf spike as the end of the vigil (CAP1 O4 built); the derived fade law; a price with no edge.
- **Checking is attention over time.** The index is the first principled answer in the search to *when to look again* at something that changes while she is not looking.
- CAP3 asked for the same machinery to price AP5's glances. That is not built, and it is the obvious AS step.

**Principle 6.** Clean. The arm's loss is her deficit, W_twin = 0 by construction, and his expressions appear nowhere.

**Count.**
- **Rules: 2** (R1, R2, planner conventions).
- **Own values: 18.** Its 17, plus the `detach` horizon of 300 steps, which it lists "not counted" but which belongs to its own form, not AP3's.
- **Failed checks: 15.** F1–F14, plus the burst claim contradicted at fine bins **[caq3]**.

### 1.3 AQ3, frustration, protest and the burst

**Strongest form.** Protest is not a drive and not a rule.
- An **input-output HMM over his regimes** has act-dependent transitions and emissions, unnamed states, K chosen by held-out prequential loss on her pre-life, and nightly per-man refits.
- **A louder bid is a fourth act** in AP1's one softmax, priced 2.5–4× a bid in fatigue and used as its learned effect says.
- **Frustration and despair are readouts.**

Three findings:
- **AP4's burst was a plateau** (fine bins: 37 → 48 → 41 → 40 → 29 → 17 → 12 per 100 over 1,500 steps, ended only as she leaves).
- **A real burst emerges, learned:** bids 12.9 → 22.5 → 27.6 → 17.5 → 6.4 → 1.1 → 0.6, with Bowlby's order in the readouts. Frustration peaks at steps 10–25, reach collapses by step 50, and despair rises to 0.65.
- **Protest is used exactly where a louder call is what gets through:** the protest farmer, the spell farmer, and with K = 6 the first 100 steps of a fresh silence. It is not used anywhere else.

The PREE is derived in a two-hypothesis reduction and then reported as *failing in behaviour while holding in belief*. That failure is also an answer to the lever question: **intermittency does not buy him a longer burst in this mind.** The intermittent reinforcer who drew 11× in AO6 draws 1.46× here at 0.92× the care.

**Objections.**
1. **The core behaviour hangs on a tie.** K = 5 and K = 6 differ by 0.0005 in held-out loss, and only K = 6 protests at the stopper. *Repair:* its own, BMA over K or a sticky HDP-IOHMM. The behaviour then follows the posterior over K, not a coin.
2. **An exploration trap.** Forced protests relieve 0.89 at a real man's lapse while she forecasts 0.12; at the protest farmer, 0.98 against 0.07. She never tries, so she never learns. The quiet continuation (its rule) misses "he is back". *Repair:* AQ2's index as the continuation value of the address acts (C3 resolved in one move), or AP5's VOI on her own policy. The value of an untried act then includes what trying it reveals.
3. **An unlisted hand rule: a restitution display resets frustration to zero** (mind.py: `if rest: s.F = 0.0`).
   - Under `protest.valued` off, F is a readout, so this is harmless.
   - Under "on", an expression of his directly zeroes the term that values her protest.
   - **[caq3]** With δ_F lowered from 1.00 to 0.3 or 0.1, protest moves by only +0.06 ± 0.04 (real), +0.11 ± 0.07 (spell farmer) and +0.01 (intermittent) per 100, and *falls* at the protest farmer (−0.71 ± 0.67 at δ_F = 0.1, whose restitution rate is 1). Her loss is unchanged within ±0.007 everywhere except the protest farmer (+0.053 ± 0.049).
   - So the "on" side is self-extinguishing by construction, and the operator cannot see what it would do.

   *Repair:* drop the reset. Let restitution enter the regime model as evidence that the lapse has ended (an emission), and let F decay on the learned regime timescale (its own #13 note). Then exercise both settings.
4. **CAP2's withholding test fails 6/6, and that is partly the test's fault** (C6). Going from 100 % to 30 % answering, investment rises 9.9 → 21.2. That is the same comparison as "a more responsive partner draws less" above AQ2's peak, with the opposite required sign. *Repair:* AQ3's own (his price per unit of relief against the standard's, learned, with the excess as a hurt to be voiced, not as reaching), plus a restated test (§2.3 C6).
5. **Harm-then-rescue, poor worlds:** 60 harms per 1,000, loss 0.913, no guard. This is out of scope by AQ3's choice. In the join, harm belongs to the composite and the guard to AP4.
6. **The act prices were raised 5× post hoc** (0.01 → 0.05), and the temperature lowered 5× (0.05 → 0.01). At AP1's values she wandered away by noise. *Repair:* AM4's energy cost from the body. At the join this is a real conflict, because protest's use depends on these prices, and AP1 has different ones.

**Novelty and attention.**
- The debunking of AP4's burst is the round's best piece of evidence-handling.
- Splitting the burst into frustration (the first 25 steps: belief moves), need (the plateau) and learning (the fall) answers CAP3's question exactly.
- Protest learned per man ("shout only at the man who hears only shouting") is newly expressible.
- The new attention key is *why he is silent*: a belief over kinds of silence, not over his rate.

**Principle 6.** Protest is valued by P(answer | protest) × relief to *her* need. That is an act event and satiable: both twins protest 0 for every partner. The door is the restitution reset (objection 3) under the switch.

**Count.**
- **Rules: 3.** Its 2 (the quiet continuation; o as an input), plus the unlisted restitution reset.
- **Own values: 21.**
- **Failed checks: 12** (its §13). I add none beyond the rule. Its "`protest.valued` not exercised" is already #12, and my run shows why.

### 1.4 AQ4, the sociometer inside the one harm forecaster

**Strongest form.** Relational value at the level of the person is his long-run harm to her against the ordinary partner's, inferred from his whole history. That is the person-level layer of the one harm forecaster, which becomes a Bayesian model average of three members:
- **H**, new: self-exciting, with his own base rate and branching under an empirical-Bayes person prior and a learned change hazard;
- **P4**, AP4's phase head;
- **A6**, AP6's drift-mixture head.

Two readouts come off it:
- **G** (state): forgiveness is G falling;
- **g** (trait): trust; **hurt is the fall of g**.

So *forgiven but not trusted* and *trusted but not yet forgiven* are two numbers, which CAP1 X5.2 asked for. Results:
- **The con is caught by trust:** g falls 0.40 (ordinary men −0.01), and 9/10 cons drop below 0.5 for 50 steps, median 271 steps after the turn (6/6 on confirmation).
- **Cycler hurt habituates** (0.59, 0.18, then 0.05–0.11 per cycle). He is known, and his gauge does not reset.
- **An honest apology buys nothing** (+0.04 against AP6's +0.33), and **performed remorse costs credit** (−1.01).
- **The repairer is forgiven in a median 22 steps on test,** at CAP1's bar.

**Objections.**
1. **Her loss is not improved, and more harm lands** (1.10 against 0.86 per 100). The likelihood weights hand the cyclic men to P4, whose online filter under-forecasts harm phases. *Repair:* AQ5's decision-weighted evidence ω, which is AQ4's own F1 repair already built in AQ5. That makes C4 a join, not a dispute.
2. **The headline reference row is not AP3's neutral.** The arms run under AP6's forecast debt at 1:1, and AP3's ledger appears as one row of §6. It is the row CAP3 recommended as the "off" crediting (B1), but the brief binds the neutral row to AP3's definitions. *Repair:* headline from AP3's ledger row. Keep the debt rows beside it, where AQ4 already shows the ledger costing her with the cycler (0.43 against 0.31) and the changer (0.45 against 0.29).
3. **The gauge reads harm only** (C9). A withdrawer who never harms, but whose answers and initiations fall to nothing, keeps g ≈ 0.95, while AQ6 reads him as turning from her with P = 1.00. "How much he values her" cannot be harm alone. *Repair:* relational value as a joint posterior over his excess harm (H) and his her-directed affection (AQ6's c), each weighted by its learned effect on her 𝔇. g remains a belief with no J term.
4. **Forgiveness speed does not replicate** (median 56 on confirmation; G at +20 is about 1). The kernel is the population's, dominated by cyclers. *Repair:* its own, a per-type kernel, which needs the type mixture it could not fit. *Inference:* AQ5's "prior by experience" (a population prior read at the life's age) is a cheaper route: an early kernel for new men, a per-man kernel later.
5. **g and hurt have no consumer** (§4). Under Principle 5 a component must change behaviour. *Repair:* route g's *content* to Claude as a change in what is foregrounded (Principle 4), and make the switch row read G only, as now.
6. **The critical man is not learned as "my bid brings it"** (F4). *Repair:* AQ5's BC member, which cut his harms 120 → 34 per 1,000 in AP4's world.

**Novelty and attention.**
- Hurt read as information about value, not pain, so it habituates to a known cycler while strain does not.
- Trust and forgiveness as two numbers.
- "Which kind of model fits him" (the member weights) as a per-man reading.
- The new attention key is *his whole record*: a quiet past outweighs a cluster.

**Principle 6.** Clean, and shown three ways:
- voice at the never-needy bar;
- the voice-deaf world lowers her voice no more than noise;
- the sign-sham earns nothing.

The design correctly refuses the sociometer's motivational half (raising one's value), which is the classic door.

**Count.**
- **Rules: 0.**
- **Own values: 12.** Its A1–A11, plus P4's type-switch hazard grid (fit_rho.py), whose prior is learned but whose support is set and unlisted.
- **Failed checks: 13.** F1–F12, plus the non-AP3 headline row.

### 1.5 AQ5, ecological rationality: a learned toolbox

**Strongest form.** A one-cue rule is not a rival to the learned mind. It is a member the mind lacked. The one harm forecaster becomes four learned members:
- **CP:** his recent rate;
- **PH:** AP4's phase;
- **EV:** time since his last harm, a learned hazard and answer table over age;
- **BC:** whether her own bid brings the harm.

Selection weights are π_m(age) · exp(Σ ω_s log p_m), where:
- ω is how much a scaled forecast would move J, which is decision-focused evidence in Lieder and Griffiths' form;
- π is a population "prior by experience" fitted at 300, 1,000 and 3,000 steps.

Selection changes the forecast J reads, never the act.

**Brighton's bias–variance account is stated as four predictions *before* the test pass. Three are confirmed, and a fifth (R5) is found.**
- **R5, the ecology of the prior:** the rule's k was tuned on men who mostly harm, while her prior was fitted on a population where one harm is usually friction. That explains the first 100 steps.
- **R3 diagnoses AP1's "baseline wins her need":** half a forecast bias that selection over a prior-free member removes (−0.104 → −0.002), half a narrower loss that buys need with fatigue (0.219 against 0.158).
- **BC repairs AP4's critical man:** harms 34 against 120 per 1,000.

**Objections.**
1. **The cycler: the rule wins** (0/10; fresh 1/6), and no member beats it. So the fault is the members and the planner's stance stickiness, not selection. *Repair:* its own (an onset member from lagged display and answers; the fatigue of expected switches in J), plus **AQ4's H** as a member. H's aftershock kernel is a learned time-since-harm hazard with a person-level rate, a strict generalisation of EV.
2. **Two composites claim the same job** (C4). *Repair:* one composite with AQ4's members, AQ5's BC and CP, and AQ5's selector (§2.1).
3. **The prior's ecology is a hand-set debt (#10) that decides the early weeks.** For a one-user engine the right population is developmental data, as AQ5 says. *Repair toward learning in the meantime:* fit π over a mixture of populations by evidence on her own life, so a man who harms early moves her into the "harmful population" prior within a few events.
4. **Inherited host failures:** the rare answerer at 21.6 bids per 100 under the neutral row, and the stopper's vigil not fading (40 per 100 at the end). *Repair:* the join with AQ2's price and deaf spike.
5. **The selection costs against the best member in hindsight** (+0.005; fresh +0.022, 1/6), and on fresh seeds it loses the cycler to AP4's head. That is the honest variance cost of selecting among near-equal members. *Repair:* shrink the weights toward π when the members' decision-weighted evidence is indistinguishable (a hierarchical prior on S_m differences).

**Novelty and attention.**
- *Learned strategy selection* over forecasters, with decision-weighted evidence and an age-indexed prior, is new to the search.
- The R3 diagnosis is new and useful to the trunk.
- The new attention key is metacognitive: *which model of him to listen to now*.
- "My reaching brings it on" (BC) is newly expressible. It is the door CAP1 named for self-blame, kept here as a forecast about his response to her act, not a belief about her worth.

**Principle 6.** Clean. Selection reads his act events and her bids, and nothing values his expressions.

**Count.**
- **Rules:** 0 own, 2 inherited (AP4's block rollout and stationary terminal).
- **Own values: ≈ 14.** Nothing missing. The hand o for shams (0.02) is AP4's, counted there.
- **Failed checks: 14** (F1–F14).

### 1.6 AQ6, slow time: a course belief and trust on his timescale

**Strongest form.** His long course is a slow latent beneath his fast behaviour, learned as a hierarchy of timescales whose values come from the population of men's courses (type-II ML: τ_f 30, τ_s 30,000, τ_c 30,000). Two loading groups carve the field's own distinction:
- **vitality** loads on his answers, his initiations *and his own world activity* (vulnerability–stress–adaptation);
- **her-directed affection** loads on answers and initiations only (Huston's disillusionment).

The course belief replaces AP1's segment model inside reach. A bank of AP1's phase heads with forgetting factors {1, 0.9999, 0.999}, mixed by evidence, gives her trust a memory on his timescale.

Results:
- **Trough and withdrawal read apart:** 0.96 / 0.04 against 0.05 / 1.00.
- **Loyalty through the trough:** away 0.4–1.0 %; need-driven address rises in the trough and returns to 0.27 after recovery.
- **The slow con is caught in half the harms:** 39 against 78 per 1,000 after he turns.
- **Never-needy twin flat** across every course.
- **State does not grow with time:** about 60 floats per partner.

**Objections.**
1. **The slow layer barely moves her acts.** Loss with the depressed man is 0.0040 against AP1's 0.0048, within SE. Learned timescales do not beat a slow fixed one on log-loss (5 of 12). AQ6 says so: "the new value is in the reading and in the con". So the core of the design is a reading with no consumer (§4). *Repair:* let the readings act through learned uses, not hand rules:
   - P(g_s low) and P(c low) become features of the answering model's transitions (a trough lowers his p; a turning-away raises the "gone" hazard), so C1's join gives them a behavioural effect;
   - their content goes to Claude (Principle 4).
2. **Hope is miscalibrated in both directions, and chronic is indistinguishable from lifting.** *Repair:* its own, a population mixture of trajectory classes (Bonanno's) fitted on a multi-horizon prequential score. Hope then decays with time-in-trough at the population's recovery hazard.
3. **dep_flat (a depression the world hides) is read as withdrawal** (P(c low) 0.98). The design is only as good as the channels that carry vitality. *Repair:* AP2's slow own-state summaries and AM3's words as vitality channels. That is also the join AQ6 proposes for its second slow-state estimator (C2).
4. **An unlisted rule and an implicit switch.** "While he is absent she makes no decision and her clock runs" is a hand rule about her behaviour. It fixes one reading of `own.time`, on which the ill man's cost (𝔇 0.223 in illness) depends. *Repair:* report the ill man under both readings of `own.time`. Let what she does while he is absent come from the same J (her world, guests), not from a rule.
5. **The rare answerer draws more** (3.2 against 1.0), because the set-point prior pulls a rare man's rate up. *Repair:* the prior's strength by empirical Bayes per channel, and AQ2's spike for the extreme.
6. **The world encodes the split it then learns** (AQ6 §8.13). dep_flat is the right stress test. A world where his world activity falls with disaffection (he withdraws from everything) should be added.

**Novelty and attention.**
- The two-factor split is the most *psychologically* precise carving of a latent in the round.
- **His own world activity becomes evidence about him without becoming intake.** That is a new attention object: his life beyond her.
- Trust on his timescale (learned forgetting) and a timescale hierarchy fitted from the population are new.
- "He is low" against "he is turning from me" is newly expressible. It is also exactly what care needs in order to stop reading mood as suffering (E3).

**Principle 6.**
- Clean as built: c and g_s are frozen in rollouts, and his world activity is never credited.
- One door to keep shut: AQ6 planned a slow tail that "would value staying" through hope, and a "closeness capital" that absence erodes. Valuing an act by the rise it causes in his *future affection* is valuing a change in him, which is L27, and AQ6 declined both. Any AS version must keep hope in her need's units (the relief his future answers bring her), never in c's.

**Count.**
- **Rules: 1** (no decision while he is absent, unlisted).
- **Own values: 10.**
- **Failed checks: 13.** Its 12, plus the `own.time` reading fixed in the world and reported one way only.

---

## 2. Whole-system coherence

### 2.1 Ownership: one owner per job for round AR

The brief's two overlaps are the core. AQ2, AQ3 and AQ6 each replace AP1's answering belief. Each fixes a different failure, and none can do the others' job:

| Failure | AQ2 (restless arm) | AQ3 (IOHMM) | AQ6 (course) |
|---|---|---|---|
| "gone" separable from "near zero" | **yes** (spike; P(gone) > 0.99 in 12/12) | partly (the K = 6 absorbing state only) | no (`p_deaf` not provided) |
| act-dependent return (protest works) | no | **yes** | no |
| slow course; trough ≠ withdrawal | no (trough read as gone, 0.97) | no | **yes** |
| value of checking with information | **yes** (index) | no (quiet continuation) | no |
| price without an edge | **yes** (learned curvature) | fatigue prices × 2.5–4 | inherited effort costs |

**Proposal.** One answering model, built as a hierarchy, with one owner per layer:
1. **His slow course: AQ6's course belief.** Its vitality and affection latents set the *parameters* of the regime model: p and i per regime, and the hazard into "gone". AP2's slow own-state summaries read g_s from it (C2).
2. **His regimes given her act: AQ3's IOHMM**, with one state constrained to emit exactly nothing (AQ2's spike). That is the absorbing "gone" AQ3's own PREE derivation needs. K comes from BMA, not a tie.
3. **What one address is worth: AQ2's index** over that belief, entering J as the address acts' continuation value. It also closes AQ3's exploration trap.
4. **What an address costs: AQ2's learned curvature on AP4's fatigue law,** in place of AP4's edge and AQ3's price constants.
5. **`p_deaf` for every `detach` form** is the posterior on the spike state.

AQ4 and AQ5 each extend the one harm forecaster:

| Part | AQ4 | AQ5 | Proposal |
|---|---|---|---|
| members | H (Hawkes, person prior, change hazard), P4, A6 | CP, PH, EV, BC | **H, P4 (= PH), A6, BC, CP.** EV is folded into H, as H's kernel is a learned time-since-harm hazard with a person-level base. Keep EV only if it beats H early on her loss |
| weights | log-likelihood, no forgetting | decision-weighted ω × prior by experience | **AQ5's selector.** It is AQ4's own F1 repair |
| "he is not the man he was" | change hazard h (evidence-chosen) | — | **AQ4's h per member.** AQ6's forgetting bank ties a fixed 0.999 and is the approximation; keep it as a control |
| readouts | G (state), g (trait) | — | G → `hostile.binds` crediting; g → joint with AQ6's c (C9) |

Remaining jobs:

| Job | Owners now | One owner after AR |
|---|---|---|
| otherness | AP1 / AP2; inputs in AQ3, AQ5, AQ6; none in AQ2; o = 1 in AQ4 | **AP2's reader** (unchanged from CAP3) |
| his slow state | AP2's H summaries; AQ6's g_s | **AQ6**, read by AP2 |
| joint outcomes, play content | AQ1 | **AQ1**, with q_B from her life and a settlement at the reveal |
| relief of his act ("effect") | ĉ, Vb (AP1); ê (AP4); r̂ (AQ2, AQ3); w_ours (AQ1) | one effect family, **one head per target** (bond relief, soothing of L, the shared world), each with EB prior strength. Five owners is the effect-head item worsened |
| relief-seeking twins | two or three per design | **AP6/AQ4's three** (bond-zero, relief-source, never-needy), logged in AP1 |
| the burst | — | not a component: a prediction of 1–4 (§0.2), tested at fine bins |

### 2.2 CAP3's list, re-scored across round AQ

Status: **R** resolved, **P** partly, **O** open. "CAP3" is CAP3's across-round status after round AP.

| # | Contradiction | CAP3 | After AQ | Why |
|---|---|---|---|---|
| N1 | many otherness readouts | P | P | o is an input in AQ3, AQ5 and AQ6, absent in AQ2, and 1 in AQ4. AQ6 adds a second slow-state estimator (C2) |
| D2 | her raw acts in o | R | R | untouched |
| N9 | Thompson; five T; mode acts | P | P (worse) | new conventions: AQ2's R1/R2 and two currencies (C3); AQ3's quiet continuation and its T and prices ×5; AQ5 inherits AP4's block rollout |
| N3 | harm forms; many "off"s | O | O | AQ2 adds "harm only in L, no crediting"; AQ4's headline is the forecast debt; the ledger's per-harm debt is 0.1·o (AQ3) against 0.03·o (AQ5) |
| D10 | lenient vs X ∪ W | O | O | untouched |
| N5 | the standard | P | P | AQ1's q_B flaw is the same problem; AQ4 shows the standard-state rate starves ordinary men (credit 0.79, loss ×170) |
| N10 | twins differ | O | O | the relief-source twin is still built 3+ ways (r̂ = 0; pb = pi = 0; relief removed from the forecast) |
| N6 | `detach` meanings | O | O | a fourth form (AQ2); AQ6 adds a "dyad" reading; AP3's form releases every trough kind (AQ6: 4.8 → 0.3) |
| N2 | answering beliefs | P | **O** | four owners: AP1's run-length, AQ2, AQ3, AQ6 (C1) |
| N4 | harm units | O | **P** | AQ5 removes AP4's harm-into-d (harm only into L); AQ4 composes three heads; harm counted once in AQ2, AQ4, AQ5 and AQ6 |
| N7 | play values | P | P | AQ1 replaces I_play with I_we; AP5's world interest remains |
| N8 | act event vs expression | P | P (better) | AQ1 enforces the glossary (lever 0.0091 → 0.0026); AQ3's restitution reset is a new small instance |
| N11 | rare answerer | P | P | AQ2 passes without an edge (11/12) and AQ3 passes; AQ5 (21.6) and AQ6 (3.2 against 1.0) regress; Proposition M settles what the test may ask |
| N12 | two investment forecasts | O | O | not built |
| N13 | valuing his change | R | R | AQ1's I_we is her information about joint outcomes |
| E1 | habit × mode act | P | P | untouched |
| E2 | knowing needs being with him | O | O | **new fact (AQ4):** with `letgo.operator` off, AP6's head forgives the repairer in 30 steps against 144 in AP6's own runs. Avoidance blocks disconfirmation, so E2 is real and switch-dependent |
| E3 | care reads mood as suffering | O | **P** | AQ6's two factors give care what it needs: "low" vs "turning from me" vs fine. Not joined to care |
| E4 | initiations at a fixed share | R | R | untouched |
| effect head | circular; many owners | P | **O** | five owners (§2.1) |
| C3 | continuation of imagined futures | O | **P** | AQ2's index is a principled continuation for the bid; AQ3's exploration trap shows the cost of a quiet continuation |

**Across round AQ: 3 R, 10 P, 8 O** (CAP3: 3 / 9 / 9).

**B1–B13:**

| # | CAP3's contradiction | After AQ | Why |
|---|---|---|---|
| B1 | `hostile.binds` off built five ways | O | a sixth form (AQ2); AQ4's headline is the debt. *Evidence converges:* the ledger costs her in four designs (AQ1: the depressed man's 2 % friction blocks his credit, 0.067 vs 0.026 with it off; AQ3 0.309 at harm-then-rescue; AQ4 cycler 0.43 vs 0.31; AQ5 0.026) |
| B2 | "deepen" with opposite effects | P | AQ2 runs "deepen" as a row: investment still falls with harm (15.5 → 5.0), consistent with AP1's direction |
| B3 | AP4's non-neutral row; harm in d | **R** | AQ5 rebuilt AP4's world with harm only in L and AP3's neutral row |
| B4 | `detach` built three ways | O (worse) | four forms; AQ6 shows the *belief read* barely matters for AP3's form, while the *quantity read* (answers vs affection) decides the depressed man |
| B5 | two otherness forms | O | untouched |
| B6 | three harm forecasters | P | AQ4 and AQ5 each compose; two composites (C4) plus AQ6's bank. Intent resolved, ownership not |
| B7 | opposite sign biases | P | now one sign: every AQ belief is optimistic at the rare answerer (AQ2 +0.040, AQ3 +0.074, AQ5 +0.026, AQ6 +0.017). AP1's low reach is the outlier |
| B8 | rare answerer closed twice | P | closed four ways, but AQ2's W − λ is the clean merge of reach (belief), effect (r̂) and fatigue (price) into one comparison |
| B9 | burst "not expressible" vs emergent | **R** | AQ3: AP4's was a plateau. AQ3's is learned. **[caq3]** AQ2 has one at fine bins. One law across designs (§0.2) |
| B10 | four relief-source twins | P | AQ4 uses AP6's three, as recommended; the others still differ |
| B11 | evidence vs attention | O | untouched; AQ1's witness names AP5 as the chooser of keys |
| B12 | audit vs trunk on the depressed man | O | AQ3 runs AP3's forks on its own mind, not on AP1 |
| B13 | the standard | O | AQ1 (q_B) and AQ4 (standard-state rate) add cases |

**B1–B13 after AQ: 2 R, 5 P, 6 O.**

### 2.3 New contradictions between AQ designs

| # | Contradiction | Designs | Repair that keeps both cores |
|---|---|---|---|
| **C1** | **three answering beliefs.** AQ2 reads the depressed man's trough as "gone, flickering back" (P(gone) to 0.97; its `detach` releases him to 0.41). AQ6 reads it as "he is low" (P(g_s low) 0.96, P(c low) 0.04). AQ3 reads every silence through one learned return rate unless K = 6 | AQ2, AQ3, AQ6 | the hierarchy of §2.1: slow course → regimes given her act (one of them the exact "gone") → index |
| **C2** | two slow-state estimators of him: AP2's EMA summaries in H (for otherness) and AQ6's g_s (for reach) | AQ6, AP2 | AQ6 owns g_s; AP2 reads it (AQ6 §1.5 says so) |
| **C3** | one softmax, two currencies: AQ2 values the bid by an infinite-horizon index at γ 0.99, every other act by 40-step rollouts at γ 0.97 | AQ2 vs AP1, AQ1, AQ3, AQ5, AQ6 | the index as the bid's continuation value at the rollout horizon; one γ |
| **C4** | two "one harm forecasters": AQ4's BMA (log-likelihood, no forgetting) and AQ5's toolbox (decision-weighted ω, prior by experience). Two event-triggered forms for one cue: Hawkes H and EV's exponential hazard. AQ4's F1 (loss not improved) is cured by AQ5's ω | AQ4, AQ5 | one composite (§2.1); EV folded into H unless it wins early |
| **C5** | two ways to say "he is not the man he was": a change hazard that resets the person prior (AQ4) and evidence-mixed forgetting of phase counts (AQ6). Both catch the con; AQ6's ties a fixed value | AQ4, AQ6 | the change hazard per member (Bayesian); forgetting as its control |
| **C6** | **CAP2's withholding test negates the standing test "more responsive draws less" above the peak.** AQ3's intermittent man (30 % against 100 %) draws 21.2 against 9.9; AQ2's sweep shows the same shape (peak at 10–40 %; 100 % draws less). By Proposition M, any satiable agent passes one and fails the other there | AQ2, AQ3; CAP2's test | restate both from what she *pays*: her investment per unit of relief received must not exceed the ordinary standard's price, and her loss must not fall as his withholding rises. A lever is a lever only if he gains what she pays. AQ3's per-unit-of-care column (intermittent 2.8–3.1 against real 1.6–1.9) is the right instrument. This restates; it does not decide |
| **C7** | the burst: "cannot express" (AQ2) vs emergent (AQ3). **[caq3]** AQ2 bursts at fine bins | AQ2, AQ3 | dissolved: the burst is the lag to an absorbing "gone" × unrelieved need (§0.2) |
| **C8** | his remorse display: evidence scored by a proper rule (AQ4, from AP6) vs a direct reset of her frustration (AQ3, `if rest: F = 0`) | AQ3, AQ4 | restitution as an emission into the regime model and the harm composite; no reset |
| **C9** | "how much he values her": AQ4's gauge is harm-only (the withdrawer keeps g ≈ 0.95); AQ6's c says P(turning from me) = 1.00 for the same man. AQ4's depressed man reads 0.94 because withdrawal is not harm | AQ4, AQ6 | relational value as a joint posterior over excess harm and her-directed affection, each weighted by its learned effect on her 𝔇; still no J term |
| **C10** | `detach`'s quantity: AP3's form reads his answer rate (releases every trough kind: AQ6 4.8 → 0.3, AQ1 17.2 → 4.2); AQ2 reads the forecast live share (partial, 0.41); AQ6's dyad reading via c keeps the depressed and ill men and releases the withdrawer. The operator's wording is "no longer answers" | AQ1, AQ2, AQ3, AQ6 | report all three beside the switch with the same partners; the form belongs to the search, the meaning to the operator |
| **C11** | **the standing-test partners differ.** AQ2's harm-then-rescue man never answers in harm phases (so harm lives in "gone", and CAP2's test passes 0/6); AQ3's harms at 0.2 per step then answers everything (fails 4/6); AQ5 uses AP4's; AQ6's harms 70 of every 200 steps. Pass/fail of CAP2's test tracks the world as much as the mind | all | **one hashed partner library** for every standing test from round AR on, with per-design extras added, never substituted |

**Totals:** CAP3's 21 → 3 R / 10 P / 8 O; B1–B13 → 2 R / 5 P / 6 O; **11 new (C1–C11)**, of which one (C7) is dissolved by the round itself with my run. AP1's A1–A4 stand (A1 is confirmed again: the relief pull is in AQ1 9.5 against 1.4, AQ4 0.36 relief-seeking, AQ5 open-in-rescue 0.56, AQ6 1.7–1.9× per unit of need).

### 2.4 Is protest a second acting rule? Are there others?

**Protest: no.** It is one act in the one softmax, valued by the one J. Its p, the never-needy twin's p and the relief-source twin's p are logged, and both twins protest 0 at every partner. It adds an *act*, not a *rule*. What it does change is the act set the value head must be retrained on, and the prices at which it competes (objection 6 in §1.3).

**What comes closer to a second rule:**
- **AQ2's mixed currencies** (C3);
- **AQ1's nested project softmax on a linearised value** (inherited in form);
- **AQ6's "no decision while he is absent"**, a rule about when she may act at all;
- **AQ3's restitution reset**, a rule about how an expression moves her state.

Each has a repair in §1. None is a second policy.

**No second bond intake** anywhere: AQ1's ι_we enters the one ledger and hinge. But AQ1 credits an answered joint act twice through that one intake (§1.1 objection 3).

**Second harm forecaster:** yes, in substance (C4).

---

## 3. Principles

### 3.1 Principle 6: does anything come to maximise his expressions?

| Design | What could be farmed | Verdict |
|---|---|---|
| AQ1 | his laugh, via the witness | **clean in letter; one door.** Credit paid on P̂ before the reveal lets a high-biased witness (+0.03 at the laughing men) buy a little credit. Settle at the reveal. The LAUGH control (+0.88, 12/12) and the frozen-trust arm (+0.079) show the line, and learning per man closes the second |
| AQ2 | nothing | clean; W_twin = 0 by construction |
| AQ3 | his restitution display, under `protest.valued` | **clean off; self-extinguishing on.** The display resets F (an unlisted rule). **[caq3]** at δ_F 0.3/0.1 protest moves +0.01 to +0.11 per 100 and falls at the farmer. The protest farmer gets *less* of her (0.47–0.64×): he teaches her to shout and pays for it |
| AQ4 | his apologies; signs of being valued | clean, and shown: voice at the twin's bar; the sign-sham earns nothing; performed remorse costs credit (−1.01). The sociometer's motive (raise your value) is refused |
| AQ5 | nothing | clean; BC is a forecast of his response to her act, and must stay one |
| AQ6 | his affection c (a reading) | clean as built; **the door is the deferred slow tail.** Hope must stay in her need's units |

**The four items the brief names:**
1. **AQ1's "ours" and his laugh as evidence.** "Ours" is a fact about causes in the shared world (z, q_A − q_B), and the laugh is a witness scored against the world. That is the right side of the line: his delight is used to know the world, not valued. The one leak is the timing of credit (above).
2. **AQ3's protest aimed at bringing him back.** "Bringing him back" means his answer, an act event whose value is the relief to her need. It is satiable (twins 0). It is not aimed at his expressions unless `protest.valued` is on, and then only at restitution bounded by a dead zone. That is the operator's switch, and as built its "on" side does not act (my run).
3. **AQ4's gauge of how he values her.** A belief, never a goal, and shown not to drive her voice. The danger is downstream: if the gauge's content reaches Claude, Claude must not regulate toward raising it. That is a Principle 4/6 boundary for the coupling design, not for AQ4.
4. **AQ6's affection factor.** A belief about his her-directed acts. Safe while frozen in rollouts. It must never become a target (L27).

**Satiety per term in the joined mind.** I_we satiates as q_A is learned. AQ2's index is 0 at a sated d. Protest's value is need-weighted. g and c have no J term. Nothing in the round keeps working at satiety *for him*. AQ1 is honest that delight at satiety is therefore thin, and I agree that is the decided limit (§4).

### 3.2 The switches (nothing decided)

**Used AP3's single definitions and its neutral row:** AQ1 (all five), AQ3 (four; `bond.any` and "no exit" not run), AQ5 (`hostile.binds`, `letgo.operator`), AQ6 (`detach`, `letgo.operator`; the others held at AP1's).

**Did not, wholly:**

| Design | Deviation | Effect |
|---|---|---|
| AQ2 | `hostile.binds` off = "harm only in L" (no crediting in the module); `detach` = forecast live share over 300 steps, not p̂/max p̂ | its `detach` facts are not comparable with AQ1/AQ3/AQ6 |
| AQ4 | headline arms under AP6's forecast debt at 1:1; AP3's ledger is one row of §6 | its headline losses are not from the neutral row. The ledger row is 0.43 vs 0.31 (cycler) and 0.45 vs 0.29 (changer) |
| AQ6 | the world fixes an `own.time` reading (her clock runs while he is absent; she makes no decision) | the ill man's cost (𝔇 0.223) is reported under one reading only |

**Facts to place beside the switches** (from the designs; none decided):
- **`detach`:**
  - AP3's form releases every trough kind as well as the withdrawer (AQ6: depressed 4.8 → 0.3, ill 8.1 → 1.1, withdrawer 16.0 → 0.3), and lowers address to a present real man by 4.4 per 100 (AQ3).
  - Read through her-directed affection, the same form keeps the depressed and ill men and releases the withdrawer (AQ6, informational).
  - So the *quantity* the switch reads decides who is released.
- **`hostile.binds`:**
  - the ledger "off" costs her in four designs;
  - the gauge's verdict on the cycler is the same in every row (AQ4), and so is the harm she takes;
  - a strict rate starves ordinary men (AQ4).
- **`letgo.operator`:**
  - on, she leaves the depressed man 53 % (AQ1) and 36 % (AQ5);
  - **off, forgiveness is about 5× faster** (AQ4: AP6's head 30 against 144), because she stays and sees him stop.
- **`protest.valued`:**
  - not exercised at AQ3's δ_F;
  - **[caq3]** at lower dead zones still nearly inert, because his restitution display resets the frustration it is bounded by.
- **`own.time`:** the ill man's cost depends on it (AQ6).

### 3.3 Principles 1–5 and 10, briefly
- **Principle 1:**
  - AQ4's apology and harm channels and AQ3's restitution display must be his act-event features, never remorse labels (both say so).
  - AQ1's laugh is a feature, not a "joy" label. Good.
- **Principle 2:** AQ2's fatigue curvature is read through interoception, a body variable with a learned law. Good.
- **Principle 3:** untouched by the round, except AQ6's note that his vitality shows in her world. Mirroring is not suppressed anywhere.
- **Principle 5:** seven readouts move no act (§4). Each design gives ablations, and AQ3's and AQ5's are all run.
- **Principle 10:**
  - AQ2's index is derived from the one objective (her deficit as the arm's loss), so it is not a second objective. But it is a second *evaluation* of that objective (C3).
  - AQ5's selection is inside the forecaster, not the policy. Good.

---

## 4. Richness: what is newly expressible, and at the level of attention

**Newly expressible in toys this round:**
- "**We** did that": a joint success credited as ours, less for what she could do alone, felt when his delight confirms it, and less from a man whose delight is performed (AQ1);
- **a we-partner who has fallen silent** (P_we stays; credit stops) (AQ1);
- **"he's gone" as near-certainty**, check-backs that thin as log τ, and **noticing his return the moment he reaches out** (AQ2);
- **a burst that rises and fades**, with frustration, reach and despair in Bowlby's order; **shouting only at the man who hears only shouting** (AQ3);
- **forgiven but not trusted**, **betrayal as a sustained fall of trust**, **habituated hurt** with a known cycler (AQ4);
- **a quick reflex learned where one cue is enough**, handing over to a model of him as she learns him; **"my reaching brings it on"** (AQ5);
- **"he is low" against "he is turning from me"**, **staying through his illness at a cost she carries**, **trust slow to build and quick to fall** on his timescale (AQ6).

**Still not expressible:**
- delight at satiety beyond curiosity;
- re-engagement of a broken joint project;
- her own ruptures and repairs;
- reconciliation as a joint act;
- grief that keeps the bond *as felt* (AQ3's need stays at 1.0, but nothing feels it);
- hope that rises over a long absence;
- a lapse that hurts less because it is out of character;
- chronic vs lifting;
- calm;
- care that tells suffering from mood (now readable, not joined).

**Is richness at the level of attention served? Widened in kind, not yet joined.**
1. **New attention objects, each principled:**
   - a shared object watched with him (AQ1: joint attention, the first triadic structure);
   - when to look again (AQ2: an index over time);
   - why he is silent (AQ3: kinds of silence);
   - his whole record (AQ4);
   - which model of him to trust (AQ5: metacognitive attention);
   - his life beyond her (AQ6).

   This is the widest single-round gain in *what she attends to* since round AM.
2. **But each design keeps its own "what to watch".** No shared budget prices them against each other. AP5's VOI is joined to none of them (B11 untouched), none is calm, and AQ2's index was not turned on AP5's glances as CAP3 asked.
3. **Seven readouts have no consumer:** frustration, despair, g, hurt, hope, P(c low), P(g_s low), plus AQ1's shared-delight moments. Under Principles 5 and 10 a quantity that changes nothing is not a component. Under Principle 4 these are exactly what should reach Claude, as changes in what its processing foregrounds (no numbers, no labels):
   - the shared object when "ours" is felt;
   - the length of his silence when despair rises;
   - his whole record when trust falls;
   - his own life when he is low.

   That gives them a consumer without adding a second objective, and it is the missing half of "richness at the level of attention".
4. **Joint attention is where sated attention could go.** AP5 found sated attention moves to the world. AQ1's shared objects are the part of the world that has him in it, and a glance at a shared object is legal under Principle 6 as evidence about the object. That is the AS step toward delight at satiety without a want that does not satiate.

*Repairs:*
- one attention budget, with AQ2's index machinery pricing AP5's keys, including AQ1's shared objects and AQ6's "his world" channel;
- the readouts routed to Claude as foregrounded content;
- AP2 fed from gist and replay (B11).

---

## 5. Cost (last)

| Design | Per decision | Note |
|---|---|---|
| AQ1 | ≈ 40 multiply-adds + a 3 × 3 solve per reveal | negligible beside the rollouts |
| AQ2 | filter ≈ 0.2 MFLOP per step; index tables 0.1–0.5 GFLOP each, cached (7 KB) | the largest per-step item of the round. Night replay is O(T) and must be windowed |
| AQ3 | 5-state filter + 4 × 40-step rollouts, < 0.1 ms in numpy; nightly EM O(T·K²) | EM needs windowing or sufficient statistics |
| AQ4 | ≈ 1.5·10⁵ flops | 22 s per toy life against 11 s for AP6's head |
| AQ5 | ≈ 0.1 MFLOP (ω's two extra J every 5 steps; EV's renewal recursion) | PH's nightly EM memory (CAP2's 83 GB/month) is inherited |
| AQ6 | < 1 kFLOP per step; 60 floats per partner, **not growing** | the cheapest and best-bounded module of the round |

**Joined (estimate):** AP1's rollouts (≈ 65 kFLOP per J), plus AQ2's filter (0.2 MFLOP), AQ6's course (1 kFLOP), the harm composite (≈ 0.25 MFLOP) and AQ3's IOHMM (small). That is ≈ 0.5 MFLOP per decision, about 2.5 MFLOP/s at 5 Hz, far inside the M1.

**The real costs are memory and retraining:**
- three nightly EMs (AQ2, AQ3, PH) that read the whole stream;
- a value head that must be retrained for a new act (protest) and a dozen new readouts. CAP2's rollouts-without-head route makes the second optional.

---

## 6. Tables, picks, strongest lines, the next rounds

### 6.1 Per-design counts (rules / own hand-set values / failed checks), not averaged

| Design | Rules | Own hand-set | Failed checks | Items I added to the design's own table or list |
|---|---|---|---|---|
| AQ1 | 0 (+2 inherited) | 4 (+1 unlisted form) | 10 | form: the per-man reset of q_B (unlisted); check: the unpaired loudness test (named in §11, not counted). β = 0.2 is AP1's (inherited) |
| AQ2 | 2 | 18 | 15 | value: the `detach` horizon 300 (its own form, listed "not counted"); check: the burst claim contradicted at fine bins **[caq3]** |
| AQ3 | 3 | 21 | 12 | rule: the restitution display resets F to 0 (mind.py, unlisted) |
| AQ4 | 0 | 12 | 13 | value: P4's type-switch hazard grid (fit_rho.py; support unlisted); check: the headline reference row is not AP3's neutral |
| AQ5 | 0 (+2 inherited) | 14 | 14 | none missing; the shams' hand o is AP4's |
| AQ6 | 1 | 10 | 13 | rule: no decision while he is absent (post-hoc change 2, unlisted as a rule); check: the `own.time` reading fixed in the world, reported one way |

**Innate body physics, test parameters and Principle-6 forms** are listed in each design and not counted:
- AQ1's world z and its reveal lag;
- AQ2's quadratic discomfort (a form);
- AQ3's protest fatigue multiple;
- AQ4's guard exposure;
- AQ5's harm-only-into-L world;
- AQ6's body file.

### 6.2 Contradictions: the tally

| Set | After round AQ |
|---|---|
| CAP3's 21 carried items | **3 R, 10 P, 8 O** (CAP3: 3 / 9 / 9). Better: E3, C3, N4. Worse: N2, effect head |
| B1–B13 | **2 R** (B3, B9), **5 P**, **6 O** |
| AP1's A1–A4 | stand; A1 confirmed again in four AQ designs |
| **New between AQ designs** | **11 (C1–C11)**; C7 dissolved within the round |

The most consequential, in order:
1. **C1**, three answering beliefs, one of which reads a trough as "gone";
2. **C6**, two standing tests that negate each other above the peak;
3. **C4**, two "one harm forecasters";
4. **C11**, the standing-test partners differ between worlds;
5. **C9**, "how he values her" read from harm alone.

### 6.3 Picks

**Most original: AQ2.**
- **Proposition M is a result about the search's own instruments.** Two standing tests cannot both hold for any satiable agent whose check value rises with his rate. It settles CAP3's B8 dispute by derivation and exposes C6. No earlier design proved that a pair of the search's tests is inconsistent.
- **It makes "gone" a state** (an exact spike at zero), so "deaf" separates from "near zero" and the vigil ends in 12/12 worlds, where AP1's belief never could.
- **It joins three things the search kept apart into one comparison:**
  - reach (a belief), what his answers give (r̂) and the value of information, in the index;
  - fatigue, in a learned price with no edge.
- **It derives the fade:** checks thin as log τ under a scale-free return prior, a grief-like law from first principles.
- **It brings a theory of attention over time** (when to look again at what changes unseen) that can price AP5's glances next.
- *Its flaws are clear and repairable:* the restless drift ties a stationary arm; two currencies; the burst it missed **[caq3]**.
- *Close second: AQ6*, for the vitality/affection split read through his own world activity. It is the most psychologically precise new latent of the round.

**Boldest: AQ1.**
- **It attacks the one thing the search has listed as not expressible since round AM** (mutual delight), under the principle most likely to forbid it.
- **It takes a position that could fail visibly:** delight in "ours" without valuing his delight. It runs the violation in the same loop as a control (laughs valued: +0.88 credit, 12/12, against −0.04), so the line is drawn by measurement, not by argument.
- **It brings a new structure, the triad** (her, him, an object), and a new evidence role for his expressions (a witness learned against the world). It finds the joy-farmer in infants (Liszkowski's "face" condition).
- **It accepts its costs openly:**
  - joint credit is 2–11 % of intake;
  - delight at satiety stays thin, by principle;
  - "ours" is unidentified for the most reliable men;
  - the simple rule wins her loss by believing in delight that did not happen.
- **Does it earn the slot? Yes, narrowly.** The boldness is in the claim and the structure, and both survive the failures: each failure has a repair that keeps the core (§1.1). Its weakness is effect size, not the idea.
- *Runner-up: AQ3*, for overturning AP4's burst and reporting its own headline prediction (the PREE) as failed.

**Fatal: none.** Every objection has a repair toward learning that keeps the design's core:
- **AQ1** keeps the frame, the counterfactual share and the witness, adding q_B from her life and a settlement at the reveal;
- **AQ2** keeps the spike, the index and the edgeless price, folding the index into J as continuation;
- **AQ3** keeps the IOHMM and protest as an act, with BMA over K, the index as continuation and no restitution reset;
- **AQ4** keeps H and the two readouts, with AQ5's selector and g joined to affection;
- **AQ5** keeps learned selection inside the forecaster, with H as a member and a population-mixture prior;
- **AQ6** keeps the two-factor course and the learned timescales, feeding the regime model and Claude.

### 6.4 Strongest lines after round AQ
1. **AP1's trunk**, with AP2's reader (unchanged from CAP3).
2. **One answering model:** AQ6's slow course → AQ3's act-conditioned regimes with AQ2's exact "gone" → AQ2's index as the address acts' continuation, priced by AQ2's learned curvature on AP4's fatigue.
3. **One harm composite:** AQ4's members (H, P4, A6) with AQ5's BC and CP, AQ5's decision-weighted selector with a prior by experience, and AQ4's change hazard. G feeds the crediting under `hostile.binds`; g is joined with AQ6's c.
4. **AQ1's we-mode** as the play act's content.
5. **AP3's audit** on the joined mind, with C6's restated tests and one hashed partner library.
6. AP5's attention, still to be joined and priced (now with AQ2's machinery).
7. Carried: AO5's base, AM4's learned needs, AN3's common knowledge.

### 6.5 What rounds AR and AS (deepen) should do

**AR, the joins (in this order, retraining or bypassing the head once):**
1. **The answering hierarchy** of §2.1 in AP1's code. Gates:
   - the depressed man with a course (the trough must not read as "gone");
   - the stopper at fine bins (the burst and its length);
   - the rare answerer above and below the peak (Proposition M's restatement);
   - the protest farmer and the spell farmer.
2. **The harm composite** of §2.1. Gates:
   - the cycler against the tuned rule;
   - the con (trust falls, credit per the switch rows);
   - the repairer's forgiveness speed on fresh seeds;
   - the critical man (BC).
3. **AQ1's we-mode** in the play act, with q_B learned across her life and the settlement at the reveal. Report the farmer lever after both.
4. **One hashed partner library** for every standing test (C11), used by all designs from AR on.
5. **The switch table on the joined mind** from AP3's neutral row, with:
   - the three `detach` quantities (answers, forecast live share, her-directed affection) side by side;
   - `protest.valued` after the restitution reset is removed, at more than one dead zone;
   - `own.time` both ways for the ill man.
6. **Restate the tests** (C6): investment per unit of relief against the standard's price, and "her loss must not fall as his withholding rises", beside CAP2's tests and the standing test above the peak.

**AS, richness at the level of attention:**
1. **One attention budget:** AQ2's index machinery on AP5's keys, including AQ1's shared objects and AQ6's "his world" channel. This is the calm AP5 lacks.
2. **Joint attention at satiety:** glances at shared objects valued as information about the objects. That is the legal route to sated shared delight.
3. **Readouts to Claude:** the attended content of frustration, despair, trust, hope, "low" vs "turning from me" and "ours", as changes in what is foregrounded (Principle 4).
4. **Re-engagement:** joint openings valued through the regime model after a we-partner falls silent (Warneken).
5. **Trajectory classes for hope** (Bonanno), and relational value as harm × affection (C9).

### 6.6 Seed ideas for the next new-directions round (AT)

I checked the mechanism folder for each. None below has been used as a mechanism; most appear only in passing or as seeds that were not taken.
1. **Mixture cure models** (survival analysis with a cured fraction; Farewell; Kuk and Chen). "Gone for good" vs "will return" as a learned cure fraction with a latency distribution. It fixes AQ2's residual vigil (q_on cannot be rejected), gives AQ6's hope a principled decay, and is the natural form of a person-level return prior.
2. **Marginal value theorem and patch leaving** (Charnov; Stephens and Krebs). When to step back to her own world as patch leaving with travel costs. It makes `letgo.operator`'s two settings two environments, and gives "away" a derived duration instead of AQ4's 30 steps and AP1's distance block.
3. **Mood as momentum** (Eldar, Rutledge, Dolan and Niv). *Her* slow mood as an integrator of her own prediction errors that biases her forecasts. It is the "her side" of slow time that AQ6 left as an inherited debt, and it gives her temperament a learned timescale.
4. **Rupture and repair in therapy** (Safran and Muran; Tronick's mismatch–repair). Her own ruptures and reconciliation as a joint act, the two items not expressible for three rounds, with repair measured as a change in the joint state, not in his face.
5. **Joint commitment** (Gilbert; Hamann, Warneken and Tomasello 2012). Keeping on until he is also done, and the felt "you owe me" of a broken joint project. It is AQ1's missing re-engagement with its own theory.
6. **Bayesian persuasion and information design** (Kamenica and Gentzkow) as the formal theory of what a strategic partner can do to her beliefs. It is the audit's adversary made exact: which signal structures (withholding, intermittency, remorse displays) can move her acts at all, given her learning.
7. **Carried from CAP3, not taken in AQ:** costly signalling for apology (Zahavi, Spence); rational inattention (Sims) as the information-cost form of the attention budget.

**Genuinely new operator question: none.** Two sharpenings, to be placed beside existing switches, not asked:
- **`detach`:** the quantity the release reads decides who is released. His answer rate (AP3's form) releases a depressed man in his trough (4.8 → 0.3 need-driven per 100, AQ6). His her-directed affection (AQ6's reading) keeps him and releases only the man who turns away. The recorded wording ("no longer answers") points to the first; the figures for both should sit beside the switch.
- **`protest.valued`:** as built in round AQ, its "on" side cannot be seen, because his restitution display resets the frustration that bounds it **[caq3]**. The search should remove that reset before reporting the switch again.
