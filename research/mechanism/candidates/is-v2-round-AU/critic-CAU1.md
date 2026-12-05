# Critic CAU1, round AU: mathematics, ML and the M1 budget; novelty and richness at the level of attention, whole-system coherence, the Principles and the affective angle

I am critic CAU1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read the round-AU 00-brief.md; AU1-harm-learning.md and AU2-one-objective.md; the summary at the top of report.md and Report 68; critic-CAT1.md, whose form and tests I follow; and problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02, the attention-level richness bar and both 2026-12-03 decisions.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cau1/. I copied each designer's code before changing anything: au1c/ from AU1 and au2c/ from AU2. Both library copies hash to 03a23c1c… (AS3's v2), and AU1's mind to 18bcd46a…, as AU1 hashed it. Paths were re-pointed to the copies.
- Every change I made is marked `[cau1]`:
  - au1c/sim_cau1.py is AU1's sim_au1.py with six hook lines;
  - au1c/cau1hook.py holds the oracle variants and the joined operator;
  - au2c/au2_mind.py has one added line (a fixed-γ arm).
- I only read the designers' folders. I ran numpy only, with two worker processes per block, downloaded nothing, used no real data, and wrote nothing in the repository except this file.
- **Hashes before results.** prereg.txt 1d0a6556…, cau1hook.py c1f3f0af…, sim_cau1.py faed692a…, runx.py 5c6f3d0b…, au2_mind.py [cau1] 792f2293… (07:10:33Z); runx2.py hashed before its launch. Outputs: X12.pkl cce7bba6…, x34.pkl b28d57e8….
- **Seeds:** library v2 10420–10424 (AU1 code) and 10430–10439 (AU2 code). Nobody has run them before (AU1 10400–10411, AU2 10380–10385, AT1 10340–10351, AT2 10300–10315).

| # | Script [cau1] | Question | Size |
|---|---|---|---|
| X1 | runx.py X1 (AU1's code at T 0.03, as hashed) | **Is AU1's L − B "model-versus-clock cost that no learning of laws can remove"?** Arms: design, L, **LLEN** (L given his true phase lengths), **LCLK** (LLEN plus one near-clock member with per-regime stage counts, which the evidence may pick or not), and B | 100 lives (harmres h ∈ {0, 1}, 10 worlds) |
| X2 | runx.py X2 | **The join:** AU1's mind under AU2's operator and AU2's fitted setting: T 0.0003, k 0.25, and KL to her habit at the root, in the table and in the tree. Design, L and B all run under it. Also the cycler at both settings against the rule | 60 + 30 lives |
| X3 | runx2.py (AU2's code) | **Is AU2's fit at the grid's edge an artefact?** Six (T, k) cells on 8 fresh fit lives, in 2 replicate sets with AU2's structure; plus a reanalysis of AU2's own fit.pkl | 48 lives |
| X4 | runx2.py | **Is AU2's commitment failure the join's, or the fit's?** FIT (0.0003, k 0.25); G988 (γ 0.988, β = b̂); G988B (γ 0.988, β 0.2); busyreal against parallel | 48 lives, 8 worlds |

**Reproductions.**
- AU1: seed 10400, poor, harmres h = 1, design, loss 0.1901733309389868, identical to T_core.pkl.
- AU2: busyreal 10380, poor, at its fitted setting: loss 0.11112392693758011 and sated keep-on 0.4167, identical to test.pkl.

**Counting rule** (operator, 2026-12-02).
- Each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check.
- I give **rules / own hand-set values / failed checks** per design.
- A failed check is either the designer's own or one I found. A designer's failure that my re-run clears is not counted.
- These are listed as forms and not counted as rules: innate body physics, test parameters, and forms Principle 6 requires.
- Nothing is averaged across designs.

---

## The findings first

1. **AU1's claim is half right. L − B is real and is not a law-learning debt, but most of it can be learned away. It is mostly his rhythm not yet learned, plus a member set fixed by hand [cau1 X1].**
   - Slopes per unit h (h = 1 − h = 0), 10 fresh worlds, T 0.03, soothing on; mean [one-sided 95 % t interval]:

     | split | slope | level at h = 0 | share of L − B |
     |---|---|---|---|
     | policy proper, design − L | +0.010 [−0.006, +0.026] (6/10) | +0.006 | — |
     | **law information, L − B** | **+0.032 [+0.023, +0.042] (10/10)** | +0.023 | 100 % |
     | L − LLEN: learning his phase lengths | **+0.019 [+0.011, +0.027] (9/10)** | +0.012 | **58 %** |
     | LLEN − LCLK: the member set (Erlang shape) | +0.007 [+0.001, +0.013] (7/10) | +0.006 | 21 % |
     | LCLK − B: residual (fixed share, gone state, MAP, mixing) | +0.0065 [+0.002, +0.011] (9/10) | +0.006 | 20 % |
     | design − B (AT1's "policy part") | +0.043 [+0.029, +0.056] (10/10) | +0.029 | — |

   - **The near-clock member is learned, not imposed.** It enters with prior weight 0.2. By the end of the life the evidence gives it 0.96 (minimum 0.81).
     - It can only be built with per-regime stage counts. AU1's members have nw = nh = n and a 0.95 cap on each stage's advance. For his 70-step harsh phase that caps n at 66, so no member AU1 can build is a clock. The 48-stage member is already close to that cap.
     - The member set is AU1's own hand-set value (§10: "{0, 1, 12, 48}; could be learned by BMA over n"). The residual it costs is the debt of that value, not a fixed cost of representation.
   - **Learning his phase lengths is the largest part, and it is learning.** AU1's own learning curves show the gap from L to B narrowing to 0.010–0.020 by the last quarter. A sharper pre-life prior over lengths, or a longer life, shrinks it.
   - **So AU1's sentence "that half no learning of laws can remove" is true only of the word "laws".** About 80 % of L − B is learnable: his rhythm's lengths, and a member set the evidence would pick if it were offered. About 0.0065, which is under ε, is what the model class costs once both are given.
     - Counted: one failed check for the overstated reading. AU1's measurement, and its three-way split, are right.
   - **Policy proper reproduces in sign, smaller:** +0.010 on my 10 worlds against AU1's +0.026 on 24, inconclusive. AU1's fail stands on its larger sample.
2. **The join helps her with harm but locks a harmless habit in [cau1 X2].**
   - AU1's mind at AU2's fitted setting (T 0.0003, k 0.25, KL to her habit), 10 worlds:

     | | at T 0.03 (AU1 as hashed) | at AU2's join |
     |---|---|---|
     | policy proper slope (design − L) | +0.010 [−0.006, +0.026] | **−0.002 [−0.017, +0.014]** (3/10): inconclusive, mean at 0 |
     | design − B slope | +0.043 | **+0.027** |
     | L − B slope | +0.032 | +0.028 |
     | her loss at h = 1, joined − hashed | — | **−0.014 [−0.025, −0.003] (2/10 higher)** |
     | **guard in his harmless harsh phase (h = 0)** | 0.47 (L 0.21, B 0.23) | **0.95 (every world 0.90–0.98); L 0.00, B 0.00** |
     | her loss at h = 0, joined − hashed | — | +0.003 [−0.001, +0.006] |
     | addresses per 100 harsh steps, h = 0 | 5.1 (B 2.6) | 4.4 (B 3.0) |

   - **The harm gap's policy part goes to about zero at the joined setting.** The law-information part does not move (0.028), as finding 1 predicts: that part is about learning his rhythm, not about how she chooses.
   - **AU2's guard lock-in reproduces in AU1's mind, and more strongly.** At T 0.0003 guard and quiet tie in his unresponsive phase. Her habit breaks the tie toward whatever she did before, and she guards a harmless man 95 % of the time in that phase. L and B, with different early histories, settle at 0. It costs little in loss, but it is the wrong feeling: watchfulness with no cause, kept because it is usual.
   - **The joined discount is not one number.** k 0.25 gives γ 0.956 in AU1's body world and 0.971–0.978 in AU2's. AU2's body has a slower mode (k = 1 reaches the 0.995 clip), so the multiple k does not carry across the two toys. The joint fit should fit γ itself, on one world.
   - **The cycler.** AU1's poor-world failure (+0.109 against the rule) does not recur on my 5 fresh seeds. There the design beats the rule even at T 0.03: −0.065 [−0.110, −0.020], 0/5. At the join it does better still (−0.094, 0/5; bids in his warm phase 18 per 100 against the rule's 47). AU1's failure is not cleared, since its sample is larger, but the join moves it the way AU1 predicted.
3. **AU2's fitted corner is an artefact of a tempered score on four lives. On fresh lives, the fitted cell is the worst of six [cau1 X3; reanalysis of AU2's fit.pkl].**
   - **Reanalysis.**
     - AU2's 0.90 posterior is −Σ (life's mean loss)/b̂, with b̂ ≈ 0.016. A loss difference of 0.01 summed over 4 lives becomes 0.6 nats, so small differences turn into a sharp posterior.
     - The paired difference from the fitted cell to the next cell is 0.013 ± 0.010 (SE, n = 4).
     - **Drop the one silent life, and the MAP moves to (0.001, k 1) with 0.74.** The k edge is decided by one life: the silent man's loss is 0.34 at k 0.25 and 0.38–0.47 at k 1.
   - **Fresh lives (8, two replicate sets).** Loss, cell − fitted cell:

     | cell (T, k) | − (0.0003, 0.25) | MAP, set 1 / set 2 |
     |---|---|---|
     | (0.0001, 0.1) | −0.013 ± 0.007 (2/8 worse) | — / 0.37 |
     | (0.0001, 0.25) | −0.010 ± 0.006 (1/8) | — |
     | (0.0003, 0.1) | −0.009 ± 0.010 | — |
     | **(0.001, 1)** | **−0.026 ± 0.016 (2/8)** | 0.12 / **0.50** |
     | (0.03, 1) | −0.025 ± 0.021 (5/8) | **0.88** / 0.03 |

   - **The MAP moves between replicate sets: to (0.03, 1) in one and (0.001, 1) in the other.** Pooled, (0.001, 1) holds 0.70. In both sets AU2's fitted corner has the highest loss.
   - **So with this score and this many lives, the (T, γ) posterior is not identified.** Past the old edge the loss does not keep falling as T goes down (0.0001 ties 0.0003). "She is best served nearly greedy" and "she prefers the shorter horizon" are not supported. Both are counted as one failed check beside AU2's own two edge checks.
   - **The score is also not the one objective.** The fit scores her loss in nats, with no −ΔI term and no T·KL term. That makes a lower T look free.
4. **AU2's commitment failure is mostly the fit's. At γ 0.988 commitment returns in the means, and the information weight carries the rest [cau1 X4].**
   - busyreal − parallel, 8 fresh worlds, T 0.0003, habit default; mean ± SE, 90 % CI:

     | arm | B5 keep-on (≥ +0.05) | B5s sated (≥ +0.03) | finished / broken | I_made (nats) | loss (real) − FIT |
     |---|---|---|---|---|---|
     | FIT (k 0.25, γ 0.976, β = b̂) | −0.089 ± 0.062 | −0.062 ± 0.083 | 6.6 / 3.8 | 0.19 | — |
     | G988 (γ 0.988, β = b̂) | +0.016 ± 0.035 (5/8) | +0.017 ± 0.034 | 19.8 / 12.0 | 0.37 | **−0.016 ± 0.010** |
     | G988B (γ 0.988, β 0.2) | **+0.079 ± 0.055 (6/8)**, CI [−0.03, +0.18] | +0.030 ± 0.082 | **26.9 / 5.0** | 0.35 | −0.011 ± 0.012 |

   - **AU2's K1 arm is not CAT1's setting.** k = 1 hits the 0.995 clip in AU2's world, so "CAT1's γ 0.988 pass does not carry over" was tested at 0.995. That headline is drawn from a different setting (one failed check).
   - At γ 0.988 the learned I_made doubles (0.19 → 0.37), as CAT1 found (0.31–0.33), and her loss with the real man is *lower* than at the fitted corner.
   - With β 0.2 the keep-on contrast passes in its mean, she finishes 5× what she breaks, and she returns to made things (share 0.053 against 0.000). Each CI includes 0, so nothing passes on 8 worlds.
   - **The decisive term is the exchange rate between information and need,** as AU2's own arms suggested (BETA02 +0.10). At b̂ the made thing is worth 12× less, and returns die.
5. **The learned precision answers the wrong question.**
   - b̂ is the noise of her interoceptive reading of need. The exchange rate between need and what she learns is a preference precision: how much need matters to her. Identifying the two makes her curiosity depend on her sensor noise, so a woman who feels her need more sharply becomes less curious. That is not a principle, and it is the opposite of what Principle 10 needs.
   - It is a form standing in for learning the rate, so I count it as a hand-set value.
   - *Repair (learned):* fit the information weight as a third coordinate of the same pre-life posterior as T and γ, with between-life variance as the likelihood (finding 3). Per-term precisions, as AU2 proposes, are a second step.
6. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AU1. Harm learning in the one table

### Strongest form
- **She judges what happened by what she later understands.** Fixed-lag smoothing commits each observation 30 steps late, credited to the regime it fell in, not to the one she believed in. The EM over thinned observations counts a harm that did not reach her, because she was guarded or out, as something he did. Her shield and her shelter are then scored by how much of what he did got through.
- **What it closes, on AU1's 24 worlds:**
  - Bidding into his unresponsive phase: 15.3 → 5.7 per 100, design − B −0.44. The cause was correctly found: filtered credit at his phase edges, not the QMDP leaf, not T.
  - Harm per bid is no longer biased (0.140 against 0.15).
  - Soothing is learned (ŝ 0.298), with no loss penalty in the switch rows.
  - Poor-world over-leaving is gone (0.34 → 0.16).
  - The protest farmer passes.
  - The con alarm passes with 0/80 false alarms.
- **It built CAT1's L oracle and ran the three-way split.** That showed the old "policy part" was two things. My X1 splits the second half again: it is mostly the rhythm, still being learned.
- **At AU2's joined setting, its policy-proper gap goes to about zero (X2).** AU1 is then the half of the joined planner that is closest to done.

### Objections, each with a repair
- **O1. "Half the gap cannot be learned away" is overstated (finding 1).** 58 % of L − B is learning his phase lengths, and 21 % is a member set the evidence picks once offered. One failed check.
  - *Repair (learned):*
    - members with per-regime stage counts, a duration pmf on the grid's support, with the member set chosen by evidence (BMA over n_w, n_h);
    - a hierarchical pre-life prior over his phase lengths (lengths are drawn from a population, so a newly met man's lengths are partly known);
    - report L − LCLK, not L − B, as the model-class cost.
- **O2. The symmetric stage count with the 0.95 cap is a hidden hand-set structure.** No member can be clock-like for a phase shorter than its stage count. Counted as an own value.
  - *Repair:* as O1; the stage count per regime is learned.
- **O3. Guard exposure is not identified (0.44 against 0.28), and the cure is information value.**
  - Only the product of his emission and her exposure is seen on guard steps, and the QMDP leaf cannot value an open step that would split them. AU1 says this itself. With the true exposures in planning, the dev slope halves.
  - *Repair (learned):* a belief-compressed leaf, with his stage marginal and the exposure posterior's spread as coordinates. Or, cheaper, a pre-life prior over exposure that carries its between-world variance (AU1's E2 mixture does this for strength, not for the mean).
- **O4. The repairer is never forgiven, and the depressed man is read as gone in 4/16 worlds.**
  - The sharper rhythm that wins at harmres keeps expecting harm from a man who stopped. The geometric member's gone state explains a deep trough better than a long low regime does.
  - *Repair (learned):* the lapse member ("one slip", "he has stopped") as a regime-switch on the member itself, and AR1's two-layer slow latent that shifts every regime's emissions (AU1 names it).
- **O5. Planning on the MAP grid point, with κ_p unidentified.**
  - She plans with κ_p = 8 in most harmres worlds, and never tries protest at the spell farmer, so κ_p is never learned.
  - *Repair (learned):* plan on the posterior mixture over κ_p (two tables, weights from the posterior). Value protest's information in the leaf (as O3), so an untried act that could end his lapse is worth a try.
- **O6. Learned against fixed was run only on dev seeds** (AU1's own count). It stands.

### Novelty
- **New at the level of attention: credit in hindsight.** "I did not feel it, but he did it." "That warmth was his returning self, not his mood's." Her record of him is rewritten once the boundary is known, as a person reappraises yesterday.
- Borrowed: fixed-lag smoothing and EM over censored observations (HMM practice), empirical Bayes. The whole, inside one value table over his rhythm and her body, is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can now hold:**
  - "he was already himself again when he answered";
  - "my guard kept something out";
  - "his comfort eases what he did";
  - "his moods keep a clock" (and, with per-regime stages, could hold "his bad hours are exactly as long as always").
- **She cannot yet hold:**
  - "he has stopped" or "it was one slip" (repairer);
  - "this low spell will pass" without "he is gone" (depressed man, 4/16);
  - "if I protest, he comes back" (never tried);
  - "my guard keeps out more than I think" (identification);
  - "out there I am safer than I think" in rich worlds.
- **At the join she gains** "I need not answer every harsh hour with my body" (the policy-proper gap near 0), **and loses** "he is harmless now, I can lower my guard": she guards 95 % of his unresponsive hours out of habit.
- **Principle 6 holds.** Every pull fades at d ≤ θ̂, and smoothing and EM change only her beliefs.
- **Principle 10 holds** inside one objective.
- **Principle 3** is AP2's and is not joined.

### Cost (last)
- About 12 ms a decision (15 s a life).
- About 12 MB per partner, almost all of it the dense interpolation matrix. A sparse form brings it under 1 MB.
- A clock member with per-regime stages (S ≈ 190) took about 20 s a life in my runs, still far inside the M1 at 5 Hz.

---

## AU2. One objective: KL to her habit, (T, γ) fitted together, the loss in nats, options on AT1's code

### Strongest form
- **One value form that is a non-expansion, with a learned default.** V = −T log Σ π₀ exp(−Q/T). The observation that AT1's softmin is already mellowmax is correct and useful: CAT1's surcharge was the *uniform* default, not the operator. Against her own habit a committed step costs −T log π₀(keep | keep), so at T 0.03 hopping falls from 0.36 to 0.10 switches per step, with loss tied.
- **J21 closed by construction.** Hurt is carried along the option under her learned hurt law, and the option ends in AT1's own V(s, d, L, f) at its L. H1 passes by 0.74.
- **β_I removed** as a constant.
- **The (T, γ) fit exists as a procedure,** and it is reported with its edges.
- **Under my X4, at γ 0.988 with an information weight of 0.2, AU2's options on AT1's code show:** commitment in the means (+0.079); finishing 5× more than breaking; returns alive. This is the first time the options run on the real table with harm inside.

### Objections, each with a repair
- **O1. The fit's corner is an artefact (finding 3).** It is not reproduced on fresh lives, where the fitted corner is worst of six. The MAP moves between replicate sets, and one silent life decides k.
  - Counted: the two edge checks (AU2's) plus one of mine, for a posterior that is not identified and is reported with 0.90 mass.
  - *Repair (learned):*
    - a hierarchical likelihood: each life's loss is Normal around the cell's mean, with between-life variance estimated from the lives;
    - at least 16 pre-life lives, all kinds;
    - γ itself on a grid (not k·τ̂), and T down to 10⁻⁴;
    - score in the one objective (loss in nats − information + KL).
- **O2. "CAT1's γ 0.988 pass does not carry over" was tested at 0.995** (the clip), not 0.988 (finding 4). One failed check.
  - *Repair:* rerun B5, B5s and TWIN at γ 0.988 on 12+ worlds. My 8 point to commitment returning with β 0.2, not with b̂.
- **O3. The exchange rate is fixed by an identification, not learned (finding 5).** Counted as an own value.
  - *Repair (learned):* the information weight fitted in the same posterior as T and γ. Per-term precisions second.
- **O4. The habit default turns value-free ties into habits: guard 0.55 here, 0.95 in AU1's mind (X2).** J12's caveat applies, and on loss the default only ties.
  - *Repair (learned):*
    - condition π₀ on her body coordinates (d sated or not, L) or on his belief, so a tie in one state does not set a habit for another;
    - or a hierarchical default (act kind, then act);
    - test it against uniform on loss and on guard at h = 0.
- **O5. Returns and looks are dead at b̂,** so E4 and E5 pass by indifference. Their trusts never learn (u₁ 0/12). Counted by AU2.
  - *Repair:* as O3. At β 0.2 returns come back (0.053).
- **O6. The three-way regret is incomplete** (no B or S on the joined code). Counted by AU2.
  - *Repair:* AU1's oracles exist on AT1's code; run them at the joined setting, as my X2 did for AU1's mind.
- **O7. Harm over-generalises to his warm phase** (keep-on −0.48 there). This is AU1's gap, through AT1's ridge-20 soothing (ŝ 0.03).
  - *Repair:* AU1's learning (ŝ 0.298, harm per bid unbiased). Its call interface is unchanged.

### Novelty
- **New at the level of attention: departing from what she usually does has a price in the same currency as need, hurt and what she learns.** Persistence is the shape of her own past, not a rule or an information bonus.
- Borrowed: KL-control and control as inference with a learned default (Todorov; Rubin, Shamir and Tishby), mellowmax (Asadi and Littman), habit as default (Miller, Shenhav and Ludvig), options. All are cited from memory, as AU2 says.
- The join of a habit default, options on a body-coordinate table, and hurt along the option is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "I was in the middle of this, and turning away is unusual for me";
  - "making this with him now will hurt, and the hurt will last";
  - "he's gone" (P(gone) 0.92 at the silent man).
- **At γ 0.988 and β 0.2 (X4, in the means):** "I'll finish this with you", distinct from contact, without L27.
- **She cannot hold:**
  - "I go back to what we made because it still surprises me" (dead at b̂);
  - "his warm days are still good" (warm-phase keep-on collapses);
  - delight in his delight as such;
  - "I stay because you count on me" (L27 only, unbounded);
  - protest at his breaking off.
- **At T 0.0003 she is a near-deterministic planner.** The softmax no longer holds hesitation or ambivalence between near-equal acts; the habit holds them. That is a loss of expressible state: "I'm torn" becomes "I do what I did".
- **Principle 6 holds.** π₀ counts only her acts, and E2 is on the safe side.
- **Principle 10** is now strained the other way: information is too cheap (finding 5).

### Cost (last)
- About 10–25 ms a decision (11–25 s a life), and a 13 × 13 habit table. Far inside the M1.

---

## Joins after round AU (J1–J21 re-scored where touched)

| Join | After round AU | Evidence | Repair |
|---|---|---|---|
| J3/J15 harm in the one chain | **closed further (AU1):** harm per bid unbiased; 48-stage member wins | AU1 §2 | per-regime stages (O1) |
| J4 soothing | **closed in value (AU1)**; AU2 still on AT1's ridge (ŝ 0.03) | AU1 §3; AU2 §2.5 | AU1's EB prior into the joined code |
| J5 leaving | poor over-leaving closed; rich under-leaving open | AU1 §5.4 | O3 |
| J6/J20 act-conditioned transitions | **in form (AU1), empty in value:** κ_p never learned | AU1 §5.7 | posterior planning; protest's information valued |
| J7 the harm test | **three-way split built (AU1), and split again:** L − B is 58 % phase-length learning, 21 % member set, 20 % residual | X1 | report L − LCLK |
| J8 the depressed man | **regressed further** (gone in 4/16) | AU1 §5.6 | AR1's two-layer slow latent |
| J11 forgiveness | **open, worse** (never at the pre-life bar) | AU1 §5.2 | a lapse member |
| J12 stickiness | **hopping halted by the habit default (AU2); ties become habits** (guard 0.55–0.95) | AU2 §6.5; X2 | state-conditioned or hierarchical default |
| J14 information in the loss | **in nats, at the wrong precision** | finding 5 | weight in the joint posterior |
| J16 options in the planner | **built on AT1's code (AU2)** | AU2 §2.4 | on AU1's code next |
| J17/J19 temperature, discount, value form | **value form chosen (KL to habit; a non-expansion); (T, γ) not identified** (fitted corner worst on fresh lives) | findings 3, 4 | hierarchical score, γ directly, ≥ 16 lives |
| J21 harm inside an option | **closed by construction (AU2)** | H1 | — |
| **J22** (new) | **the two toys' bodies differ:** k 0.25 is γ 0.956 in AU1's world and 0.97–0.98 in AU2's | X2 | one world, γ fitted directly |
| **J23** (new) | **the habit default at near-greedy T locks in guard** in AU1's mind (0.95 at h = 0; L and B 0) | X2 | AU2 O4 |

**Do AU1 and AU2 make one coherent planner?** Nearly, in interface. AU1 exports Tmat(g, protest), thinned harm and its hurt law. AU2 needs only the operator to be a parameter of solve_vi2 and tree2, which my X2 shows is a ten-line change. Joined, harm policy proper goes to about 0. What is not yet one is the setting: (T, γ, information weight) is not identified by the current fit, and at its fitted corner the habit turns ties into watchfulness.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Learning curves | Baselines on the design's loss | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AU1 | yes (world 771de687…, prereg e67b5f31…, code 18bcd46a…) | yes, 10400–10411 | yes | yes (quarters) | the tuned rule, AT1, and the S, B and L oracles | yes | yes | 5 in development (two changes at once in dev2, d3); none after the test hash |
| AU2 | yes (world 489999ff…, margins 58093fde…, code e1a50ad4…) | yes, 10380–10385 | yes | yes (busyreal) | the tuned rule (carried, not retuned), UNIF, T03, K1, BETA02, NOINFO, LAW | yes | yes, **but the fitted setting does not reproduce (finding 3)** | 4 in development; 1 after the fit (K1 added after the edge MAP) |

**My own post-hoc list (CAU1).**
- (1) The smoke test ran four lives, three of them on test seed 10420 (LCLK, design_J and B_J at h = 1, poor), after prereg.txt was written and before it was hashed. prereg.txt was not edited.
- (2) The AU2 reproduction life was not in the prereg.
- (3) The X4 analysis, and AU2's fit.pkl reanalysis (drop-one-life), were written after the results.
- (4) In X2 the oracle B runs under the same habit operator, as preregistered. Its γ uses k 0.25 of its true body.
- (5) LCLK's prior weight of 0.2 is my hand choice for the test.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`** (AU1, harmres h = 1, 8 seeds; ledger removed minus neutral).
  - Loss: −0.003 / −0.002 with soothing on (poor / rich), −0.012 / −0.006 with soothing off. Every CI includes 0.
  - **The clause on need his harm caused:** in the neutral row it buys 1.95–2.28 addresses per 100. With the switch on, 0.60–0.94 remain.
  - Unlike AT1, her need-driven reach does not rise to replace it.
  - With soothing learned (ŝ 0.298), CAT1's worry that comfort makes staying cheaper does not show as a switch effect.
  - Raw reach does not rise with his harm while policy-proper regret does, under both scopes.
- **L27** (AU2, 4 worlds, at its fitted corner; on − off):
  - keep-on +0.29;
  - finished +36 per life;
  - loss +0.006;
  - need-driven address +21 per 100. L27 still has no satiation of its own.
  - New context [cau1 X4]: at γ 0.988 with β 0.2, commitment to him appears in the means without L27 (+0.079, CI includes 0). At the fitted corner it does not. So whether L27 is the only route depends on the unidentified setting, not on the switch.
- **`letgo.operator`:** held neutral in both designs.
- **`bond.any`, `detach`, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`:** not run on either mind this round; no new forms. None is decided here.

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AU1 | the QMDP leaf | rule (AT1's) | belief-compressed leaf with the exposure posterior's spread and his stage marginal (O3) |
| AU1 | member stage counts {0, 1, 12, 48} | own | BMA over (n_w, n_h); a duration pmf on the grid's support |
| AU1 | **nw = nh = n with the 0.95 advance cap** | own [cau1] | per-regime stage counts, learned as above |
| AU1 | phase grid (20 % geometric; warm 40–1,065, harsh 20–530) | own | support from the pre-life; a hierarchical length prior |
| AU1 | κ_p grid {1, 8} | own | a wider grid; plan on its posterior, not its MAP |
| AU1 | smoothing lag 30 | own | set by the posterior spread at his phase boundary, or a full smoother at each refresh |
| AU1 | exposure strength grid [2, 200] | own | the range from the pre-life's hyperposterior |
| AU1 | innate prior before the pre-life | own | removed by EB except κ_p |
| AU1 | inherited (fixed-share rates, gone hazard, T 0.03, tree depth, refresh, γ clip) | inherited | T and γ by the joint fit; fixed share by evidence over α (already a mixture) |
| AU2 | the QMDP leaf | rule (inherited) | as AU1 |
| AU2 | b̂ prior, habit Dirichlet 1, one outcome per life, option cap 200 | own (4) | EB from the pre-life; a hierarchical likelihood; the cap by its own criterion |
| AU2 | AT2's ten (NU_W, Dirichlet 0.5, revert prior, q̄ window and two-point ends, delight and gaze trust priors and the gaze trust's single feature, return-gap priors, retrieval slots, return window, body regression priors) | own (10) | as AT2 §11: EB from the pre-life; the exact progress chain |
| AU2 | **precision = felt-need noise as the information exchange rate** | own [cau1] | the weight in the joint posterior (finding 5) |
| AU2 | **the (T, k) grid: two k values, γ as a multiple of τ̂** | own [cau1] (AU2 listed it, not counted) | γ on its own grid, wider in T, hierarchical score |
| AU2 | γ clip 0.995 | inherited | the posterior over γ, without a clip |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AU1 | 1 (the QMDP leaf, AT1's) | **8** (AU1's 7 + the symmetric, capped stage count) | **13** (AU1's 12 + "half cannot be learned away", overstated) | no | L − B is 58 % his phase lengths not yet learned, 21 % a member set the evidence would choose (a near-clock member wins at 0.96), and 20 % residual under ε. At AU2's join its policy-proper slope goes to −0.002, while habit makes her guard a harmless man 95 % of his unresponsive hours. |
| AU2 | 1 (inherited, none new) | **16** (AU2's 14 + the precision identified with felt-need noise + the (T, k) grid) | **16** (AU2's 13 + a posterior that is not identified, reported at 0.90 + the K1 headline tested at the clip 0.995, not 0.988 + the fit score is not the one objective) | no | On 8 fresh lives AU2's fitted corner (T 0.0003, k 0.25) is the worst of six cells. The MAP moves between replicate sets, and one silent life decides k. At γ 0.988 commitment returns in the means, carried by the information weight. |

**Fatal: 0.**

---

## Picks

- **Most original: AU1.** Credit in hindsight: what she holds about him is what she later understands, and a harm that did not reach her still counts as his. It found the cause of the vigil inside a cycle (filtered credit at his phase edges) and closed it without touching the planner.
- **Boldest: AU2.** It replaced the value operator, the information weight and the fit of T and γ in one move, built the options on the real table with harm inside, and reported that commitment fails at its own fitted setting. My re-runs show that the failure belongs to the fit, not to the design.

---

## Strongest line for round AV (deepen only; 2 designers, 1 critic)

The strongest line is unchanged and is now nearly one code: **AT1's one table, with AU1's harm learning and AU2's options and operator inside it**, on AP1's trunk with AP2's otherness reader. Library v2, the three-way regret (with L − LCLK beside L − B) and the oracles stay as standing tests.

**Slot AV1: one setting for the joined code (AU2 deepened onto AU1's mind).**
- **Build:** AU2's options, habit default and nats on AU1's mind_au1 (not AT1's). solve_vi2 and tree2 take the operator as a parameter. Use one world: AU1's body, with AU2's made things.
- **Fit:** (T, γ, w_I) as one posterior, where w_I is the information weight.
  - Use a hierarchical likelihood, with between-life variance estimated.
  - Use at least 16 pre-life lives of all kinds.
  - Put γ on its own grid (0.95–0.995). T runs 10⁻⁴–0.03 and w_I 0.01–0.5.
  - Score in the one objective, with the hinge-loss score beside it.
  - Report whether the MAP is stable across two replicate sets.
- **Repair the habit's tie lock-in by learning:** π₀ conditioned on her sated/needy state and on L, or hierarchical (act kind, then act). Report guard at h = 0 against uniform.
- **Gates at the fitted setting:**
  - B5, B5s, TWIN and E2 (now where commitment is valued);
  - E4 and E5 with returns alive;
  - B6;
  - H1, plus warm-phase keep-on with AU1's soothing;
  - the harm three-way split, with oracles under the same operator;
  - the cycler.
- **Report:** L27 both ways at that setting.

**Slot AV2: his rhythm learned, not fixed (AU1 deepened).**
- **Model of him:**
  - members with per-regime stage counts and a duration pmf, selected by evidence;
  - a hierarchical pre-life prior over his phase lengths;
  - a lapse member ("one slip", "he has stopped");
  - AR1's two-layer slow latent, which shifts every regime's emissions.
- **Leaf:** a belief-compressed leaf (stage marginal, time since harm, exposure-posterior spread), so an open step in his harsh phase and an untried protest carry information value. κ_p is planned on its posterior, not its MAP.
- **Gates:**
  - L − LCLK ≤ ε and policy proper ≤ ε;
  - guard exposure within 0.05;
  - rich-world leaving toward L;
  - the repairer forgiven (median ≤ 100);
  - the depressed man in reach (P(gone) < 0.05 in 15/16);
  - the spell farmer (protest learned, κ_p moved);
  - learned against fixed on test seeds.

**Is a new-directions round needed?** No. Every failure has a repair inside the joined line.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Two context notes go beside existing switches; neither asks anything.
- **Beside L27:** whether commitment to him appears without L27 now depends on a setting the search has not yet identified: the discount and the information weight. It appears in the means at γ 0.988 with weight 0.2, and not at AU2's fitted corner. The question is unchanged.
- **Beside `hostile.binds`:** with his soothing learned (AU1), the switch's effect on her loss is small under both scopes (every CI includes 0), and the clause on need his harm caused buys about 2 addresses per 100 in the neutral row. The question is unchanged.

The exchange rate between information and need (finding 5) is not put to the operator. It can be learned from her own pre-life, and AV1 does so.
