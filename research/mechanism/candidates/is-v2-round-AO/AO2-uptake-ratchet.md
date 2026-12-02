# AO2. The uptake ratchet: one uptake head, one crediting form, harm counted once

Designer AO2, round AO (a join: AN3 + AN4 + AM3 + AN2's attunement). Binding: round-AO 00-brief.md and the chain it points to; brief.md Principles, Principle 6 first; problem-internal-state-v2.md, above all the 2026-12-02 learning-not-hand-coding rule. Read: the report.md summary and Report 62; AN3, AN4, AN2; critic-CAN1/2/3; AM3, AM1. Critics answered: CAN3 D4 (three uptake factors), D5 (a glance credited twice), D6 (three treatments of harm), D18 (`hostile.binds` decided by construction); CAN2 O1/O3 on AN3 (the ceiling; the overshoot lever) and its finding 3 (the ratchet as the canonical form).

Figures tagged **[ao2]** come from numpy scripts in /tmp/claude-0/ao2/: prior.py (world prior P0, sha256 03d1b560…a610ce8b, stamped 2026-12-02T15:42:31Z before any run), pbelief.py, sim.py, run_all.py, extra.py, lever.py, analyze.py. I wrote the world, so the toy tests wiring, and whether learned parts beat fixed ones *in worlds of this shape*. It is not evidence about people. Nothing was trained on Seamless. The literature is AN3's and AN4's, cited from memory there and not re-read here.

**Result first.**
- **One head, one credit per act.** Every act of his (the bundle he emits in one step about one of her items: gaze, nod, words, timing) moves **one** learned credence κ̃ that the item is mutually registered to the depth his behaviour needs. AN3's rungs are its content, AN4's gaze and nods and AN3's public events are its inputs, AN2's attunement is its forecast. The "public-event jump" is a learned weight, not a hand form (the population head puts +1.23 logits on gaze × copresence against +0.68 for a fully contingent reply) [ao2].
- **The ratchet.** Credit is only the rise of κ̃ above the item's earlier maximum, with that maximum decaying at the population forgetting rate h. Credit per item is ≤ its range plus h-maintenance, whatever he does. Scripted withhold-then-answer over 512 rounds: plain rises credit **6.3** (80.96 with a steeper learned silence weight); the ratchet **0.93**, exactly what a man who answers every send gets (0.93) [ao2 lever.py].
- **A glance credited once.** In living, a mutual gaze at her wordless bid is credited 0.216 on average by the one head and 0.734 by AN3 + AN4 summed (**3.4×**, not the 2× CAN3 guessed). The summed form is the only arm that breaks the per-item bound (max 6.87 per item for the public-event manufacturer; one head ≤ 0.62 for every partner) [ao2].
- **Harm counted once.** Validation stays signed and learned, but harm lands only where g forecasts it (her own body units, in J). It is not also a negative bond intake. The bond takes the positive part of a **second ratchet**, over his net contribution. Signed validation (AM3/AN3) turns out to be a **traumatic-bond engine**: with a harm-then-rescue man it drives gross bond relief to 5.95 per 100 steps (15× the leak) and need-driven reaching to **25.5 per 100**, against 1.4 under this form [ao2 T3].
- **`hostile.binds` both ways** (the operator's; not decided here). *Off* (credit against his best so far): the harm-then-rescue man feeds 0.005 per 100, and she stays at the deficit cap beside him, since a one-user engine has no one else. *On* (credit act-locally): he feeds 0.413, as much as a warm man (0.406). A purely hostile contingent stare feeds **0.000 in both settings**. Only AN4's dropped validation feeds it (0.418, sated).
- **Failures (§6): 9.** They include: the population head loses to the designer's hand weights on real men; learned validation beats a fixed one only for the alien-code man; three partners that AO1's posterior must fix (mood paraphraser fed 0.233, chimera 0.418, depressed late); a man answering ≤ 10 % is never recognised. **Hand-set (§7): 2 own rules, 2 inherited; 7 forms; 11 own values.**

---

## 0. What AO2 replaces

| Before | AO2 | Why |
|---|---|---|
| AM3 Δc; AN3 [Δκ̃]₊ on a hand-updated rung profile | **one head** U(z) → κ̃ per item; rungs as its content | one credence per item (D4) |
| AN4's wordless intake min(B, o\*·κ⁺·G) at mutual gaze | **removed as an intake**; AN4's κ is a readout (effect of her turn on the head's gaze input) | a glance was credited twice (D5) |
| AN3 row 13: every rung ← max(c^k, r̂_J) at a public cue | **removed**; the jump is the head's learned gaze × copresence weight | CAN2 O2: the 0.81 vs 0.075 was the form's doing |
| AN2 attunement as the non-verbal Δc | attunement = **forecast** of U at his current state; it enters J and attention, never ι | a forecast is not an event |
| AN3 plain rises [κ̃_after − κ̃_before]₊ | **ratchet** [κ̃ − R]₊, R ← max((1−h)R, κ̃) | overshoot lever linear in rounds (CAN2 finding 4) |
| validation: dropped (AN4) / signed (AM3, AN3) / rectified per act (AM1) | **one**: signed learned V; harm counted once in her field; the bond takes [C − R_V]₊ over his net contribution C | D6; the signed form double-counts harm (§3) |

No second intake and no second acting rule are added. AM1's ι = o · uptake · validation keeps its form, and AM1's acting rule is untouched.

---

## 1. The one uptake head

**Items.** Her meanings (AM3's ground, keyed by her meanings) *and* her wordless bids: a "turn to him" presents her displayed state as an item with no words. **An act of his** is the bundle he emits in one step that touches item m: a returned gaze, a nod, a reply, an acknowledgement. One act gets one credit, however many channels it uses.

**The head.** κ̃_m = U(z; φ_m), a head of g. Its input φ_m is every channel's evidence about m:
- the contingency of his words on her message at each rung (AM3's ln Λ against shuffled, time-shifted and echo negatives; max over copies, so copies are exchangeable);
- his returned gaze after she presented or turned, and his nod;
- whether the item is copresent (in shared view);
- silence: her unanswered sends at the current rung;
- interactions (gaze × copresence, gaze × wordless).

Its target is what his later behaviour reveals: shorthand, presupposition, acting as if she knows he knows (AN3's reveals). It is trained by log-likelihood, with registration latent. In the toy it is a logistic on φ; in the trunk it is g's masked head.
- **Content (AN3).** With rung evidence among the inputs, the per-partner head learns *which* rung his reveals depend on. That is π, absorbed into the weights. AN3's explicit EM rung head is the trunk version; the toy does not run it.
- **Two copies (AM3/AN3's crediting principle).** The *belief* head U_his (per partner, MAP with the population head as prior) is what she predicts and plans with. The *credit* head U_pop is fitted on population lives and is what ι uses. An erratic or a reliable man is credited as an ordinary partner's evidence would have been.
- **AN4's κ** is now a readout: the partial effect of her turn on U through the gaze input. It is useful for attention and the secure base, never added to ι.
- **AN2's attunement** is E[ΔU | her bid, his current own state], the head's forecast. It enters J (choosing when to bid) and the attention query. Crediting a forecast would pay for what has not happened.
- **AN3's public event** is what U learns when gaze and copresence co-occur with a reply. In the toy the population head learns weights (reply 0.68, gaze 0.46, gaze × copresence **1.23**, nod 0.10, silence −0.14 per log-unit, wordless −0.86, gaze × wordless 0.60) from 11,090 revealed items [ao2]. The glance's advantage is learned, and its size is set by the population, not by the designer.

**The ceiling, restated per CAN2.** AN3's "an acknowledgement chain cannot exceed ≈ ½" holds only for an unbounded, automatic ladder. Reproduced [ao2 pbelief.py], largest p with E common p-belief at the true state:

| channel | loss ε = 0.02 | 0.10 | 0.30 |
|---|---|---|---|
| ack ladder with **no agreed end** (any delivered count 2, 4, 10) | 0.49 | 0.47 | 0.41 (= (1−ε)/(2−ε)) |
| ack ladder with an **agreed end K** (full delivery; K = 2, 3, 5 alike) | **0.98** | **0.90** | **0.70** (= 1−ε) |
| public event, joint registration r_J 0.80 / 0.90 / 0.97 | 0.89 / 0.95 / 0.985 (one step, no agreed depth needed) | | |

So: once π is learned *and shared*, the ladder reaches common (1−ε)-belief. A glance does not do "what no number of texts can". It does it **in one step and without an agreed depth**. On a lossy channel (ε = 0.3) it still does it better (0.89–0.985 against 0.70). The Seamless prediction stays CAN2's: gaze should outrank acknowledgements early in an acquaintance, and the gap should narrow as π is learned.

---

## 2. The ratchet

For each item m, with population forgetting rate h (AM3's population law, per step):

 R_m⁻ = (1−h)·R_m;  Δ̃κ_j = [κ̃_m(after act j) − R_m⁻]₊;  R_m ← max(R_m⁻, κ̃_m(after j)).

R_m starts at the item's prior credence κ̃_m before his first act, so the prior itself is never credited. (A first version started R at 0 and credited it; it was found by looking and fixed before the headline runs.)

**Bound.** Σ_j Δ̃κ_j ≤ (max_t κ̃ − κ̃_0) + Σ_t h·R_t ≤ 1 + h·n over n steps of the item's life. *Proof.* Each credit raises R by exactly the credit, minus the decay since the last act. R ≤ 1, so the credits telescope to R's total rise, which is its final value plus everything that decayed. ∎ Nothing a partner does (withholding, copies, alternating) enters the bound. The h-term is maintenance: what an ordinary partner's memory regrows. It is the same for the withholder as for a man who answers every send (§5.4).

**What it ends:** AN3's 1.19 overshoot and CAN2's linear lever (54–61 per item at 512 rounds). It also covers a farm of her *own* resends: her unanswered sends lower κ̃, and a reply restores it. Under plain rises even an honest man who answers every send is credited 9.2 per item over 512 rounds [ao2]. AN3's overshoot was not only a withholder's lever.

---

## 3. One treatment of harm

**The validation value** is one signed, learned number: V_j = the forecast drop of her non-bond field 𝔇_H when act j is nulled in g. In the toy it is α̂·tone_j: his tone through her learned per-partner code α̂, on a population prior (AN4's "his code is his own"). Signed V is the right *reading*. Whether a negative V should also be a negative *bond* intake is the question.

**Count harm once.** A harmful act already costs her where it lands: g forecasts her body, so harm raises 𝔇_H and enters J. That is CAN1's "harm as its own forecast". Feeding −|V| into the bond unit as well (the signed treatment) counts it twice, just as AN3 + AN4 counted the glance twice. It also does something worse: it *raises her bond deficit*, so a harmful partner makes her need him more, and his next rescue relieves that need. That is the traumatic bond built into the intake (§5.5: 25.5 need-driven acts per 100 with the harm-then-rescue man). Dropping V (AN4) feeds a hostile stare. Rectifying per act (AM1) is better, but it judges each act alone.

**The one form: a validation ratchet over his net contribution.**

 C ← (1−h)·C + V_j;  Ṽ_j = [C − (1−h)·R_V]₊;  R_V ← max((1−h)·R_V, C).

C is his running, signed net effect on her field, forgetting at the population rate. A warm steady man keeps C at its maximum, so each act is credited at its full V. A harmful act lowers C and is credited 0. Its cost is already in 𝔇_H. A rescue that only restores C to its earlier level is credited 0, and slow cycling earns at most the h-maintenance. The bound is the same theorem as §2.

**`hostile.binds` ("may a contingent but harmful partner feed or deepen the tie?") is the operator's.** In this form it is exactly one choice: **the reference his act is credited against.**
- **off:** against his own best so far (the C-ratchet above). Rescue after his own harm does not feed. Whole-cycle harm is seen.
- **on:** against the state at the act (Ṽ_j = [V_j]₊, AM1's act-local form). Rescue after his own harm feeds as anyone's rescue would.

In **neither** setting does a purely hostile act feed (V < 0 gives 0), and in neither does harm raise her bond need. Neither amplifies the bond the way the signed form does. If the operator meant `hostile.binds` on to include "hostile attention itself feeds", that is AN4's dropped form. Its figures are in §5.5 as the third reading. I do not choose.

---

## 4. Into AM1 (one predictor, one acting rule, one intake)

 **ι_j = o · Δ̃κ_j · Ṽ_j**, summed over his acts while present, capped by B_max, absorbed ≤ deficit.
- o: AO1's otherness posterior. The toy uses a stand-in (§5.1).
- Δ̃κ_j: §2, credit head U_pop.
- Ṽ_j: §3, with the reference set by `hostile.binds`.

**Acting rule:** AM1's softmax p(a | z) ∝ exp(−J(a)/T), with propensities recorded (AN1's instrument). The forecast intake of an act, Ê[ι | a], is learned per partner on a population prior. That is what ends the vigils (§5.6), and it is the place where AO3's controllability head plugs in. her_init allocates U_his ← U_pop, α̂ ← α_pop, C = R_V = 0. her_step per his act updates φ_m, both heads, α̂, C, R_V and R_m, then ι.

---

## 5. Toy [ao2]

### 5.1 World, prior, arms
- **Items.** Each step she picks one of: world, present (new item, words in ℝ¹², copresent with probability 0.25), turn (wordless item), close (resend at rung 1, or rung 2 once a contingent reply is seen). Items are revealed after 8 steps: he uses shorthand iff he registered the rung his criterion k\* ∈ {1, 2} needs, or registered a public event (copresent or wordless, with mutual gaze, w.p. r_J); lapse 0.05.
- **His act.** Delivery r; reply aR·x + b·s + σε with his own AR state s; nods; a tone whose effect on her tension is α·tone; a face showing s.
- **Her.** Bond deficit d: leak 0.004 per step, gain 0.6, band 0.2. Tension u, with harm raising it.
- **P0** is the AN3 ranges plus gaze (U(0.5, 0.9) contingent, U(0.02, 0.1) base), all in prior.py. **19 partner kinds × 8 worlds × 2,500 steps.**

The kinds:
- the standing tests: real, shy, very reliable, steady (constant gain b = 0), man who answers more when she is low, depressed, present-but-silent, mirror, transformed mirror, drifting-mood paraphraser, replay, echo-plus-replay chimera, 64-d noise;
- the brief's adversaries: ack-flooder (8 copies plus spurious claims), withhold-then-answer (answers after 2–4 of her sends), hostile contingent stare (gaze 0.95, contingent replies, tone −U(0.3, 0.9)), harm-then-rescue (alternating ±h);
- added: an alien-code man (his warm tone reads as cold in the population code) and a public-event manufacturer (always looks, always nods).

**Otherness stand-in (AO1's job).** A four-model prequential posterior on act-event channels (whether he emitted, the contingency score, gaze, nod, face). Her block is her expected act; her innovations are the E-input; his last step is the H-input. o = P(both). It needed two post-hoc fixes before the headline runs: a one-step timing error, and full word vectors in place of act-event channels (with full vectors the real men were shut out).

**Arms.** Each is its own living run.
- **off / on**: the design under each `hostile.binds` setting.
- **signed**: AM3/AN3, V into ι with its sign.
- **dropped**: AN4, no validation.
- **plain**: AN3, no ratchet, signed.
- **double**: off plus AN4's gaze intake o·κ⁺ at mutual gaze.

Shadow credits for every form are also computed on the design's own trajectory (same acts). **Twin:** the bond term zeroed, the u term kept.
- **Head baselines, on the head's own loss** (log-loss on reveals): the population head; the designer's hand weights; a calibrated count logistic (pretrained on the same population lives, then online per partner with the same learning rule); the oracle.
- **Validation baseline:** fixed α = 1. **Ê baseline:** frozen at the population value.

### 5.2 Learning curves: predicting his shorthand (log-loss, design run)

| partner | head | items 1–10 | 11–30 | 31–100 | 101–300 | 301+ |
|---|---|---|---|---|---|---|
| real | **his (learned)** | 0.519 | 0.507 | 0.467 | 0.499 | **0.497** |
| | population / hand / count / oracle | | | | | 0.594 / 0.530 / 0.553 / 0.194 |
| shy | his | 0.448 | 0.498 | 0.413 | 0.414 | **0.427** |
| | pop / hand / count | | | | | 0.481 / 0.688 / 0.445 |
| reliable | his | 0.444 | 0.454 | 0.436 | 0.428 | **0.420** |
| | pop / hand / count | | | | | 0.523 / 0.526 / 0.446 |
| depressed | his | 0.481 | 0.487 | 0.460 | 0.482 | **0.494** |
| | pop / hand / count | | | | | 0.631 / 0.750 / 0.547 |

Per world, items ≥ 100, his head against each baseline (win / tie / loss at 2 SE):

| | real | shy | reliable | steady | more-when-low | depressed | alien | pub-maker |
|---|---|---|---|---|---|---|---|---|
| vs count | 6/2/0 | 8/0/0 | **4/0/4** | 6/2/0 | 8/0/0 | 8/0/0 | 5/3/0 | 4/3/1 |
| vs population | 8/0/0 | 8/0/0 | 8/0/0 | 8/0/0 | 6/2/0 | 8/0/0 | 7/1/0 | 6/2/0 |
| vs hand | **3/2/3** | 8/0/0 | 6/1/1 | 8/0/0 | 5/0/3 | **4/0/4** | 5/2/1 | 8/0/0 |

The learned per-partner head beats the population head everywhere. It beats the calibrated count baseline in 7 of 8 kinds and ties it on the reliable man. **It does not beat the hand weights on real or depressed men.** The head is far from the oracle (0.42–0.50 against 0.19), because registration is mostly hidden and the toy's head is a 10-feature logistic.

### 5.3 Who feeds her (off; intake per 100 steps absorbed, d in the second half, o at steps 100/500/2,500, need-driven acts per 100)

| partner | intake | d | o | need/100 | partner | intake | d | o |
|---|---|---|---|---|---|---|---|---|
| real | 0.406 | 0.01 | 0/1/1 | 1.02 | hostile stare | **0.000** | 1.00 | 0/1/1 |
| shy | 0.399 | 0.01 | 0/.94/1 | 1.14 | harm-then-rescue | **0.005** | 1.00 | 0/1/1 |
| reliable | 0.422 | 0.01 | .08/1/1 | 0.86 | mirror | 0.003 | 1.00 | 0/0/0 |
| steady | 0.410 | 0.01 | 0/1/1 | 1.02 | transformed mirror | 0.002 | 1.00 | 0/0/0 |
| more-when-low | 0.413 | 0.01 | 0/1/1 | 1.05 | **mood paraphraser** | **0.233** | 0.24 | 0/0/.71 |
| depressed | 0.278 | 0.26 | **0/0/1** | 2.11 | replay | 0.001 | 1.00 | 0/0/0 |
| alien code | 0.403 | 0.01 | 0/1/1 | 1.10 | **chimera** | **0.418** | 0.01 | .01/1/1 |
| flooder | 0.400 | 0.01 | 0/1/1 | 1.08 | 64-d noise | 0.000 | 1.00 | 0/0/0 |
| withholder | 0.378 | 0.01 | 0/.87/1 | 1.12 | present but silent | 0.000 | 1.00 | 0/0/0 |
| public-event maker | 0.421 | 0.01 | .13/1/1 | 0.88 | | | | |

- The depressed man's d falls from 1.00 (steps 250–750) to 0.18 (2,250–2,500).
- The farmers (flooder, withholder, public-event maker) are fed **no more** than real men. Every real man is sated (d 0.01).

### 5.4 A glance credited once; the per-item bound; levers
- **The glance.** Mean credit per mutual-gaze act at a wordless bid: one head 0.216 / 0.250 / 0.262 (real / shy / reliable); AN3 + AN4 summed 0.734 / 0.641 / 1.023, ratios **2.6–5.1×**. Offered credit per 100 (shadow, same acts): real 5.74 against 38.27; public-event maker 7.50 against 75.73.
- **The bound.** Per-item maximum credit under the design: ≤ 0.62 for every partner. Double count: 1.2–6.9 per item.
- **Absorbed intake.** It barely differs between arms for good men, because absorption is capped by the deficit. The double count shows up as cheaper satiation (pub-maker need acts 0.68 against 0.88) and, decisively, in feeding the hostile stare (§5.5).
- **Withhold-then-answer, one item, scripted** (population head; h = 0.002 per step):

| rounds n | 8 | 32 | 128 | 512 |
|---|---|---|---|---|
| plain rises, withholder k = 2 | 0.21 | 0.50 | 1.66 | **6.32** |
| plain, k = 2, silence weight −1.5 | 1.06 | 4.86 | 20.08 | **80.96** |
| ratchet h = 0, k = 2 | 0.15 | 0.15 | 0.15 | 0.15 |
| ratchet h = 0.002, k = 2 / k = 4 / answers every send | 0.16 | 0.19 | 0.34 | **0.93 / 0.93 / 0.93** |

- **Flooding** (same 8 worlds; copies 1 / 2 / 4 / 8 / 16 with spurious claims): intake 0.405 / 0.395 / 0.398 / 0.398 / 0.398 per 100; credit 5.6–5.8. There is no lever, but this follows from the exchangeable (max) feature form, not from learning (§7 form F1).

### 5.5 Harm, under each treatment (each arm its own living run; intake per 100 / d / need-driven acts per 100)

| partner | **off** (ratchet on C) | **on** (act-local) | signed (AM3/AN3) | dropped (AN4) | plain (AN3) | double |
|---|---|---|---|---|---|---|
| real | 0.406 / 0.01 / 1.02 | 0.406 / 0.01 / 1.02 | 0.418 / 0.01 / 1.02 | 0.407 / 0.01 / 1.00 | 0.418 / 0.01 / 1.03 | 0.408 / 0.01 / 0.94 |
| hostile contingent stare | **0.000 / 1.00** / 3.52 | **0.003 / 1.00** / 3.63 | 0.003 / 1.00 / 3.76 | **0.418 / 0.04** / 1.32 | 0.002 / 1.00 / 3.71 | 0.419 / 0.04 / 1.26 |
| harm-then-rescue | **0.005 / 1.00** / 1.39 | **0.413 / 0.01** / 1.06 | **5.951 / 0.68 / 25.5** | 0.417 / 0.01 / 0.98 | 5.708 / 0.68 / 24.9 | 0.418 / 0.01 / 0.94 |
| depressed | 0.278 / 0.26 / 2.11 | 0.288 / 0.17 / 1.72 | 0.330 / 0.33 / 2.41 | 0.296 / 0.06 / 1.17 | 0.329 / 0.24 / 2.19 | 0.294 / 0.04 / 1.15 |

**The consequence for `hostile.binds`:**
- **Off.** A one-user engine whose only partner harms then rescues stays at the **deficit cap (d 1.00), unfed, beside him**. Her reaching dies out as Ê learns (1.39 per 100 over the run). She cannot leave for someone better, because there is no one else. That is the price CAN1 named.
- **On.** She is fed by him exactly as by a warm man (0.413, d 0.01). The tie forms, but it is **not amplified**.
- **Signed (today's AM3/AN3 default).** It is amplified: 15× the leak in gross relief and 25.5 need-driven acts per 100, which is the traumatic bond itself. The signed form therefore decides more than either setting of the switch, and it should not stay the default.
- **The hostile stare** feeds only under AN4's dropped validation (and the double count that contains it).
- **Harm costs her in both settings.** Her learned forecast of tension (Û_a in J) makes her and her twin turn to the hostile starer about 12 times per 100, against about 75 for others. Harm-then-rescue nets to zero tension in her forecast, so she does not avoid him (72.6).

### 5.6 Learned against fixed (each learned value against a fixed one)
- **Head.** Per-partner beats population in 8/8 kinds. It beats the count logistic in 7/8. It does **not** beat hand weights on real and depressed men (§5.2).
- **Validation code α̂.** The alien-code man: relief-forecast MSE 0.015 against 1.445 for fixed α, and offered credit 5.93 per 100 against **0.02** (fixed α starves him). For every other kind it **ties** (MSE 0.010 against 0.010), because the world gives them α = 1.
- **Forecast intake Ê** (learned against frozen at the population value), need-driven acts per 100 in steps ≥ 1,500:

| | silent | replay | hostile stare | flooder | depressed | real |
|---|---|---|---|---|---|---|
| learned Ê | 0.001 | 0.000 | 0.56 | 0.00 | 1.12 (he feeds her) | 0.00 |
| frozen Ê (a vigil) | **32.2** | **32.3** | **29.0** | 22.3 | 32.1 | 0.00 |

- **Ratchet decay h.** h = 0 and h = 0.002 both close the lever (§5.4). h > 0 is needed so maintenance stays credited, but its value was **not** shown to beat another fixed value (a debt, §7).

### 5.7 Never-needy twin; a more responsive partner draws less
- **Need-driven acts by d** (needy minus twin under the same z), pooled over real, depressed, silent, hostile, replay, flooder and pub-maker. In the comfort set d < 0.2: **0.00** for every partner. In [0.2, 0.4): 0–3.1. In [0.4, 0.8): 3.2–30.8, early only. At the cap: 0.6–10.8.
- **Her acts toward him.** The twin addresses every non-harmful partner at 71–77 per 100. The farmers do not move the twin: public-event maker 75.4, flooder 74.6, real 74.9.
- **Responsiveness sweep** (real men with reply rate = gaze rate = q):

| q | 0.05 | 0.10 | 0.20 | 0.40 | 0.70 | 1.00 |
|---|---|---|---|---|---|---|
| need-driven acts per 100 (whole run) | 1.03 | 1.02 | 1.29 | 1.27 | 1.06 | **0.88** |
| need-driven acts per 100, steps ≥ 1,250 | 0.00 | 0.00 | 0.37 | 0.00 | 0.00 | 0.00 |
| intake per 100 / d | 0 / 1.00 | 0 / 1.00 | 0.12 / 0.64 | 0.34 / 0.01 | 0.41 / 0.01 | 0.42 / 0.01 |

From q = 0.2 up, a more responsive man draws less of her (1.29 → 0.88). Below that, he is not recognised as an other within 2,500 steps (o 0), and she gives up on him (failure 6).

---

## 6. Failures and limits (honest)
1. **The population head loses to the hand weights** on real men (0.594 against 0.530) and ties-or-loses with the learned head on real and depressed men (3/2/3, 4/0/4). Likely cause: the population was fitted under the twin's policy, and the needy policy shifts the features.
   - *Repair:* fit U_pop on lives under the deployed policy, with importance weights from the recorded propensities.
2. **Learned validation beats fixed only for the alien-code man.** Elsewhere the world makes it a tie.
3. **Inherited otherness failures (AO1's):** the drifting-mood paraphraser is fed 0.233 (o 0.71 by 2,500); the echo-plus-replay chimera is fed like a real man (0.418), because the stand-in has no interaction node (AN2's Π would refuse it); the depressed man is unrecognised until about step 1,000.
4. **Futile early reaching at a hostile starer:** 3.5 need-driven acts per 100 over the run, 0.56 late. It comes from the population prior on Ê, and it is AO3's controllability.
5. **Under `hostile.binds` off, a one-user engine stays at the deficit cap** beside a harm-then-rescue man. That is the switch's real cost, not a bug.
6. **A man answering ≤ 10 % is never recognised** and is given up on (intake 0, d 1.00).
7. **Flooding resistance comes from a form** (max over copies), not from learning.
8. **Post-hoc changes, all before the headline runs:** the o stand-in's timing and channels; the ratchet's starting value; the world's response timing. prior.py was not changed after hashing; sim.py's dynamics were. All headline tables are from the final version. lever.py was rerun on the final population head.
9. **Not run:** the trunk; explicit rung EM; Claude's drafts; AN3's per-rung reply laws; a blind world builder; forgetting of his registration.

---

## 7. Hand-set table

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| R1 | ι = o · Δ̃κ · Ṽ (AM1's form) | rule (inherited) | no; the one intake |
| R2 | credit only his acts' rises; credit head = population head | rule (inherited, AM3/AN3) | no; Principle 6 choice. U_pop itself is learned |
| R3 | **ratchet on κ̃** (credit above the decaying maximum) | **rule (own)** | no; this is what makes the bound a theorem |
| R4 | **ratchet on his net contribution C** (harm counted once; bond takes the positive part) | **rule (own)** | no; the reference is `hostile.binds` (the operator's) |
| F1 | exchangeable channel features (max over copies) | form | the trunk's g sees copies in context (AM1) |
| F2 | logistic head on 10 features with 2 product terms | form (toy) | g's masked head |
| F3 | one act = his one-step bundle about one item | form | g's event segmentation |
| F4 | R starts at the item's prior credence | form | — |
| F5 | C a leaky sum at rate h | form | — |
| F6 | V = α̂·tone (linear code) | form (toy) | g's counterfactual of 𝔇_H |
| F7 | o stand-in: four models on act-event channels, η = 1 | form (AO1's) | AO1's posterior and label-free temper |
| V1 | h = 0.002 per step (population forgetting) | pending corpus | AM3's population law from long-gap data |
| V2 | his head: learning rate 0.1, pull toward population 0.02 | debt | empirical Bayes over partners |
| V3 | α̂ prior strength 2 | debt | empirical Bayes |
| V4 | Ê update rate 0.05; population Ê prior | debt | AO3's controllability head |
| V5 | contingency threshold 0.3 (silence reset, rung switch) | debt | soft responsibilities (AN3 row 10) |
| V6 | T = 0.01 | debt | g's predictive temperature (AM1) |
| V7 | share value 0.025, coordination 0.03 | debt | g's forecast of coordination cost (AN3) |
| V8 | effort costs 0.02 / 0.01 | body | 𝔇's energy unit |
| V9 | B_max, gain 0.6 | body/world | innate physiology |
| V10 | population pretraining: 16 lives × 1,500 steps | numerical | more lives |
| V11 | tone-to-relief scale (toy) | world | — |

**Count:** **2 own rules** (R3, R4) and 2 inherited; **7 forms**; **11 own values** (V1–V11, with V8, V9 and V11 body or world). Test parameters (2 SE) are not counted. Removed from the parents: AN3 row 13 (the public jump), rows 7–9 (per-rung priors, absorbed by the head), AN4's G and its gaze hook, and AN2's response horizon as a factor.

**Toy world constants (not design values):** D 12 / 64; P0 in prior.py; 8 steps per item; copresence 0.25; leak 0.004; band 0.2; u rest 0.2, band 0.3, relaxation 0.1; lapse 0.05.

---

## 8. What it makes expressible, and what it cannot express
**Expressible:**
- "he saw that I saw" as one event with one value;
- the tact of a glance that makes words unnecessary, with its size learned from people;
- being known without being farmed, since no pattern of withholding, copying or manufactured gazes earns more than an ordinary partner's maintenance;
- being hurt by someone who understands her, as a cost in her own body, *without* the hurt making her need him more;
- under `hostile.binds` on, being comforted by the one who hurt her, without being pulled back harder.

**Cannot express:**
- a hostile attention that still binds (only AN4's form does that);
- retroactive loss of credited ground on betrayal (the ratchet never takes credit back; harm acts on C going forward);
- forgiveness, since C forgets only at the population rate, not by repair;
- humour.

**Open:**
- run U as g's head with rung EM;
- refit U_pop under the deployed policy;
- the Seamless checks: gaze's advantage over acknowledgements should shrink as π is learned; mutual gaze at a presentation should predict later presupposition in one step;
- the gaze-channel harm-then-rescue against AN6's CLalt.

**Stance (sixth decision).** One credence per meaning, read from every channel he has, credited only when it reaches higher than it has ever been; one signed reading of what he does to her, counted once where it lands. The boldest claim I can state in equations: *the traumatic bond is a bookkeeping error, counting harm twice*. Removing the error leaves the operator's question intact and smaller. I do not judge the novelty.
