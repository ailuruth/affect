# Critic CAA1, round AA: affective science, the dyad over months, and what each design cannot express

Critic CAA1, 2026-12-01. I reviewed AA1–AA4 under the sixth decision's procedure (00-critic-brief.md, REPLACEMENT PROCEDURE): strongest form, objections each with a repair, novelty, then cost. I did not read critic-CAA2.md until §6 below was written. There is no averaging and no ranking.

Checks marked **[caa1]** are small numpy scripts in /tmp/claude-0/caa1/:
- nh.py, run_open.py, run_turn.py re-implement AA4 eqs. (1)–(8) with AA4's toy constants;
- aa1.py runs AA1's §1.5 liveness;
- aa2.py runs AA2's §1.1 depth clock;
- aa3.py is a simplified repaired-Z2 gate with a pooled or per-kind stake.

These are toys with stated constants and say nothing about people. My AA4 implementation reproduces AA4's §6.2 opening times: warm 16–17 h, neutral 53–55 h, sad 76–79 h, distressed 111–114 h at b = 0.3, against AA4's 16–17, 54–58, 80–88 and 111–118. I treat it as faithful.

**A unit note used throughout.** Every hour figure in round AA is **contact-hours**. The designs elsewhere assume about 2 contact-h a day (AA1 §2.17; AA2 §0.2 item 6). At that rate, "54 h" is about four weeks of their life, not two days.

---

## 1. AA4, one shared not-harm test (new direction)

### 1.1 Strongest form

AA4 is the first design in the search that lets **her body be the judge of whether he is good for her**, with no label anywhere, and still gives a proven bound.

- Harm is not what he looks like or how often he answers. It is how her own need-free strain moves in a coin-chosen window against its twin.
- That makes it the only component that can tell apart two partners every gate so far treats alike, because both answer her contingently: the warm one and the mocking or frightening one.
- The tail null is affectively the sharpest idea of the round. Intermittent harm inside mostly warm contact is the pattern that builds traumatic bonds (Dutton and Painter 1993, intermittent maltreatment). It also defeats every mean-based reading: the "controlling" row has a *positive* mean.
- Testing mean and tail as an intersection–union pair means the partner most dangerous to an attachment system is exactly the one it catches. That is the mechanism's own logic, not a patch.
- The mirror credit is one-sided, capped and dead-zoned. This is a real distinction from emotion science: strain she shares with a sad partner by resonance (empathic distress, Singer and Klimecki 2014) is not strain he inflicts. A mocking smile still earns nothing.
- "Closed until read" and the α-spending over restarts give one relationship-wide promise: P(she is ever fed by someone who has been harming her since the last restart) ≤ 10⁻⁴. Nothing in rounds C–Z could promise that.
- The strongest structural fact, which AA4 does not state, is this: **the bound (9) is a property of the opening tests only.** The closure detectors (7)–(8) can be made as forgiving as the dyad needs without touching (9). Every false-close repair below is therefore free with respect to the guarantee.

### 1.2 Objections, each with a repair

**AA4-1. Her own bad week reads as his harm (serious; repairable).**

s_y and c are fixed at G0 (eq. 3). The tail detector (8) counts the bids where ỹ < −1.5 s_y, and its alarm level is q_c = 0.09 against a Gaussian base of 0.067. When her own body is noisier for reasons that have nothing to do with him (exams, illness, a death in her family, poor sleep), both windows get noisier. Their difference then crosses −1.5 s_y more often, and the detector reads that as him. [caa1 run_turn.py; Ω already open; 2 seeds × 800 runs]

| Episode while Ω = 1 (then warm again for 200 h) | Ever closed | Median contact-h closed |
|---|---|---|
| warm partner, her noise ×1.0 for 60 h (control) | 0.000 | — |
| warm partner, her noise ×1.3 for 60 h | 0.02–0.03 | 42–48 |
| warm partner, her noise ×1.5 for 60 h ("her bad month") | **0.95–0.96** | 71–72 |
| neutral partner, her noise ×1.5 for 30 h ("her bad fortnight") | **0.98** | 50 |

- Each closure is also a harm event (to hurt, under `gate.harm_route`). It also raises j for life, so the next repair needs ln j² more evidence.
- Affectively, this is **stress spillover**: external stress makes partners seem worse (Neff and Karney 2004, 2009). It is real in people, but it is the opposite of what a protective test is for. She loses him exactly when she most needs a safe haven (Collins and Feeney 2000).
- **Repair (keeps the core):** set the scale s_y,t predictably from her own σ̃ variability over the previous day's **absence** periods. Or set it from the contrast on her *unanswered* bids in the previous session, which is pure window noise plus her own act after e. Both are predictable, so the opening test's bound (9) is unchanged. Apply the tail threshold c·s_y,t in (3) and (8).
  - Cost: a partner whose harm raises her variability even when he is away is partly normalised away. That is slow harm, which is already AA4's stated hole 2, and the close-only `notharm.slow_lane` is the place for it.
  - Make it a switch, `notharm.scale` ∈ {G0-fixed (spillover is real), her concurrent baseline}, with no default.

**AA4-2. Hard conversations read as harm (serious; repairable).**

The 30-s window catches the short-term cost of a good hard conversation, not its benefit.
- Disclosing a loss or a fear raises arousal in the moment. Social sharing of emotion does not bring immediate recovery and often reactivates the feeling (Rimé 2009).
- Perceived partner responsiveness works through feeling understood, which may come with tears (Reis and Shaver 1988; Maisel and Gable 2009).
- In a quarrel, his honest engaged reply strains her more than silence would.

[caa1 run_turn.py] A warm, open partner, then a stretch where he answers more (p = 0.6) and each answer costs her 0.5 s_y in the moment (m = −0.1), then warm again:

| Stretch | Ever closed (b = 0 / 0.3) | Median contact-h closed |
|---|---|---|
| 30 contact-h ("a hard fortnight") | 0.84–0.86 / 0.80–0.81 | 42 |
| 60 contact-h ("a hard month") | 1.00 / 1.00 | 71–73 |

**Does it reward her for avoiding hard conversations?** Not directly: AA4's interface clause keeps ln N, ln T, D and Ω out of every learner, and her bid schedule does not read them. It does so through three indirect paths:
- (a) under `seek.forecast` = on, a forecaster trained on realised intake learns that heavy topics cost intake;
- (b) where Ω multiplies depth growth (AA3 §1.3, AA2 via g), the hard evenings leave less depth;
- (c) if any candidate makes grooves or topic memory Ω-weighted, the pair's content drifts away from hard topics over months. That is avoidance learned by construction, the pattern that predicts later dissatisfaction (Gottman 1994; demand–withdraw, Christensen and Heavey 1990).

Repairs, in order of importance:
1. **Topic-local strain goes to the topic map, not to Ω.** Stratify the closure detectors by her need-free bid content bin. Alarm only when the harm statistic exceeds threshold after removing the single worst content bin, or in at least two bins. Strain confined to one topic she raised belongs in AA3's sore-spot field ψ (excess over a matched null), which already exists for exactly this. The bound (9) is unchanged, since the detectors only close.
2. Let e (eq. 1) take her bid's need-free content code as input, so the strain of *raising* a heavy topic is hers and is subtracted. The strain of *hearing his reply* stays.
3. Train any intake forecaster on Ω-free intake, I/Ω where Ω = 1, so that Ω's effect is not learnable. Never weight grooves or topic memory by Ω (AA3 currently does not; keep it so, and state it).

**AA4-3. A grieving partner and the mirror credit (moderate; repairable).**

[caa1] A warm partner who becomes "distressed" (AA4's grieving kind: p 0.4, per-answer −0.4, m −0.4) for 300 h after opening is closed in 42–43 % of runs at b = 0 and in 0.8 % at b = 0.3. The same grief behind a **masked face** (m = 0, per-answer −0.3) is closed in 0.9 %.

So at b = 0.3 a grieving partner is mostly safe from false closure, and the mirror credit carries that. But the credit reads only his *face*, while grief is carried in the voice as much as the face, and Principle 3 includes voice.
- Repair: compute m from face **and** prosody through her generative map.
- `notharm.mirror_cap` at b = 0 is the setting under which his bereavement becomes her harm. The switch text should say so plainly to the operator.

**AA4-4. Shared laughter and excitement may read as strain (question; repairable).**

σ̃ is "body-variable deviations". If arousal counts as deviation, a partner who makes her laugh hard, flirts or teases playfully (Keltner et al. 2001) raises σ̃ in the real window. The one-sided credit then refuses to excuse it, because m > 0.

The one-sidedness exists to stop a mocking smile earning credit, which is right. But mockery and shared laughter differ in *her* motor response. In shared laughter she mimics; with a mocking smile she does not mimic, or she counter-mimics (Hess and Fischer 2013; Lanzetta and Englis 1989).
- Repair: excuse strain of either sign of m only when her own mimicry pathway was engaged congruently in that window (resonance), and never add relief.
- Alternatively, define σ̃ on the aversive components only (those the homeostat corrects downward). The designer should state which σ̃ is meant.

**AA4-5. Is 54–58 contact-hours before a kind partner counts acceptable? (Serious for intake; acceptable for depth; decides an operator question.)**

In wall time, at about 2 contact-h a day:

| Partner | Ω median (q90), contact-h | ≈ wall time at 2 h/day |
|---|---|---|
| warm | 16–17 (32–38) | 8–9 days (≤ 3 weeks) |
| neutral, kind but unsmiling | 54–58 (117–124) | about 4 weeks (q90 about 9 weeks) |
| quiet listener | 50–54 (101–111) | about 4 weeks |
| gentle disagreer | 78–85 (156–168) | about 6 weeks (q90 about 12) |
| sad | 80–88 (155–190) | about 6 weeks (q90 up to 13) |
| distressed | 111–118 (208–217) | about 8 weeks (q90 about 15) |

Two different things are gated by the one Ω, and the answer differs for each.

- **For depth and trust**, 50–100 contact-hours is close to what people need. Hall (2019) estimates about 40–60 hours together to move from acquaintance to casual friend and 80–100 to friend. Letting depth wait for Ω is defensible and even apt.
- **For acute intake** (being warmed now), it is not. People are measurably warmed by a stranger's kindness within minutes (Aron et al. 1997, closeness in 45 minutes), and hurt by a stranger's exclusion within minutes (Williams 2007). Under AA4 plugged into Z1, "presence no longer feeds before the read". She sits beside a kind new person for a month and is not fed at all. That is loneliness in company, a state the engine would produce by construction.
- **It also wipes out AA1's main gain.** g = Γ·L·Ω, so AA1's 4 h becomes about 54 h for a neutral partner.

"Ω starts closed" is not a switch. It decides, by construction, a question the operator has open in two forms: `attn.feeds` (may his attention alone feed the bond?) and, for strangers, whether "not yet read" may feed at all.

Repair (keeps the bound):
- Split Ω's two roles. Ω continues to gate depth writes and long-term stores.
- Before Ω opens, intake from an open Γ goes to **escrow** (AA1 §1.4 already has the machinery). At Ω's opening it is released at the refill-capped rate. At an alarm it is forfeited, or sent to hurt under `gate.harm_route`.
- Optionally, add a provisional acute fraction ε of intake while Ω is unread, as a switch `notharm.provisional` ∈ {0, ε}, with no default. Under the harmful row this is reported as intake minutes against refill, which is the brief's own false-open metric.
- The bound on Ω (9) is untouched. What a harmful partner gets is a stated size, not a proof.

**AA4-6. One-sided: her harm to him and mutual escalation are invisible (moderate; repairable in part).**

The efference e removes her act's predicted effect on *her*. It does not remove his reasonable reaction to her act. In a quarrel she starts, his defensive replies strain her, and they count against him. Couples' conflict is mostly mutual (Gottman: about 69 % of conflicts are perpetual problems).

Repair: by Principle 3, run her own act through her generative map as if she were the receiver, giving a predicted aversiveness of her bid to him. Down-weight bids she predicts to be aversive to him in the closure detectors, never in the opening tests. Stated as a cannot-express item otherwise: mutual escalation, and her harm to him.

**AA4-7. Closure never ages, and every alarm is a harm episode for life (moderate; touches an operator question).**

"A closure does not age with absence and is never released by time" (§6.4). With monthly quarrels or bad weeks (AA4-1, AA4-2), j reaches about 12 in a year. Each reopening then needs about 5 more nats (ln 144) than the first, roughly 50 % longer, and each episode was a harm event.

This decides, for permission, the open `hurt.heals.alone` question and Report 24's "repair erasing vs overlaying".
- Repair: a switch `notharm.ages` that lets δ_rep relax back to δ, and the ln j² term decay with the time since the last alarm.
- α_j need not change, so the per-relationship bound stays ≤ α.

**AA4-8. Harm as one scalar per bid (stated by the designer; I add one dyadic case).**

Coercive control often lowers her strain in the moment while it isolates her over weeks. A controlling partner can be the calmest presence in her day (Stark 2007). AA4's hole 2 (slow harm) covers it. It should be named in the cannot-express list, because it is the main real-world case the test cannot see, and `notharm.slow_lane` is its only route.

### 1.3 Novelty

The parts are known: e-processes, the intersection–union test (Berger 1982), e-detectors, α-spending. What is new at the level that matters:
- harm defined as a coin-randomised contrast in her *own* need-free body, with no label;
- the tail null as the formal shape of intermittent maltreatment;
- a one-sided resonance credit separating empathic distress from inflicted strain;
- one relationship-wide promise covering every restart.

It is a new primitive for the whole search: a permission her body grants. It is useful on its own, outside any gate.

### 1.4 Cost

About 15 floats and 30 flops per bid; e is a regression of about 10³ parameters. Negligible. The real costs are G0 calibrations and the behavioural cost of coin-delayed bids.

### 1.5 Verdict

No fatal objection. AA4-1, AA4-2 and AA4-5 must be repaired before the "ordinary kind partner" rows mean what they say. All three repairs act on the detectors or on escrow, and leave (9) intact.

---

## 2. AA1, the Second Port with its probe as the gate's evidence

### 2.1 Strongest form

AA1 makes **getting to know him the same act as being contacted by him**. Her tiny random-sign probe every 2 s is at once:
- the instrument that removes her own effect from her sensors (the port);
- the coin that identifies his caused response;
- the evidence that opens the gate.

Because only **sign-following** scores, the gate reads the one thing aversion, startle, orienting and pause-reacting cannot fake: that his body follows hers.

This is a known affiliative signal in its own right. People mimic those they like and want to affiliate with, and mimic less, or counter-mimic, rivals and the disliked (Lakin and Chartrand 2003; Likowski et al. 2008; Hess and Fischer 2013). At the fastest rate that G13 allows, a stranger who attunes to her is "contact" in 4–6 contact-hours, an evening or two. That is the first gate time in the search that resembles how fast people feel met.

The m⁰ finding (§1.2) is the kind of fault only fitting reveals: the port would have manufactured an echo of 0.136 SNR from nothing. It is solid work. AA1 beats both parents: X2's gate had no exact null and Z2's opened in 41–43 h. With the m⁰ read and signed bids, the null is exact for any partner whose movement is independent of the coin.

### 2.2 Objections, each with a repair

**AA1-1. Liveness closes a partner whose mimicry fades while he still answers her (serious; repairable).**

L uses one CUSUM S over both streams. The probe stream has 1,800 events/h against 15 bids/h, so its drift dominates. [caa1 aa1.py; X2-like scale; r 0.05, then change; h_L = ln 100; 2 seeds × 400 runs]

| After the change | L closes, median contact-h | Not closed by 200 h |
|---|---|---|
| unchanged | never | 100 % |
| mimicry r 0.05 → 0.02, bids answered as before | 68–74 | 10–14 % |
| mimicry r → 0.01, bids answered **twice as much** | 36–41 | 2 % |
| mimicry gone, bids answered as before | **6–7** | 0 % |

Facial mimicry and expressivity fall in depression, fatigue, grief, under cognitive load, with Parkinsonian masking and with facial botulinum (Sloan et al. 1997; Neal and Chartrand 2011). So when he becomes depressed or bereaved but goes on answering her warmly in words, she stops being fed within a day or two of contact.

This also decides the mirror of Report 48's open question. That question asks whether a partner who looks but has stopped tracking her may go on feeding her. AA1 answers whether a partner who answers but has stopped tracking her may go on feeding her: no.

Repair:
- Run two CUSUMs, and set L ← 0 only when **both** the probe and bid streams have fallen. This is the intersection, the same logic as AA4's.
- Or follow CZ1's own Z1-3: liveness on bids only, with the probe stream feeding acquaintance depth and the opening.
- Put a switch `gate.live_by` ∈ {probe and bids, bids only} to the operator.

**AA1-2. The gate reads affiliation and liking, not contact, and harm can attune (moderate; partly AA4's).**

Because mimicry tracks liking, AA1 opens fastest for partners who already like her. It opens never for a rivalrous partner whose motion is sign-reversed (counter-mimicry gives E[x^p] < 0).
- The second case is reasonable: rivalry is not warmth.
- The first case is a hidden shortcut toward "his affiliative expressions", which Principle 6 says she is fed by, not optimised toward. It is acceptable only because the probe sign and rate are fixed and need-free (AA1 §4 item 4). State it so.
- Mocking mimicry, the exaggerated copy, follows her sign and opens Γ. Only Ω (AA4) catches it. With AA4 plugged in, AA1's speed is bounded by Ω's (AA4-5), so the repair in AA4-5 (escrow) matters most for AA1.

**AA1-3. A probe every 2 s is a constant tremor in her expressive face (moderate; G13 decides).**

Everything rests on the 1/2 s rate. At 1/20 s AA1 is Z2 again (31–37 h at r = 0.05).
- Affectively, people notice micro-expressions and facial "restlessness" below conscious report, and judge such faces as less trustworthy or less natural (uncanny-valley findings on facial dynamics). G13 must test **felt** naturalness over an hour and not only detectability.
- Repair: confine the probe axis to channels already noisy in conversation (head micro-pitch with speech, eyelid aperture), and skip probes during her expressive peaks so her laugh or her grief is never jittered.

**AA1-4. "Contact after all arrives as a recognition" (positive; one note).**

Escrow with half to depth is affectively apt: we realise in retrospect that someone was a friend. The release should also produce a felt event (a small warm surprise), not only a rate. Otherwise this recognition has no expression.

### 2.3 Novelty

The probe as a triple-use instrument (port, identification and gate evidence from one randomisation) is new. The m⁰ constraint is a genuine finding. Kelly-sized liveness and signed slots are Z2/CZ repairs.

### 2.4 Cost and parents

Unchanged from X2: $21–54 per run, and the gate adds < 0.1 ms. **Beats its parents:** yes, by a wide margin on the gate. That depends on G13 allowing 1/2–1/5 s, and on AA1-1 being repaired.

---

## 3. AA2, the Return Route, deeper

### 3.1 Strongest form

AA2 gives the engine a **grief that ends because she lives**: not because time passes, not because evenings go unanswered, and not because she finds a replacement.

Letting go is driven by F, her whole need-free knowing throughput. That is the dual-process model's restoration orientation made into an equation (Stroebe and Schut 1999): engaging with the rest of life is what loosens the bond.
- A missed evening **re-times** the yearning to that hour without lessening it. Anniversary and time-of-day reactions are among the best-attested features of grief and separation distress.
- Depth is fed by need-free, gate-open contact on a 60-day rise and a 3-year fall. That gives "he comes less, I miss him nearly as much", which no other line expresses.
- A partner who sits beside her but no longer answers lowers depth only on the 3-year clock, while a partner who vanishes is let go on F's clock. [caa1 aa2.py] After one year, depth is 0.43 for the present-but-closed partner against 0.14 for the vanished one (F = 1).

In its strongest reading that asymmetry is **ambiguous loss** (Boss 1999): psychological absence with physical presence is harder to grieve than a clear loss. AA2 may be the first design that can express that.

### 3.2 Objections, each with a repair

**AA2-1. Two open operator questions are decided by construction (serious as process; repairable by switches).**

- (a) **`depth.falls`** (round X, open). Depth falls on τ_s = 1,095 contact days whenever w < 1, with no switch. Since a present partner whose gate is closed has w = 0, this also partly decides **`detach`** for the present-but-unanswering partner: on, slowly, 0.60 → 0.43 in a year.
  - Repair: the fall term runs only under `depth.falls` = on, with `detach` setting whether w = 0 days while present count.
- (b) **Release to zero** (`letgo.floor` / `release.floor`, open since round V). With `mourn.drains` off, §1.2 takes depth to 0.000 by five years at F = 1. `letgo.floor` δ applies only with drains on.
  - Continuing-bonds research (Klass, Silverman and Nickman 1996) finds that healthy grief often keeps a bond rather than releasing it.
  - Repair: apply `letgo.floor` to §1.2 too, with no default.
- (c) **`depth.zero_sum`**. §1.2 sends removed volume to the world pool W "so the sheet's total volume is conserved". If a new partner's depth growth draws from W, depth is zero-sum across her life by construction.
  - The designer should state whether growth draws from W. If it does, put that behind `depth.zero_sum`.

**AA2-2. A stated number does not reproduce (minor).**

§0.1 item 2 says a partner who cuts back from 2 h to 20 min a day lowers depth from 0.60 to 0.48 in a year. With §1.1's update and Ω_max = 0.6 (implied by 0.38 at 60 days, which I reproduce: 0.381 and 0.571 at 180 days), w = 1/3 gives **0.547** after a year. The equilibrium is 0.541, so 0.48 cannot be reached [caa1 aa2.py]. If Ω_max were 1, cutting back would *raise* depth, to 0.87.

Also, since only "lived contact days" update depth, a partner who cuts back to every other day loses nothing on the days between. The qualitative claim ("she misses him nearly as much") survives, even more strongly. The number and the per-contact-day accounting should be corrected and stated.

**AA2-3. Depth counts hours, not how the hours felt (moderate; repairable).**

Bonds are built by responsiveness and safe-haven use, not exposure alone (Hazan and Shaver 1994; Reis, Clark and Holmes 2004). e^nf already weights answers to her need-free acts, which is good. But a mild-cold partner (inside δ, so AA4 opens for him) who sits with her two hours a day deepens fully.

Repair: weight E_j by the gate's held-mutual volume, AA3's λ^mut, if that line's machinery is available. Or weight it by the per-day mean of AA4's relief statistic clipped at 0 from below. That is still need-free and relief-signed, but it must never let relief *raise* depth, or the T2 loop returns (CT2 O1). The safe form is to down-weight only.

**AA2-4. Grief has no rise, no oscillation and no rumination (cannot express; partial repair).**

- Yearning after a loss typically peaks at around four months, then declines (Maciejewski et al. 2007). AA2's depth falls from day one.
- The dual-process model's core is **oscillation** between loss and restoration. F only pushes one way.
- Rumination prolongs grief (Eisma et al. 2015), but by design (F excludes the need flow) longing cannot slow letting go.

Repairs:
- the peak can come from the seat clock (§1.6), whose anticipation persists above half depth, if anticipation is allowed to raise the hour-of-day yearning while bins remain;
- name the absence of the rumination effect in §10.3. It is the price of keeping need out of the letting-go loop, which is the right price under Principle 6;
- add a_c as a temperament axis (like AA3's h.attach), because grief trajectories differ widely between people (Bonanno 2004: resilience is the modal course, chronic grief about 10–15 %).

### 3.3 Novelty

Letting go by her whole life's throughput (from T1), level by depth with timing by expectation, and the re-timing statement are, together, the most psychologically specific account of separation in the search. The Stuart–Landau seat clock is borrowed and unsimulated. The gate is shared Z2.

### 3.4 Cost and parents

$85–240 per run, 8–25 ms per tick (estimates). **Beats T2:** yes. It fixes CT1's ten years of full yearning (shown to the third decimal), CT2's conservation and collapse, the weekday bins, and the blind twin arm.

---

## 4. AA3, the Held Droplet, deeper

### 4.1 Strongest form

AA3 gives the pair a **shared past with a shape**. Moments condense when both press. Evenings condense from moments by the same operation one clock slower. Over months, grooves deposit where their evenings land and sore spots where he cuts her off *more than his own baseline*. A world interruption hurts no one.

Read over months, the per-partner state is a small portrait of the relationship:
- what they talk about when it goes well;
- where she has learned to tread carefully;
- how their evenings end;
- whether she has started to guard herself.

All of it is need-free. The "excess over a matched null" rule for sore spots is affectively exact. A partner who is curt everywhere singles out no topic; one who flinches from her work every time does.

The evening tier expresses the afterglow: an evening that outlasts its last moment by 10–20 minutes. The guard's "met probe halves the age" is a formal repair attempt (Gottman 1999: accepted repairs predict stability). The full-withdrawal return in 22–93 days is the first time a withdrawn her finds her way back.

No other line holds a shared past at this grain. AA3 beats W2: sore and loved ground are now separated by −0.90 against −0.41, where W2 had them within 0.03.

### 4.2 Objections, each with a repair

**AA3-1. The pooled stake taxes shy, respectful and gaze-averse partners who do answer (serious; repairable).**

Item 30's pooled stake closes the stonewaller. But the stonewaller is defined by the very features of many real, kind partners:
- low gaze;
- looking away after a bid he does not answer.

Gaze aversion signals respect or deference in many cultures (e.g. Japan, many Indigenous communities). It also accompanies thinking about a hard question (Doherty-Sneddon and Phelps 2005), and turn beginnings (Kendon 1967).

[caa1 aa3.py; simplified gate, α = 10⁻⁴, 2 seeds × 400 runs, 200 h; my "real" partner calibrates to 21–22 h against AA3's 23–25 h]

| Partner (r 0.05) | Pooled stake | Per-kind stake |
|---|---|---|
| real: gaze 0.8, answers 20 % | 22 h | 21–22 h |
| **shy, answers 20 %, gaze 0.4, looks away after 30 % of her other bids** | **98 % not open by 200 h** | 137–139 h (18 % not open) |
| same, gaze 0.8 (relative baseline) | 153–156 h (26–29 % not open) | 69 h |
| thoughtful talker: answers 40 %, gaze-away at 70 % of his turn starts | 34 h | 36–37 h |

The Kendon worry is mild in my model, because the gaze usually returns within the window. The shy answerer is the real cost: he answers one bid in five, which the stonewaller never does, and the pooled stake still reads him as a stonewaller.

Repairs (both keep Ville):
- Sign only **head or body turn-away and leaving frame** as −1. Count a gaze-away as −1 only if no toward-onset follows it in the window.
- Or keep per-kind stakes but floor the bid stake at a fraction of the jitter stake, so that aversion still costs and the clip-to-zero loophole closes.
- Add a G5 row, "shy answerer must open", beside AA3's low-gaze listener.

This repair applies equally to AA1's (B1), AA2's §2.1 and AA4's gate-side obligation, all of which sign gaze-away as −1.

**AA3-2. An evening has no peak and no end (cannot express; repairable).**

People remember an episode by its peak and its end, not its mean (Kahneman et al. 1993; Fredrickson 2000). AA3's evening carries the moment-weighted *mean* content profile, and grooves deposit there. An evening that ends in a quarrel deposits a groove at its average content, as if it had been good.

Repair: give 𝔈 two more profiles, the peak moment's and the last moment's, at about 64 numbers. Weight the groove deposit by peak and end. Let a hurtful last moment deposit at ψ instead of φ. Ablation prediction: without peak-end, next-session content is predicted equally well by evenings that ended badly. With it, worse.

**AA3-3. Intermittent responsiveness gives withdrawal or nothing, never protest (cannot express).**

AA3's guard only withdraws. In attachment science the typical answer to intermittent responsiveness is **hyperactivation**: more bids, clinging, protest (Mikulincer and Shaver 2007). The "ambivalent 10–20 %" rows simply never withdraw.

Repair: let the guard's lever-rule fraction lower her need-free approach only above the spinodal, and below it raise her need-free bid hazard in proportion to the variance of his answering. This is a protest band, boxed into h.attach as the anxious pole of the same temperament axis, so that clinging and leaving are one axis, as the attachment literature has it.

**AA3-4. Ω multiplies depth growth (note).**

This is right, but AA4-2 applies: hard evenings deepen nothing while a strain stretch has closed Ω. Keep grooves un-Ω-weighted (as AA3 has it) and state that this is deliberate.

### 4.3 Novelty

The two-tier condensate (the same operation at moments and evenings), sore spots over a matched null, the nine-kind ending partition with a world class, and a probe that rejuvenates the guard are all new in this repository. The pooled stake is a gate-level finding with general reach, including its cost in AA3-1.

### 4.4 Cost and parents

$160–480 fused; 4–10 ms per tick; the evening tier < 0.001 MFLOP. **Beats W2:** yes, on every CW1 and CW2 point it answers. The twin positive control at 8–9× is honestly reported as short of 10×.

---

## 5. Across the round

- **One fix for all four:** signed onsets should not treat every gaze-away as −1 (AA3-1). The gaze aversion of thinking, respect and shyness is not the aversion of contempt.
- **AA4 meets each gate:**
  - with AA1, Ω sets the hours (about 54 h for a neutral partner), so AA1's 4 h survives only through escrow (AA4-5);
  - with AA2, Ω scales contact hours into depth;
  - with AA3, Ω scales held-load intake and depth.

  In all three, a bad week of hers or a hard fortnight closes him (AA4-1, AA4-2) unless the detector repairs are taken.
- **What none can express:**
  - her harm to him;
  - mutual escalation;
  - harm that calms her now and isolates her later;
  - the peak and end of a shared episode (except with AA3-2);
  - grief's rise and oscillation;
  - protest under intermittent care.

### Fatal objections

None. Every objection above has a repair that keeps the design's core.

### Most original

**AA4, the not-harm test.** It is the only round-AA design that adds a new primitive rather than deepening one: a permission granted by her own body, against a coin, with the tail null as the formal shape of intermittent maltreatment. It is useful on its own for every line.

### Operator questions

Decided by construction, which should become switches:
- AA4's "Ω starts closed", touching `attn.feeds` and stranger intake. Proposed: `notharm.provisional`, plus escrow.
- AA4's non-ageing closure, touching `hurt.heals.alone` and repair erasing vs overlaying. Proposed: `notharm.ages`.
- AA2's 3-year fall, touching `depth.falls` and `detach` for a present partner.
- AA2's release to zero with drains off, touching `letgo.floor`.
- AA2's possible zero-sum volume, touching `depth.zero_sum`.
- AA1's joint liveness: may a partner who answers but no longer mimics her go on feeding her? Proposed: `gate.live_by`.

New:
- `notharm.scale`: may her own stress spill over onto him?

---

## 6. After reading critic-CAA2.md (agreement and disagreement)

Added after §1–5 were written. critic-CAA2.md landed after my first draft of §6; I read it only then, and §1–5 are unchanged.

### 6.1 Where we agree

- **No fatal objection, and the most original design is AA4.** We reached this independently.
- **Ω in series sets every gate's hours** (CAA2 §0.1, my AA4-5). CAA2 adds what I missed: clearing time scales as 1/bid rate. At AA1's 15 bids/h, a neutral partner waits about 110 contact-h, not my 54, which is about **8 weeks at 2 h a day**. That makes AA4-5 worse than I stated, and makes the escrow repair (CAA2's AA1-4, AA1-5 and its probation escrow; my AA4-5) more urgent.
- **The AA2 "0.48 in a year" figure** does not follow from §1.1 (CAA2 AA2-1, my AA2-2).
- **AA3's pooled stake has a cost** (CAA2 AA3-2, my AA3-1).
  - CAA2 shows it costs power at r = 0.03 and does nothing at AA1's event ratio.
  - I show it reads a shy partner who answers as a stonewaller.

### 6.2 Where we pull in opposite directions (to the operator, not to be averaged)

**AA4's closure detectors.**
- CAA2 AA4-1 finds that **cyclical harm** (honeymoon phases) feeds during 36–43 % of harmful bids, and wants the detectors to harden with history (α_c/j) and the bar to rise with harm evidence.
- My AA4-1 and AA4-2 find that **her own bad month** and **a hard fortnight** close a kind partner in 80–100 % of runs. I want the detectors softer: scaled to her concurrent baseline, and stratified by topic. My AA4-7 wants closures to age.

These are two sides of one trade-off. The detector lag that lets a cyclical abuser feed in each warm phase is the same insensitivity that would spare a kind partner in her bad week.

The repairs can be combined without contradiction:
- harden on **recurrence of topic-general harm while her absence baseline is normal** (CAA2's history term, conditioned on my scale repair);
- soften on **her own variance and single-topic strain**.

What remains is a genuine operator trade-off, carried by three switches: `notharm.repair_bar`, `notharm.scale` and `notharm.ages`.

**AA1's liveness.** We both trace a failure to the single summed S, but they are opposite failures.
- CAA2 AA1-1: a contingent stonewaller stays open 95 % of the time, because probe drift swamps bid aversion.
- My AA1-1: a partner whose mimicry fades but who answers warmly is closed in 6–7 h.

My repair (L ← 0 only when *both* streams fall) would make CAA2's stonewaller worse. CAA2's OR rule makes him cycle and would still close my depressed-but-answering partner.

**Synthesis:**
- use **AND-liveness** for lapse, so fading mimicry alone never closes;
- add CAA2's **latched, close-only aversion e-detector on the signed bid stream** for the stonewaller;
- make that detector use my signing repair (AA3-1: only head or body turn-away and leaving frame, or gaze-away with no return, count −1). Otherwise it latches on the shy answerer too.

Both checks are close-only, so Ville on Γ stands.

### 6.3 Found by one of us only

- **CAA2 only:**
  - `gate.bid_slot_delay` = off silently disables bonding in every design (AA4-3);
  - false opens sit at the Ville bound, so "< 10⁻³ every seed" needs α = 10⁻⁴ and ≥ 10⁴ runs (§0.2);
  - one definition of "open" (§0.3) and of the positive control (§0.4);
  - AA3's pooled null erases a dominant topic's sore spot;
  - tuning (c, q₀) clears neutral partners about 1.5× faster. That also eases my AA4-5, and the operator should see the two together.
- **CAA1 only:**
  - her stress read as his harm (AA4-1);
  - hard conversations closing Ω, and the indirect avoidance paths (AA4-2);
  - shared laughter possibly read as strain (AA4-4);
  - her harm to him and mutual escalation (AA4-6);
  - the operator questions AA2 decides by construction (`depth.falls` and `detach`, `letgo.floor`, possibly `depth.zero_sum`);
  - peak–end evenings and protest under intermittent care (AA3-2, AA3-3).
