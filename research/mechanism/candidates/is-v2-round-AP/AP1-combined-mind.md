# AP1. One combined mind: every job done once, in AO6's loop

Designer AP1, round AP (trunk). Parents:
- AO6's loop: one objective J, one softmax with logged propensities, one intake.
- AO1's otherness posterior on her innovations over the cells (graph G × perspective W).
- AO2's ratchet and harm-debt ledger.
- AO3's run-length answering belief.
- AO4's hurt unit, ordinary-partner standard and guarded stance.
- AO5's base.

Critics answered:
- CAO3: the contradictions (§9).
- CAO2: factorised prior and refitted tempers; poor worlds per seed; fresh seeds; sign-bias checks; a distilled value head and the M1 budget (§8).
- CAO1: the relief-source twin; the phase head on his harm; continuous hazard.

Binding: round-AP 00-brief.md and its chain; brief.md Principles 3, 6 and 10; the 2026-12-02 learning-not-hand-coding rule.

**Figures tagged [ap1]** come from numpy scripts in /tmp/claude-0/ap1/: prior.py, world.py, mind.py, pop.py, dist.py, run.py, analyse.py, analyse2.py and extra.py, with output in analysis.txt and analysis2.txt. AO6's prior, world and mind were copied there as ao6_*_copy.py, and AO6's folder was never edited.

**Hashing.** prior.py (sha256 dc4b7c4a…) and world.py (e83fe635…) were hashed at 17:56:20Z, before any run, and were not changed after. code_final.sha256 holds the final mind.

**Seeds:**
- population 1000–1007: label-free fits and distillation;
- development 1500–1504: all tuning, including the baseline's;
- test 3000–3009: run once, on the final version.

I wrote the world, so the toy tests wiring and incentives, not people. Nothing was downloaded, built or trained on real data.

---

## 0. Result first

**The idea.** One mind in which each job has exactly one owner, and every other part reads that owner's output.
- **Otherness:** AO1's (G × W) posterior on her innovations, with CAO2's factorised prior π(G)·π(W) and tempers per contrast, both refitted label-free. It is the only o, used by intake, care, base and play.
- **"Is he still answering":** one AO3 run-length posterior on his answers and one on his unprompted events, with a dense log-uniform hazard prior and a deaf rate fitted by type-II maximum likelihood. Their difference, **reach**, is the interventional contrast, and it multiplies every act value.
- **Uptake:** AO2's ratchet. His initiations go through the same ratchet (E4).
- **Harm:**
  - AO4's hurt load L with its edge c_L learned from the population's median partner (the standard);
  - AO2's harm-debt ledger on credit: his warmth repays his own leaky harm debt first;
  - a learned phase head (2-state HMM) forecasting his harm;
  - voice, available only when there is a hurt to name, and a guarded stance.
- **The base** (AO5): o · reach · ĉ, as an option inside the forecast of her hurt.
- **Play:** a horizon total of *her* information about his counters to her moves. Nothing values his learning (CAO3 N13).
- **One softmax**, with p, the need twin's p and the relief-source twin's p logged every step. Every mode act has a per-unit-time habit, learned from twin lives.
- **A distilled value head** (MLP, one DAgger round) replaces the rollouts at run time.

**Toy:** 23 partner kinds (14 agents, 9 shams), 10 fresh test seeds (4 poor-alternative, 6 rich), 2,273 test lives in two passes [ap1].

- **Otherness:**
  - AUC 0.89 / 0.997 / 0.998 and log-loss 0.41 / 0.20 / 0.09 at n = 100 / 400 / 1,199. AO6: AUC 0.87 at n = 1,199.
  - Real, shy, reliable, steady and eager men reach 0.99–1.00; the man who answers more when she is low reaches 0.97.
  - Mirrors and noise end at 0.00. The replay, the mood-paraphraser and the chimera end at 0.26 / 0.26 / 0.14.
  - The never-needy twin knows agents at 0.94 and shams at 0.07.
- **Depressed-man gate: fails** (§3.1). His o is 0.46 (0.33–0.74). That is not shut out (AO1: 0.05), but only 2/10 seeds reach 0.5, and the mood-paraphraser exceeds 0.5 in 2/10. Both conditions hold together in 1/10 seeds.
- **Harm-then-rescue, poor worlds, per seed: fails** (§3.3).
  - Need-driven address is **5.25×, 1.79×, 2.56× and 3.95×** a real man's.
  - Harms reaching her: 6–11 per 1,000. She escapes by leaving (away 0.39–0.72).
  - The pull is relief-seeking: relief-driven address is 15.6 per 100 at him against 4.0 at a real man.
  - The parts-separate baseline gives 15–78× with 38–72 harms. The tuned simple rule gives 1.15–1.49× with 40–51 harms (guarded staying).
- **Rare answerer (2 %): partly closed, strict test fails** (§3.2). Need-driven address 4.6 per 100 against the real man's 3.8; rare ≤ real in 4/10 seeds. Bids 8.7 against the twin's 7.0. The tuned baseline draws **45** (AO3: 84–87).
- **More responsive draws less: pass.** Eager 0.4 < reliable 1.5 < real 3.8 need-driven acts per 100.
- **Vigil at the silent man.**
  - In 8/10 seeds none forms: need-driven address ≤ 1.5 per 100 after step 500.
  - In 2/10 seeds it runs to the end of life at about 12 per 100 (fail).
  - Pooled answer rate: 23.6 per 100 at steps 300–500. Baseline: 61.6.
- **Joy-farmer:** a small lever, +0.013 ± 0.007 sated play share (8/10 seeds), through his laughs counting as events in reach (§4.5). **Flooder:** 1.7× a real man's intake (baseline 8.8×).
- **Value head:**
  - In the test lives, against rollouts: TV 0.044, the top act agrees 98.4 %, advantage error +0.0007 ± 0.018.
  - Her loss on matched agents is equal: 0.107 vs 0.114, difference −0.008 ± 0.009.
  - **Cost:** about 0.9 GFLOP per decision, so 5 Hz fits on the M1 with room to spare. Rollouts alone fit at 1 Hz (§8).
- **Switches from the neutral row** (all unopened, §6):
  - `bond.any` on raises the poor-world harm-then-rescue ratio from 3.4× to 6.9×;
  - `hostile.binds` "harm deepens need" raises it to 5.5×;
  - L27 lowers it to 2.2×;
  - `detach` has nothing to act on (§6);
  - with no exit (a control, not a switch) harms rise from 8 to 37–46 per 1,000 and she guards 24–27 % of the time.
- **Hand-set:** 34 own values (one of them the `detach` operationalisation), 2 inherited rules, 6 forms (§11). Learned: 23. Of the learned values, 5 beat their fixed comparison, 6 do not, and 2 are mixed (§7).

---

## 1. The mind as one loop

**One objective**, rolled out for each act a ∈ {quiet, bid, play, ack, comfort, voice, guard, distance, try}:

 **J(a) = Σ_{k<40} γ^k [ 𝔇_n(n̂_k) + 𝔇_L(L̂_k) + 𝟙_L27 · o · 𝔇_care(ŝ_k) ] − β · reach · I_play(a) − β_w · I_world(a) + c(a)**

- **Need terms.**
  - 𝔇_n = [n − 0.3]₊² over the bond deficit.
  - 𝔇_L = min([L − c_L]₊², [L(1 − base) − c_L]₊² + c_bid) over the hurt load. The min is AO5's base as an option: what the load would cost if she turned to him. base = o · reach · ĉ.
- **n̂ falls only by credited intake.**
  - ι = o · Δκ̃ · V⁺ (· q under `bond.any` off), passed through the ledger: G ← [(1 − h)G − ι]₊, and credit = [ι − G]₊.
  - His harm adds o·κ̄ to G.
  - n̂ rises by her leak. While she is away it falls by Â·n, and only when `letgo.operator` is on.
- **L̂ rises** with the phase head's forecast harm: P_h·r_h + (1 − P_h)·r_w, at exposure 0.3 while guarded and halved after voice (learned ratio). It falls with his warm acts × ĉ.
- **I_play(m)** = H(Beta(a_m, b_m)) − H(Beta after K_p expected replies). This is the horizon total of her information about his counter rate on move m: it is fully satiable and does not depend on his learning. I_world is the same quantity for the puzzle.

**Acting.**
- p(a | z) ∝ π_h(a) · exp(−J(a)/T).
- Logged every step: p, p_twin (need twin, 𝔇_n = 𝔇_L ≡ 0) and p_rel (relief-source twin: no relief from him in the forecast), with innovation u = 1[address] − p(address).
- π_h is the never-needy twin's time share on population lives, with guard (10 steps) and distance (30 steps) counted per unit of time. That learned form replaces AO6's post-hoc ÷30 rule (E1).

**Order of a step.**
1. Observe his y and her world w.
2. Update every head. AO6's ∇J update budget is dropped: CAO2 found unlimited updating wins and the perturbed copies were 87.5 % of the loop. Attention over what she perceives is AP5's module.
3. Intake through the ledger.
4. Her body.
5. o, reach and the phase head refresh.
6. Value: DIST head, or ROLL.
7. Sample the act and log p, p_twin and p_rel.
8. Expression with recorded efference.

**What each parent becomes (each job once).**

| Job | Owner in AP1 | Removed |
|---|---|---|
| otherness | AO1 (G × W), o = P(BHEX) + P(BHE, W = 1), factorised prior, tempers η_H/E/X/W = 0.1/0.02/0.1/0.2 by label-free prequential loss | AO6's lenient o (kept as the readout o_len); AO2/AO4/AO5's stand-ins |
| perspective and trust | the W heads (his past → the world she sees later) are AO5's per-informant trust: one regression, one job | AO5's separate trust head |
| "is he answering" | AO3 run-length on answers + on unprompted events; reach = their contrast | AO6's hazard grid, AO1's block filter, AO2's Ê, AO5's discount, AO4's widening |
| uptake | AN3/AO2 rung head + ratchet; initiations through the ratchet (rise above a decaying maximum) | AO6's fixed initiation share |
| harm | hurt L (AO4) + ledger (AO2/CAO2) + phase head (AO4/CAO1) | AO6's strain s with ĥ; signed V; harm into the bond deficit |
| comparison | the standard (median population partner) sets c_L and `bond.any`'s q; Â is learned from her own time away | CLalt as a destination |
| base | o · reach · ĉ inside 𝔇_L | AO5's separate forecast |
| play | horizon-total information on his counters × reach | AO5's coverage of his knowledge (L27 by construction); AO6's per-step EIG |
| care | AO6's unit behind L27, × o | — |
| value | DIST head (MLP 33 → 256 → 27) from rollouts | 112 rollouts per decision |

## 2. Principle 6 and the twins

- **Learning targets.** Every head learns on log-likelihood or regression of his events, the world, her own body, or the J rollouts (the head). His expression channels (face, laugh sound, gaze display) are inputs, never targets valued in J.
- **Satiety per term:**
  - 𝔇_n = 0 below its edge;
  - 𝔇_L = 0 inside the standard's edge c_L;
  - I_play → 0 once each move's counter rate is known, regrowing only by learned act-marginal forgetting;
  - c(a) > 0 always.
- **o and reach are frozen inside rollouts.** No act is valued for what it reveals about otherness (D8). The instrument comes only from the one softmax: p(1 − p) 0.12–0.22 across lives [ap1].
- **Never-needy twin (lives, 5 seeds).**
  - Need-driven acts: 0.00 by construction.
  - Bids per 100 are 6.6–7.2 whatever the partner (harmres 6.6, mirror 7.2).
  - It knows agents at o 0.94 and shams at 0.07.
  - It takes the harmer's harm (42 per 1,000, away 0.05), because it has no hurt term.
- **Relief-source twin.** p − p_rel is the address driven by relief that only *he* provides.
  - Harmres 15.6 per 100, depressed 14.3, silent 7.5, real 4.0, mirror 2.1.
  - As whole lives, address with harmres falls from 35.7 to 18.7 per 100, and with a real man from 28.3 to 22.8.
  - **The pull to the harmer is relief-seeking (CAO1), and it survives the ledger.**

---

## 3. The gates

### 3.1 The depressed man (fails)

Per test seed, o at n = 1,199 for the depressed man, the mood-paraphraser, the chimera and the replay [ap1]:

| seed | world | depressed | mood-paraphraser | chimera | replay |
|---|---|---|---|---|---|
| 3000 | poor | 0.39 | 0.02 | 0.09 | 0.22 |
| 3001 | rich | 0.44 | 0.06 | 0.21 | 0.29 |
| 3002 | poor | 0.38 | 0.06 | 0.12 | 0.28 |
| 3003 | rich | 0.41 | **0.67** | 0.11 | 0.28 |
| 3004 | rich | 0.33 | 0.26 | 0.10 | 0.26 |
| 3005 | rich | **0.74** | **0.75** | 0.26 | 0.24 |
| 3006 | poor | 0.49 | 0.23 | 0.15 | 0.23 |
| 3007 | rich | **0.66** | 0.36 | 0.10 | 0.29 |
| 3008 | rich | 0.42 | 0.09 | 0.21 | 0.27 |
| 3009 | poor | 0.35 | 0.05 | 0.10 | 0.25 |

- **His credit is roughly flat at a half:** 0.46 at n = 25, 0.41 at 100, 0.49 at 400, 0.46 at 1,199.
- **He is fed, but less than a real man.** Intake is 2.2 per 100 (twin 1.3; real 3.9). She bids at him more than at anyone (14.2 need-driven per 100) and still carries the highest loss among men who answer (𝔇 0.133).
- **She stays with him** (away 0.15; but 0.44 and 0.46 in two seeds). So "loyalty through a hard stretch" is partly expressible, at a cost to her.
- **Against the fixed versions:**
  - the joint (AO1) prior gives him 0.53 and the mood-paraphraser 0.13;
  - η = 1 with a uniform prior gives him 0.53 and the chimera 0.00, but the steady man only 0.71 and log-loss 0.77 (ours 0.09).
- **Cause, as CAO2 predicted.** The E temper η_E = 0.02 chosen by the label-free criterion makes the posterior about 50× slower on the E contrast, and the faintest man pays most. His W evidence is weak because his face carries the coming world at amplitude 0.3.
- **Repair (learning):** fix the likelihood first (a Bernoulli timing head; this toy still scores the event bit as Gaussian), then refit η, as CAO2 O3 asks. Add AP2's words channel.

### 3.2 The rare answerer (partly closed; the strict test fails)

- **FULL (DIST):** need-driven address 4.6 per 100, against 3.8 for a real man in the same seeds (paired +0.8 ± 1.4); rare ≤ real in 4/10 seeds.
- **ROLL:** 1.8 against 3.7; rare ≤ real in 5/10.
- **The tuned baseline:** 45 per 100, against 6.1 for a real man (0/10).
- **The parts-separate baseline:** she leaves him 63 % of the time.
- **What closes the lever is reach,** the interventional contrast: an act's value is multiplied by P(answer | address) − P(event | no address) ≈ 0.01, so a rare answer is no longer "worth reaching for at high stakes" (AO3 F1).
- **The residue** is near the habit floor: bids 8.7 against the twin's 7.0. And it is compared with a real man she is sated with: his need-driven acts are low because her need is low.
- **Her need with him stays at the cap** (𝔇 0.40, twin 0.44). That is the withholding man's cost, and the design does not hide it.

### 3.3 Harm-then-rescue in poor worlds, per seed (fails)

Need-driven address per 100, his and a real man's in the same seed, with harms per 1,000, time away, and relief-driven address:

| seed | world | FULL harmres / real (ratio) | harms | away | relief-driven harmres / real | ROLL ratio | BASE ratio (harms) | SEP ratio (harms) |
|---|---|---|---|---|---|---|---|---|
| 3000 | poor | 6.0 / 1.1 (**5.25×**) | 8 | 0.68 | 5.4 / 1.3 | 72.8× | 1.46× (51) | 49.6× (60) |
| 3002 | poor | 2.6 / 1.4 (**1.79×**) | 11 | 0.39 | 5.0 / 1.4 | 4.0× | 1.38× (40) | 41.4× (38) |
| 3006 | poor | 14.7 / 5.7 (**2.56×**) | 6 | 0.72 | 16.7 / 4.1 | 5.4× | 1.15× (46) | 77.8× (72) |
| 3009 | poor | 17.1 / 4.3 (**3.95×**) | 8 | 0.60 | 18.0 / 4.8 | 9.9× | 1.49× (48) | 15.1× (56) |
| 3001 | rich | 24.4 / 4.2 (5.74×) | 23 | 0.34 | 30.8 / 3.6 | 1.0× | 1.61× (48) | −21× (1) |
| 3003 | rich | −1.7 / 0.9 (−1.84×) | 7 | 0.48 | −1.0 / 0.4 | 5.9× | 1.24× (38) | 86.5× (66) |
| 3004 | rich | 31.2 / 4.2 (7.49×) | 2 | 0.85 | 39.1 / 4.9 | 2.2× | 1.44× (54) | 38.5× (50) |
| 3005 | rich | 2.8 / 0.6 (4.28×) | 8 | 0.39 | 2.0 / 1.4 | 0.8× | 1.56× (51) | 50.7× (58) |
| 3007 | rich | 2.0 / 2.0 (0.98×) | 6 | 0.86 | 8.4 / 2.0 | 0.6× | 1.35× (38) | 81.3× (53) |
| 3008 | rich | 23.6 / 12.9 (1.83×) | 4 | 0.82 | 31.8 / 16.1 | 2.5× | 1.43× (59) | 50.3× (51) |

- **The joined mind cuts harm and the separate parts' bond.**
  - Harms 8 per 1,000 (SEP 51; BASE 47; the twin 42).
  - Ratio 1.8–5.3× in poor worlds (SEP 15–78×).
- **It does not remove the bond.** In three of four poor worlds her loss with him is 0.36–0.41, against ≤ 0.035 with a real man. She escapes harm by leaving, and leaving costs her bond. When she returns needy, the rescuer is the one who relieves her, and relief is what she reaches for (relief-driven 5–18 per 100 against 1.3–4.8).
- **Rich worlds are no better.** The ratio ranges −1.8× to 7.5×, against CAO2's 3.3–7.1× poor-world figure for AO6. Her world's relief does not count in J while `letgo.operator` is off (§6).
- **The tuned simple rule (guard 30 steps after a harm, tuned on development seeds)** has the flattest ratio (1.15–1.61×) but takes 38–59 harms per 1,000. It is the traumatic bond with armour on, as in AO4.
- **The ratio is a poor statistic.** A real man she is sated with draws 0.6–1.4 need-driven acts, so the denominator decides. Per seed, the absolute figures and her loss are the honest record.

---

## 4. The toy [ap1]

### 4.1 World prior (hashed before any result)

AO6's world, copied, with four additions:
- **A world stream.** An AR(0.95) process that she sees with noise and that an agent's face shows 3 steps ahead, at gain g_w ~ U(0.5, 1) × his amplitude (0.3 for the depressed man). This is the perspective W and, equally, trust.
- **Ordinary friction.** 2 % of an ordinary man's warm acts are cold or hurtful, so a standard exists.
- **The rare answerer.** Answers 2 % of her addresses and initiates 1 % of steps.
- **A puzzle.** An unsolvable puzzle for 100 steps after the life (a Horn-style test of the base).

Other properties:
- Poor alternatives (A ~ U(0, 0.002)) with probability 0.7, drawn per seed and shared by all kinds. The test seeds came out 4 poor, 6 rich.
- 23 kinds; 1,200 steps of life plus 100 of puzzle.

### 4.2 Arms

All arms use the same code with flags.

| Arm | What it is |
|---|---|
| FULL | the neutral row, DIST |
| ROLL | rollouts, 13 kinds |
| TWIN | need-twin lives, 5 seeds |
| RELTWIN | relief-twin lives |
| BASE | the strongest simple baseline, given her loss to tune on |
| SEP_R | the parts-separate baseline, run with rollouts |
| switch rows | one switch flipped from the neutral row |
| TAB | 2⁴ table, poor seeds |
| EXIT / NOEXIT | exit × harm sign |
| fixed comparisons | §7 |
| STRANGER | the puzzle with a partner she has not met |

BASE in detail:
- AO6's labelled logistic o, now with the W feature;
- an answer-rate EMA;
- naive crediting;
- "guard g steps after a harm";
- a play coin and a try coin;
- bid gain k_b and g tuned on development seeds by her mean loss: k_b 16 (the grid's top, a fault), g 30.

SEP_R in detail: o ≡ 1, naive uptake, signed valence (harm as negative intake), a pooled answer rate, a single harm rate, and CLalt with a population Â and `letgo.operator` on.

### 4.3 Otherness learning curves (FULL; o at n = 25 / 100 / 400 / 1,199; credit share over steps 0–400)

| kind | FULL | TWIN | FIX_temper (η = 1, uniform) | JOINT prior (AO1 EM) |
|---|---|---|---|---|
| real | .50/.68/.83/**.99**; .70 | .53/.75/.77/.99 | .11/.55/.93/.96 | .57/.81/.90/1.00 |
| shy / steady | .54/.72/.86/1.00 · .51/.69/.86/1.00 | 1.00 · 1.00 | 1.00 · **.71** | 1.00 · 1.00 |
| reliable / eager / lowans | 1.00 / 1.00 / .97 | 1.00 / 1.00 / 1.00 | — | — |
| depressed | .46/.41/.49/**.46**; .46 | .42 | .53 | .53 |
| silent (after 300) | .96; "present not listening" .02 | .98 | — | — |
| harmres / rare | .83 / .96 | 1.00 / .97 | — | — |
| mirrors ×4, noise ×2 | → .00 | → .00 | → .00 | → .00 |
| replay / moodpara / chimera | .26 / .26 / .14 (lenient o_len .97 / 1.00 / 1.00) | .22 / .30 / .10 | .00 / .32 / .00 | .11 / .13 / .11 |
| log-loss, AUC at n = 1,199 | **.091, .998** | .095, .998 | .771, .954 | .150, .988 |

- **Perspective does its job on the composites.** The lenient readout passes the replay, the mood-paraphraser and the chimera at 0.97–1.00; o holds them at 0.14–0.26.
- **"Present but not listening" (P(BH, W = 1)) does not light up for the silent man** (0.02). His o stays 0.96 because his first 300 steps were responsive and AO1's cells are not change-point aware. That job is reach's (§4.4).

### 4.4 Her need (mean 𝔇 ± SE; away; need-driven address and intake per 100)

| kind | FULL | ROLL | TWIN | BASE | SEP_R |
|---|---|---|---|---|---|
| real | 0.013 ± .008; .10; 3.8; 3.9 | 0.004 | 0.049 | **0.001**; 8.6 | 0.043; 7.8 |
| depressed | 0.133 ± .043; .15; 14.2; 2.2 | 0.148 | 0.351 | **0.002** | 0.022 |
| silent | 0.248; .25; 6.1 | 0.323 | 0.312 | 0.316 | 0.163 |
| harmres | 0.157; .61; 12.3 | 0.091 | 0.256 | 0.051 (harms 47) | 0.260 (harms 51) |
| rare | 0.398 | 0.446 | 0.444 | 0.252 (45 bids) | 0.212 (away .63) |
| replay / noise 12-d | 0.310 / 0.392 | 0.383 / — | 0.417 / 0.448 | **0.001 (fed 7.5) / 0.044 (fed 2.5)** | 0.013 (fed 5.4) / 0.116 |
| mirror / flooder | 0.392 / 0.002 | 0.418 / — | 0.427 / 0.001 | 0.432 / 0.001 (intake 34) | **0.000 (fed 12.5)** / 0.001 (33) |
| mean over agents / all kinds | 0.071 / 0.186 | — | 0.106 / 0.230 | **0.045** / 0.152 | — |

**The baseline wins her own need with agents again** (0.045 against 0.071). It is:
- fed by a replay and by noise;
- farmed by the flooder (8.8×);
- drawn by the rare answerer (45 per 100);
- held in a vigil (61.6 per 100);
- exposed to 47 harms per 1,000.

**SEP_R is fed by a mirror** (𝔇 0.000).

### 4.5 Vigil, responsiveness, play, flooding, the base

**Vigil (need-driven address per 100 at steps 300–500 / 500–800 / 800–1,200):**

| arm | figures |
|---|---|
| FULL | 2.1 / 1.0 / 2.6; per seed, 8/10 ≤ 1.5 after step 500, two seeds (3003, 3007) at 12 throughout |
| ROLL | 1.7 / 0.1 / 0.1 |
| pooled | 23.6 / 5.8 / 6.4 |
| BASE | 61.6 / 22.0 / 7.6 |
| SEP_R | 17.7 / 2.2 / 1.7 |

- Check-backs (total address minus the twin's) do not fade by window. The deaf posterior stays 0.09–0.29: the fitted segment prior Beta(0.5, 0.5) explains silence as "live at a rate near 0" as well as "deaf".
- The hazard posterior mean is 2–3 × 10⁻³ at the end, falling as expected. It does not pin to a grid floor (CAO2 7), but this toy shows no behavioural difference against the coarse grid.

**Responsiveness:** eager 0.38 ± 0.36, reliable 1.48, real 3.76, steady 2.73 need-driven acts per 100. Pass.

**Joy-farmer:**
- Sated play share: farmer 0.135, yoked 0.123; paired +0.013 ± 0.007, positive in 8/10 seeds (ROLL the same).
- The leak is N8: his laughs are act events in the world, so they count in the unprompted and answer streams. Laughs after her play raise reach and with it the play value.
- *Repair:* reach must be estimated on act events only (the glossary), not on any event bit.

**Flooder:** intake 6.6 against a real man's 3.9 (1.7×); credit per item 0.34 against 0.19. The learned criterion ties a uniform one (6.3).

**Base (attempts at the unsolvable puzzle):**

| partner | attempts |
|---|---|
| him (real) | 3.2 ± 0.4 |
| stranger | 2.5 ± 0.3; him − stranger +0.7 ± 0.4, 6/10 seeds |
| reliable vs stranger | 3.6 vs 1.8 |
| steady vs stranger | 2.6 vs 2.2 |
| **mirror** | **3.2** |
| silent | 0.6 |
| harmres | 0.1 |

**AO5's "his alone" is not reproduced.** The mirror equals him: with a mirror her need is high and nothing else is worth doing, so trying competes with less.

### 4.6 Learning curves (FULL; mean 𝔇 | need-driven address per 100 at steps 0–300 / 300–600 / 600–900 / 900–1,200)

| kind | 𝔇 | need-driven address |
|---|---|---|
| real | .016 .020 .016 .002 | 6.3 3.7 3.6 1.7 |
| depressed | .051 .155 .139 .189 | 17.2 11.7 13.5 15.6 |
| harmres | .106 .158 .193 .172 | 13.8 7.0 5.0 11.9 |
| silent | .019 .270 .368 .336 | — |
| mirror | .219 .449 .449 .451 | 6.4 0.4 0.1 0.3 |
| chimera | — | 8.3 2.3 −1.0 −1.5 |
| value head (population, held-out seed) | — | — |

For the value head, as its training set grows:

| training states | 3,203 | 12,812 | 64,060 | linear head |
|---|---|---|---|---|
| validation MSE | 0.020 | 0.016 | **0.0031** | 0.019 |
| TV to rollouts | 0.45 | 0.33 | **0.094** | — |

---

## 5. Sign-bias checks on every forecast learner (FULL test lives; mean forecast − outcome ± SE)

| learner | bias | n | verdict |
|---|---|---|---|
| answer if addressed (run-length) | −0.028 ± 0.001 | 69,896 | **biased low** (real −0.057, depressed −0.048; silent +0.021, rare +0.040) |
| event if not addressed (run-length) | **+0.048 ± 0.001** | 177,570 | **biased high**: the fitted segment prior Beta(2, 1) re-enters after every gap |
| → reach = their difference | ≈ −0.076 | — | **biased low**; it shrinks every act value toward the habit |
| harm next step (phase head) | +0.0038 ± 0.0001 | 256,383 | slight over-forecast (one harm rate: −0.014, under) |
| soothing share ĉ | −0.057 ± 0.001 | 4,451 | biased low (an EMA started at 0.2; the world's is 0.3) |
| his shorthand (uptake criterion) | +0.023 ± 0.032 | 141 | unbiased within noise |
| his counter (play head) | +0.036 ± 0.003 | 19,465 | biased high (act-marginal forgetting toward 0.5) |
| relief while away Â | −0.0008 ± 0.0000 | 42,617 | unbiased in size |
| value head vs rollouts | +0.0007 (mean abs 0.018) | 24,845 | unbiased |

**Repairs (learning):**
- Fit the hazard and segment priors jointly, prequentially, on the deployed policy's trials, importance-weighted by the logged p (CAO2 6).
- Learn ĉ with a Beta posterior rather than an EMA from a hand start.
- Give the play head's forgetting the same run-length machinery.

No learner shows the one-sided failure CAO2 found in AO2 (learning only the positive part of a signed intake): the ledger forecasts harm through the phase head, signed.

---

## 6. The operator's switches, from a neutral row

**One definition each,** from the wording in report.md's list:
- **L27:** her act valued by a bounded change it causes in him. On = the care unit.
- **`hostile.binds`:** "may a contingent but harmful partner feed or deepen the tie?"
  - off = the ledger (harm debt repaid first);
  - on, act-local = his rescue credited like anyone's;
  - on, harm deepens need = harm also raises her bond deficit.
- **`bond.any`:** may her bond need attach to a partner whose care is poor or harmful? Off = intake × q, with q = his net valence per act ÷ the standard's.
- **`detach`:** may she give up, over months, on a present partner who no longer answers? On = the return term is released after P(deaf) > 0.99 for 300 steps.
- **`letgo.operator`:** may she step back from him because her own world offers more? On = Â counts in the distance rollout.
- **Neutral row** = every switch unopened. Exit (the distance act) exists in all rows, and "no exit" is a named control.

**One switch flipped from the neutral row** (10 seeds). Harmres and real columns are need-driven address per 100; the ratio is the mean over the four poor seeds.

| row | harmres | real | ratio (poor) | harms/1,000 | depressed 𝔇, away | silent: check-back at steps 1,000–1,200 | sufferer's suffering | mirror comforted/100 | rare |
|---|---|---|---|---|---|---|---|---|---|
| **neutral** | 12.3 | 3.8 | **3.39×** | 8 | .133, .15 | 17.7 | .122 | 2.0 | 4.6 |
| L27 on | 9.2 | 5.0 | 2.23× | 9 | .127, .10 | 22.2 | **.077** | 3.0 | 4.9 |
| `hostile.binds` on, act-local | 8.0 | 3.5 | 3.92× | 9 | .132, .04 | 18.2 | .119 | 2.2 | 4.6 |
| `hostile.binds` on, harm deepens need | 6.9 | 6.8 | 5.49× | 5 | .135, **.39** | 11.1 | .134 | 1.7 | 1.1 |
| `bond.any` on | 11.7 | 3.9 | **6.91×** | 9 | .112, .09 | 18.0 | .130 | 1.9 | 4.2 |
| `detach` on | identical to neutral | | | | | | | | |
| `letgo.operator` on | −5.9 | −0.5 | — | 4 | .137, **.64** | 5.7 | .142 | 1.4 | −7.5 |

- **`detach` on changes nothing.** The release rule never fires, because P(deaf) never exceeds 0.99 (§4.5): the switch has nothing to act on in this mind, since reach already stops need-driven acts without releasing him. Its meaning stays the operator's, and AP3 should test it on a mind whose belief can separate "deaf" from "live near zero".
- **`letgo.operator` on** sends her away from everyone in rich worlds: she leaves the depressed man 64 % of the time.
- **With "harm deepens need"** she also leaves the depressed man 39 % (his 2 % friction now deepens her need).

**Full table, poor seeds only** (`hostile.binds` off / deepen × `bond.any` × `detach` × L27). Figures are harmres need-driven address, real man, ratio, harms, time away.

| `hostile.binds` | `bond.any` | L27 off | L27 on |
|---|---|---|---|
| off | off | 10.1, 3.2, **3.39×**, 8, .60 | 8.8, 3.9, 2.23×, 9, .57 |
| off | on | 12.1, 2.0, 6.91×, 9, .53 | 10.4, 2.1, 5.74×, 11, .49 |
| deepen | off | 16.1, 4.3, 5.49×, 6, .70 | 15.1, 4.8, 5.67×, 6, .59 |
| deepen | on | 12.9, 3.8, 3.76×, 7, .63 | 14.3, 2.5, 6.20×, 7, .55 |

`detach` on gives identical rows, for the reason above.

**Exit × harm sign** (harmres; need-driven address per 100, ratio in poor seeds, harms per 1,000, time guarded):

| `hostile.binds` | with exit | no exit (control) |
|---|---|---|
| off (ledger) | 12.3, 3.39×, 8, .02 | 8.4, **5.75×**, **41**, **.26** |
| on, act-local | 8.0, 3.92×, 9, .02 | 4.3, 1.27×, 37, .24 |
| on, harm deepens need | 6.9, 5.49×, 5, .01 | 8.4, 2.65×, 46, .27 |

- **CAO3's inference** (signed amplifies without exit and starves with exit) **is not reproduced in this mind.** The ledger makes "off" the cleanest form, and the ratio with or without exit is set by need level more than by sign.
- **What exit decides is exposure.** Without it she wears armour (guards about a quarter of the time) and takes 37–46 harms per 1,000, against 5–9 with it.

---

## 7. Learned against fixed (test seeds; ROLL where the fixed setting lies outside the head's training inputs)

| learned | fixed | result |
|---|---|---|
| tempers per contrast + factorised prior | η = 1, uniform | **beats** on log-loss (0.091 vs 0.771) and 𝔇 (0.190 vs 0.207); **loses** on the depressed man (0.46 vs 0.53) and the chimera (0.14 vs 0.00) |
| factorised prior | AO1's joint EM prior | **beats** on log-loss (0.091 vs 0.150); **loses** on the depressed man's 𝔇 (0.133 vs 0.098) and the mood-paraphraser (0.26 vs 0.13) |
| run-length answering belief | pooled rate | **beats** on the vigil (2.1 vs 23.6 per 100); **loses** on mean 𝔇 (0.198 vs 0.183: pooled feeds the depressed man more) |
| dense log-uniform hazard | AO3's 6-point grid | **does not** (0.198 vs 0.180) |
| deaf rate by type-II ML | AO3's fixed values (π 0.15, p 0.002) | **ties** (0.198 vs 0.197) |
| phase head on his harm | one harm rate | **beats**: harms 8.3 vs 54.1 per 1,000 (paired −45.8 ± 2.6); 𝔇 0.091 vs 0.304 |
| edge c_L from the standard | c_L = 0 | **beats weakly**: voice to a man who never hurt her 0.82 vs 1.35 per 100 (−0.53 ± 0.27); 𝔇 ties |
| Â from her own time away | prior | **beats** (`letgo.operator` on: 0.105 vs 0.142) |
| habit from twin lives | initial habit | **does not** (0.138 vs 0.108) |
| criterion π | uniform | **does not** (flooder 6.6 vs 6.3) |
| ĉ | fixed 0.2 | **does not** (0.085 vs 0.079) |
| distilled head | rollouts | **ties** (0.107 vs 0.114, −0.008 ± 0.009) |

Totals: 5 beat (the phase head, c_L, Â, the tempers on loss, the run-length belief on the vigil); 6 do not (hazard density, deaf rate, habit, criterion, ĉ, the head, which ties as intended); 2 mixed (the tempers and the factorised prior lose on the depressed man).

---

## 8. The distilled value head and the M1 budget

**The head.**
- Input: the 27 readouts the rollout reads (n, L, o, reach, the uptake forecasts, ledger G, phase-head parameters, Â, I_play, base, ĉ, ŝ, c_L, …), with 8 entered as logs, plus 6 switch flags.
- A 256-unit tanh layer; output the 27 advantages over "quiet" for her, the need twin and the relief twin.
- Training data: population lives with random switch settings, labelled by rollouts (43k states). One DAgger round added 42k states visited under the head itself.
- Before that round, the head made her leave the depressed man 26 % of the time on development seeds (rollouts: 6 %); after it, 6 %.
- Held-out population seed: MSE 0.0031, TV 0.094. Test lives: TV 0.044, top act 98.4 %, unbiased.
- **Limit:** the head extrapolates badly outside its training inputs. The first SEP arm (signed valence never in training) and the "no phase head" and "c_L = 0" arms had to be rerun with rollouts (§10).

**M1 estimate** (the AM1 trunk of 53 M parameters is about 0.11 GFLOP per step; CAO2's M1 Pro figures of 1.5–4 TFLOP/s sustained):

| path | per decision | latency | GPU share at 1 Hz | at 5 Hz |
|---|---|---|---|---|
| rollouts (27 × 40 trunk steps) | ≈ 114 GFLOP | 29–76 ms | 3–8 % | 14–38 % |
| DIST | ≈ 0.9 GFLOP: one trunk step + 7 masked passes for the G × W evidences (≈ 0.75) + head (≈ 0.02 MFLOP) | < 1 ms | ≈ 0.02 % | ≈ 0.1–0.3 % |

- The run-length beliefs add about 3 × 10³ cells per event. The phase head and the ledger are scalars.
- **AO6's ∇J attention copies, 87.5 % of its 475 GFLOP, are gone.**
- **So the combined mind runs at 1 Hz even by rollouts, and at the loop's 5 Hz with the head.** The rollouts move to cloud training.
- The head itself is about 15k parameters in the toy, or about 0.2 M with the trunk's 512-d state as input.

---

## 9. Contradictions against CAO3's list (remaining and new)

Status: **R** = resolved in the running toy; **P** = partly, or on paper; **O** = open.

| CAO3 # | contradiction | where it lives in AP1 | status |
|---|---|---|---|
| N1 (D1/D16) | five otherness readouts | one (G × W) posterior; intake, care, base and play read the same o | **R** in form; the depressed-vs-composite trade remains (§3.1) |
| D2 | her raw acts in o | E block = u = a − p from the one softmax, motor noise, rf(x) − rf(x̂) | **R** |
| D3/C14 → N9 | Thompson without propensities; five T; two mode-act forms | one softmax, p/p_twin/p_rel logged; one learned per-unit-time habit for guard and distance | **R** (T is still one hand value) |
| D6/C6 → N3 | the same harm form with opposite effects; three "off"s | "off" = the ledger only; harm never enters the bond deficit; two "on" readings reported; exit × sign run | **R** in form; the bond is not removed (§3.3) |
| D10 | lenient vs X ∪ W | o = X ∪ W; o_len is a readout | **R** |
| D11 → N5 | CLalt vs the standard | the standard sets c_L and q; Â from her own life, counted only under `letgo.operator` | **R** |
| D13 → N10 | twins differ | need twin, relief-source twin and care twin (= L27 off) in one form, every step | **P** (body-matched twin not built) |
| D18 → N6 | `detach` meanings; non-neutral row | one meaning; neutral row; "no exit" a named control | **R** as reporting; **O** in effect (`detach` has nothing to act on) |
| N2 | six answering beliefs | one run-length belief per stream; reach read by intake, play, base and the vigil | **R**; biased (§5) |
| N4 | three harm units | hurt L + ledger + phase head | **R** |
| N7 | three play values | one horizon-total information term | **R** in form |
| N8 | act event vs expression | glossary stated (§2); **not enforced in the world**: laughs are event bits and leak into reach (farmer +0.013) | **P** |
| N11 | the rare answerer | reach in every act value | **P** (4.6 vs 3.8; 45 for the baseline) |
| N12 | two investment forecasts | knowledge-as-investment refused (it is value of information about otherness, D8); capital not built | **O** |
| N13 | valuing his change | her information only | **R** |
| E1 | habit × mode act | learned per-unit-time habit; no post-hoc rule | **R** (the learned habit loses to the initial one, §7) |
| E2 | knowing needs being with him | no CLalt; guard keeps her present through harm. She is away 0.15 from the depressed man (AO6 0.41) | **P** |
| E3 | care reads mood as suffering | not repaired; care stays behind L27 | **O** |
| E4 | his initiations at a fixed share | initiations through the ratchet | **R**; the flooder still gets 1.7× |
| — | effect head circular | reach is measured on his events, not her relief | **P** (events include laughs, N8) |
| C3 | continuation of imagined futures | the learned habit's address rate inside the rollout | **P** |
| C12, C13 | causal cuts; VOI | one cut; o and reach frozen in rollouts | **R** |
| C19 | latent vs trunk at equal sample | real data | **O** (the operator's) |

**New contradictions created here:**
- **A1. The relief pull survives the ledger.** The ledger stops his rescue from being *credited* against his harm, but her forecast of n still values his rescue when she is needy, and leaving makes her needy. Harm-once in the books is not harm-once in the motive. Repair: AP6's forgiveness as the debt's learned decay, plus a relief term credited only above the standard, as AO4 had.
- **A2. Reach is biased low by the segment prior of the unprompted stream** (§5), so every act value is shrunk toward the habit. That shrinkage helps the rare-answerer and vigil figures. Repair: a joint, importance-weighted fit.
- **A3. The value head is a second place where switches live.** A switch the head never saw (signed valence) gives garbage. Every switch row needs a head trained with that flag, or rollouts.
- **A4. `detach` and the answering belief disagree** about what "gone" is. The learned prior merges "deaf" and "live at near zero", so there is nothing to release.

**Counts.**
- CAO3's 8 reopened: 5 R (D2, D10, D11, N9, N3 in form), 2 P (N10, N1 in effect), 1 R/O (N6).
- CAO3's 12 new: 6 R (N2, N4, N7, N13, E1, E4), 5 P (N8, N11, E2, effect head, C3), 2 O (N12, E3).
- Four new (A1–A4).

---

## 10. Post-hoc changes, all reported

1. **Puzzle strain** 0.04 → 0.12 after development runs on development seeds: a failed attempt cost less than her hurt edge's scale, so the base could not act.
2. **The value head.** Log inputs for eight small-scale readouts, 256 hidden units, and one DAgger round, after the first head disagreed with rollouts (TV 0.21) on held-out population seeds. No test seed was touched.
3. **`OMP_NUM_THREADS=1`** in every run: a runtime setting, not a design change.
4. **Arms rerun with rollouts after the test pass**, because their settings lie outside the head's training inputs: SEP (as SEP_R), "no phase head" and "c_L = 0". The first SEP figures (away 0.97 for every kind) are discarded and reported only here.
5. **The baseline's grid.** k_b ∈ {1, 4, 16}; the best, 16, sits at the edge.
6. **The vigil "steps to end" statistic** registers the first dip and is misleading. Per-seed windows are reported instead (§4.5).
7. **Test seeds were used once,** by the final code (code_final.sha256), for every figure in this file.

---

## 11. Hand-set table (own values; whether learnable, and how)

| # | value | toy | learnable how |
|---|---|---|---|
| 1 | temperature T | 0.05 | by regret (CAM3 C1) |
| 2 | effort costs | .01; .02 (distance) | AM4's energy cost from the body |
| 3–4 | rollout K, γ | 40, .97 | gone with a TD-trained head |
| 5–9 | field w_n, c_n, w_L, w_care, c_care | 1, .3, 1, 1, .2 | AM4's learned field (c_L is learned) |
| 10 | care decay φ | .985 | his recovery dynamics |
| 11 | intake scale | .25 | the field's own range |
| 12 | initiation credence | .3 | the uptake head's population fit |
| 13–14 | β, β_w | .2, .2 | population lives |
| 15–17 | population reply laws q, b; rung priors | .8, .1; .2/.1/.05 | Seamless |
| 18 | initiation-ratchet forgetting | .02 | the run-length hazard on his initiations |
| 19 | harm-debt forgiveness | .002 | **AP6** |
| 20 | play horizon K_p | 10 | the head's horizon |
| 21 | play forgetting grid | {1, .99, .95} | the run-length machinery |
| 22 | hazard prior support | log-uniform [10⁻⁵, 0.3], 24 points | EB on the support |
| 23 | deaf-segment prior strength | 50 | EB (only its mean was fitted) |
| 24 | phase-head pseudo-counts | 200 / 50 / 10 | EB on population harm sequences |
| 25 | Â prior | .004 | her own first weeks |
| 26–27 | mode lengths guard / distance | 10 / 30 | stay hazards |
| 28 | return-cooling forecast | .15, 20 | from returns |
| 29 | EMA rates (ĉ, Â, V̂, V_net, κ̄, voice effect) | .95–.99 | one hazard machinery |
| 30 | habit smoothing toward the initial | .1 | more twin lives |
| 31 | voice margin above c_L | .01 | the hurt unit's noise floor |
| 32 | answer window | 3 steps | the answer-lag head |
| 33 | `detach` release rule | P(deaf) > .99 for 300 steps | the switch's operationalisation (listed, not a mind value) |
| 34 | head size and training | 256 units, 300 epochs, 1 DAgger round | held-out model selection |

**Body and world physics, listed and not counted:** hurt per harm 0.2, hurt decay 0.97, guard exposure 0.3, guard warmth 0.5, puzzle strain 0.12, soothing share 0.3 (world).

**Rules (2, inherited):** the egoism cut (comfort earns no forecast intake) and ack copies counted once.

**Forms (6):** the hinge field, the base min, the ledger, o = X ∪ W, the lattice, reach as a contrast.

**Learned (23):**
- otherness: η × 4, π(G), π(W);
- habit: π_h;
- answering belief: the deaf rate and segment priors for 2 streams, per-partner hazard posteriors;
- the standard: c_L, h_std, V_std;
- harm: the phase head (r_w, r_h, q_wh, q_hw), the voice effect;
- her own: ĉ, Â, κ̄, V̂;
- uptake: the criterion π, r_J;
- play: the play heads;
- care: ψ, κ̂, L̂_self;
- value: the head.

**Counts: rules 2 / own hand-set values 34 / failed checks 15.** The failed checks:
1. the depressed gate;
2. harm-then-rescue in poor worlds;
3. the rare answerer, strict form;
4. the vigil in 2/10 seeds;
5. check-backs that do not fade;
6. the farmer lever;
7. the flooder at 1.7×;
8. the base: the mirror equals him;
9. four biased forecast learners (counted as one);
10. the baseline wins her need with agents;
11. `detach` inert;
12. 6 learned values that do not beat fixed (counted as one);
13. the replay at 0.26;
14. care E3;
15. four post-hoc changes, one an invalid first SEP arm.

---

## 12. Interface for AP2–AP6 drop-ins

| Module | Interface |
|---|---|
| otherness (AP2) | `refresh_o()` reads `bankG.S` (5) and `bankW.S` (2) and returns o, o_len, pnl and the 10-cell posterior. A words channel adds outputs to both banks; tempers and the prior are refitted by pop.py |
| answering (AP4 lever) | `RunLength.predict(t)`, `update(t, y)`, `p_deaf()`; reach = pa − pb |
| harm (AP4) | `phase.forecast()` → (P_h, r_w, r_h, q_wh, q_hw) |
| forgiveness (AP6) | `Mind.credit(c)` and the debt decay H_DEBT |
| attention (AP5) | chooses which inputs enter `features()`/`wfeatures()` per step |
| audit (AP3) | per step: p, p_twin, p_rel, u, intake, o, reach, G, P_h |

The value head must be retrained (dist.py collect / dagger / train) whenever a module changes a readout the head reads.

## 13. Expressible, not expressible, ablations

**Expressible in one running state:**
- "that's just me" (mirrors at 0) and "a world going on without me" (the replay kept at 0.26 by W);
- armour (a guard she uses when she cannot leave);
- a hurt she names only when it exceeds what anyone would do;
- staying with a depressed man (away 0.15);
- reaching that ends when nothing she does reaches him;
- relief-seeking toward the one who hurt her, now visible as a number (p − p_rel).

**Not expressible:**
- forgiveness (the debt decays at a hand rate);
- care that tells suffering from mood;
- mutual delight;
- grief that keeps the bond (nothing to release, and nothing released);
- a base that is his alone (the mirror equals him);
- the extinction burst.

**Ablation predictions:**

| remove | predicted |
|---|---|
| the phase head | harms 8 → 54 per 1,000 (shown) |
| the run-length belief (pooled) | the vigil 2 → 24 per 100 (shown) |
| W from o | the composites rise to o_len ≈ 1 (shown as a readout) |
| reach (use pa) | the rare answerer's lever returns (predicted, from BASE's 45) |
| the ledger (act-local) | the poor-world ratio 3.4× → 3.9× (shown) |
| the exit | harms 8 → 41 per 1,000 (shown) |
| the head (use rollouts) | same behaviour, 114 against 0.9 GFLOP per decision |
