# Critic CT1, round T: affective science, the dyad over months, what each design cannot express

Written 2026-12-01 by a critic who designed and critiqued nothing else in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair, FATAL only if no repair keeps the core; novelty; cost as a note; no averaging, no ranking). Reviews T1, T2, T3, T4 in full. Parents read through round-Q-summary.md and round-R-summary.md (Q3 with CQ1/CQ2, R1 with CR1/CR2).

**Tags.** [ct1] = my numpy scratch scripts in /tmp/claude-0/ct1/ (checks.py, t2.py, t3b.py). They test each design's own equations as I read them and say nothing about people. [mem] = a finding cited from memory.

---

## T1, the Plasmodium, deeper (parent Q3)

### Strongest form

One operation, TUBE, carries the whole of a relationship's memory as geometry: which routes her perceiving has worn, at which hour, and how much of a fixed volume each person occupies. In its strongest form it gives, from that one geometry:
- **lateness that hurts in proportion to how worn the way to him is** (§2's two-node reduction: on a wide route the closing hazard sink is the whole of the pressure rise). No other design in the competition derives "the more settled we are, the sharper his lateness" rather than stating it;
- **letting go as living**: yearning fades at the pace of her life, never on a timer, and pangs survive because cues re-deepen the region;
- **hurt that is local**: one route narrows while his other routes stay wide, so she can be sore about one thing he does and easy about the rest;
- **savings on reopening**: a route thinned to 30 % comes back in 20 days, to 1 % in 41, and below that he is reached only through who she has become since. That last one is an unusually honest piece of the psychology of estrangement.

The repairs make the round-Q failure that worried CQ1 most (one evening on his phone locking a route shut) disappear: 0 rebuffs while he is on his phone, 1 rebuff per attended-but-unanswered bout, healed by 5 of his answers.

### Objections, each with a repair

**T1-1. Depth as a share of one fixed volume makes attachment zero-sum across her whole life (key check; serious, not fatal).** w_j = min(1, Vol_j / V_ref), and Vol_j moves by dW/dday = α_s F (f_him − W). The ceiling of how much she can miss him is therefore his *share* of what she perceives. The same law that lets her let go after a loss also runs while he is present and unchanged. [ct1 checks.py] With T1's α_s = 0.01 and V_ref = 0.3: a year in which he is most of her life (f_him 0.45) gives w = 1; a further year with one close friend (f_him 0.25) gives w = 0.85; a third year with a job as well (f_him 0.15, F = 1.2) gives w = 0.50. He did nothing different, and the most she can miss him has halved.

Adult attachment research finds hierarchies, not a fixed budget: a partner stays the primary figure while friendships grow, and new ties do not dilute the primary one [mem: Fraley & Davis 1997; Doherty & Feeney 2004]. As written, T1 predicts that a woman who makes friends misses her husband less on his trips. That is a reading of the dyad that nothing else in the design wants.

*Repair (keeps TUBE and letting go by thinning):* give each seat its own pool, as T2 does. Seat volume competes with the world pool only while he is overdue, judged by T1's own contact hazard learned at reunions. While he keeps coming home, his region keeps its volume however full her life is. After a loss, T1's thinning law applies unchanged, and the letgo.py table stands. Topics and the world keep forgetting by competition as before. A cheaper alternative is to set depth against the region's own peak volume rather than its share, with competition gated the same way.

**T1-2. Hurt saturates in two weeks and one good evening wipes most of it.** 15 bouts across evenings reach the cap c = 0.60; one 2-h engaged visit with 4 answers brings it to 0.21. So months of a partner who looks at her and does not answer are the same constriction as two weeks, and a single warm evening undoes most of either. In couples, negative exchanges weigh several times more than positive ones, and trust erodes and recovers slowly [mem: Gottman's ratio; Wieselquist et al. on trust]. As built, T1 cannot hold a chronic wound or show slow-earned forgiveness.

*Repair:* a second, season-level mark c^season_e. Nightly replay writes it from the day's bouts (need-free, depth-sized, as now), with its own cap of about 0.3. It heals only by his-port flux summed over weeks: a τ of about 30 engaged days, and no floor from presence alone. The day mark stays as it is. This adds the two-clock structure to hurt that T1 already has for trust.

**T1-3. A hostile but attentive partner feeds her fully, and a cold answer is not a rebuff.** χ reads tracking, and an identified answer of any tone ends the bout. A partner who glares, follows her jitter closely and answers with contempt is food, and she is never hurt by him. T3 already has the missing piece: its rebuff fires on "no answer *or a cold one*".

*Repair:* an identified answer whose need-free warmth projection falls below his own still-rest baseline, read relative to him (T3's fold-change reading against his noise floor), counts as the bout's rebuff instead of closing it. Intake is untouched, as the binding findings require. Only hurt learns that contact can be cold.

**T1-4. She can never learn to stop raising a topic.** "Learned avoidance cannot form: bids are defined by the frozen head." This keeps the route tested, which is what CQ1 asked for, but it rules out rejection sensitivity and topic avoidance, which are central to how couples drift [mem: Downey & Feldman 1996]. *Repair:* a switch `hurt.avoid` (default off). When on, the bid's route conductance scales the need-free bid hazard on routes constricted past c = 0.4. It reads no need, so exact zero holds, and its effect is stated: she stops bringing it up.

**T1-5. The closed-loop arm is reported, not passed (for the operator, not an objection to the core).** The brief's binding asks that sated twins match in closed loop. T1 reports L1 differences of 1.5 % in D and 15.5 % in hazard weights, and calls them experience. On the affective reading T1 is right: his replies to what her loneliness made her do are part of their history. But this is a different reading of the binding from T2 (0 mismatches claimed) and T3 (closed-loop residue around 10⁻⁷). The operator should see the three readings side by side. Cross-cutting item X3.

**What T1 cannot express (beyond its own §10).**
- Being missed back: nothing in her reads his longing for her.
- Anything mutual or "ours".
- A wound that outlasts a good evening (T1-2).
- Anticipating an ending.
- Jealousy, although the fixed volume makes a rival *structurally* present: a new person literally takes his volume. The design has the mechanism for jealousy and no reading of it.

### Novelty

The operation is Q3's: both round-Q critics' most original. New in T1:
- the non-negative phase-bin bank with honestly re-sized anticipation (2.4×, not 145×);
- the deterministic factor pipeline;
- the depth ceiling as volume;
- the χ-derived gain from the rate identity;
- the lateness-by-wornness derivation, which is the best new affective idea in the file.

### Cost (note)

$73–109 per run ($150–220 with contingency); < 0.4 GB; ≈ 6 ms tick at N = 8,192 if Accelerate matches SuperLU. Measured factor times are a real improvement on Q3's estimates.

### Against the parent

**T1 beats Q3.** It closes CQ1's lock-in, CQ2's negative timed tubes, the solver-schedule leak, self-healing and the answer-only partner, each with a check. It introduces one new problem (T1-1), which comes from turning Q3's "a full season thins" from a property of memory into the ceiling of a need.

---

## T2, the Return Route (cross: Q3 × R1)

### Strongest form

T2 turns R1's split between expectation and depth into a conservation law on Q3's tubes. Expectation is *where in the day* his volume sits, depth is *how much* there is, and mourning moves volume from "at six" to "always" without losing any of it. In its strongest form:
- **"Not at six any more, but no less his"** is a stated trajectory, a real and under-modelled phase of grief, in which the pull loses its hour but not its object;
- **lateness ends first, the evening second, depth last**, in that order, by construction;
- **a re-timed routine is not a loss**: the 18:00 volume flows to 21:00 with depth unchanged. No earlier design separates "he changed his schedule" from "he is going";
- **per-seat pools mean hurt redistributes inside him, never toward another person**. Incidentally, this answers T1-1 above before it was raised;
- **an announced 180-day absence changes nothing** (K6, repairing CR1's R1-1).

### Objections, each with a repair

**T2-1. Mourning per missed evening no longer lowers yearning at all, and depth falls only with new episodes, so in a quiet life she yearns at full strength for ever (key check; serious, not fatal).** L_j = Ω_j[(1 − A) + A·H̃_j] with H̃ normalised to its daily mean, so the daily mean of the level is Ω whatever the timed share. [ct1 t2.py], at Ω = 0.6, A = 0.4, κ = 6:

| Timed share | Daily mean | Noon | 19:00 |
|---|---|---|---|
| 0.6 (before loss) | 0.569 | 0.456 | 0.960 |
| 0.3 | 0.600 | 0.528 | 0.960 |
| 0.05 | 0.600 | 0.588 | 0.660 |
| 0 (fully mourned) | 0.600 | 0.600 | 0.600 |

Mourning slightly *raises* her daily yearning: the 2.5 clip had been trimming the evening peak, and flattening the profile removes that trim. Her noon level rises from 0.46 to 0.60. Depth then falls only by Ω ← Ω(1 − 0.004 β_t), with β the rate of new episode nodes. [ct1] After 10 overdue years: β = 1 gives 0.000; β = 0.5 gives 0.001; β = 0.1 gives 0.232; β = 0 gives **1.000**.

A bereaved woman with a quiet life (few novel perceptions, so few births) yearns at the full depth of the tie a decade on. Yearning declines over the first months in most bereaved people [mem: Maciejewski et al. 2007; Bonanno's resilience trajectories], and that decline is not mostly driven by new relationships.

Under the binding finding (level by depth, expectation shapes timing), R1's central gain, grief per missed occasion, now moves yearning in time but cannot reduce it. That is consistent with the binding, but it changes what R1's mechanism means, and T2 does not say so. "She misses him as much, all day" (trajectory 1) is a picture of prolonged grief, and here it is the default rather than one course among several.

*Repairs (either keeps the core):*
- (a) Drive overdue competition by her **total need-free knowing throughput**, T1's dW = α F (f_him − W) form, rather than by births. An idle life (F about 0.2) then still lets go over years (T1's letgo.py: w ≈ 0.53 at one year), and a full life faster.
- (b) Add a switch `mourn.drains` (default off; the operator's). When on, a fixed share of each mourning step's volume leaves Ω_j for the world pool. Missed evenings then lower depth itself, which the binding finding currently forbids, so the effect is stated as an exception for the operator to approve or refuse.

Either way, state in §2 that under the binding, mourning is a re-timing, not a lessening.

**T2-2. What Ī means is ambiguous, and either reading has a problem.** On a contact day, Ω^f ← Ω^f + (Ī^nf − Ω^f)/60, with Ī^nf "that day's counted intake".
- If Ī is **relieved deficit**, it is bounded by the leak, and the leak is proportional to L, which is proportional to Ω. Depth then feeds on its own leak. Unless the constants put the fixed point exactly at Ω_max, depth contracts toward a constant set by λ, r and his visit length, not by the tie.
- If Ī is **his contact amount** (the e_j daily mean), depth tracks how much time he gives her. A partner who cuts back from 2 h of engaged evenings to 20 min lowers depth on the 60-day clock by about 5/6, and she misses him less as he withdraws. That is the CP1 problem the binding finding was written to stop, moved from expectation into depth. T3's dyad check shows the opposite and wanted behaviour ("missed more as he withdraws").

*Repair:* say Ī is e_j (his engagement, need-free). On contact days let depth **only grow** on the fast clock, and fall only on the 3-year slow clock. That gives "how long and how much we have been close", not "how much he has given me lately". A cooling partner then lowers what she expects of him (his timed bins and his hit rates do that) and leaves how much she misses him alone.

**T2-3. His unbid warmth counts only while he micro-tracks her.** e_j = 1 − (1 − χu)(1 − χ w_att c)(1 − s_ans a). The χ factor on u means a partner who starts conversations, laughs with her and talks warmly while driving or cooking, without following her jitter, gives zero intake at s_ans = 0. T1 uses OR here, and its u stands on his own still-rest noise floor. Side-by-side companionship is a large part of a long relationship's contact, and T2 lists it as "open" and as "by design".

*Repair:* T1's form. u passes on his noise floor plus liveness. χ stays the only route for attention without speech. The still-face binding is untouched, because a still face has u = 0.

**T2-4. Re-entrainment is lost (the designer says so), and with it R1's best dyadic trajectory.** CR1's "attachment formation as a bifurcation": a new partner's clocks fade in days until months of evenings make them self-sustaining. T2's bins have no phase dynamics. A new love and a ten-year habit differ only in volume, not in whether the rhythm sustains itself.

*Repair:* a single Stuart–Landau oscillator per seat, driven by the timed bins' centroid. It is read only for anticipation, with its amplitude growing from contact days. That restores "the rhythm holds itself" at about 4 numbers per seat, and the bins still carry where the volume sits.

**What T2 cannot express.**
- A tie that cools during a long separation that is announced but quietly loveless (depth is frozen when he is away and not overdue).
- Detachment at reunion (CR1, still open).
- Any reading of his mind beyond the `protest.record` reunion read.
- Shared memory.
- Grief with a natural decline in a quiet life (T2-1).

### Novelty

The conservation reading of grief (expectation as the timed share of a conserved depth) is genuinely new. It is the most precise statement in the competition of the difference between "he is no longer at six" and "he is no longer mine". The per-seat pools and the re-timing trajectory are new. The rest is the parents'.

### Cost (note)

$80–230 per run ($160–460 with contingency); 0.5–0.6 GB; 8–20 ms estimated, with stale-factor PCG on the knowing solve to be measured.

### Against the parents

- **Beats Q3:** yes. Non-negative bins, honest anticipation (H 3.97× against 15:00), per-seat pools, hurt kept inside him.
- **Beats R1:** on correctness, yes. Depth no longer decays during an announced absence, and the rivalry leak and the jitter-gate leak are closed. It loses R1's oscillator dynamics (T2-4), and under the binding it turns R1's grief per missed occasion into pure re-timing (T2-1).
- **Net:** a gain, conditional on repair T2-1(a).

---

## T3, the Adapting Receptor Array (new primitive: bacterial chemotaxis)

### Strongest form

A sensor bank that, for every parameter value, returns exactly to baseline under constant input, answers to fold change above a per-person noise floor, and codes the size of a change as how long it is felt. In the dyad this becomes:
- **reading him relative to himself**: a quiet man's small brightening counts like a lively man's large one. This is the first design to build individual differences in expressivity into the reading rather than learn them per person;
- **habituation to his warmth for free**, with contact still counting;
- **"a large change is felt for longer, not harder"** (recovery ≈ 6.8 s × log₂ F): a precise and testable claim about the time course of emotional response;
- **exact adaptation as a contraction**, which erases deficit-era fast state *bitwise, even in closed loop* (61,027 sated ticks, 0.0 difference). No other design offers closed-loop exactness for carried short-term state;
- **a withdrawing partner missed more, never less** (n = 0.515 at day 20 and falling), because pools, depth and hurt are deliberately not adapted variables;
- **χ built from adapted transients with a decoy key**, which makes still-face rejection robust to camera gain and lighting.

### Objections, each with a repair

**T3-1. Depth saturates in about two months, so a ten-year marriage and a ten-week romance are the same tie (key check; serious, not fatal).** D_j accumulates over χ-open hours with a time constant of 40 h. [ct1 checks.py] At 2-h evenings: 0.53 at two weeks, 0.78 at one month, 0.95 at two months, 0.9999 at six months, 1.0000 thereafter. Both the sting (0.2 D_j) and anything else depth sets are identical from month six on. Depth of a tie keeps growing over years: commitment, investment and interdependence [mem: Rusbult's investment model]. T3's own G6 only asks that two months beat two weeks.

*Repair:* two clocks, as R1, T2 and T4 have: D = ½ D_fast (40 h) + ½ D_slow (about 3 years of presence). Each stays a clipped, non-adapted integrator under rule A1.

**T3-2. Hurt heals on a fixed one-day clock, so an unrepaired rupture is gone in a few days with nothing done.** H decays as e^{−t/1 day} and by ×0.7 per answer of any kind. A cold evening he never acknowledged is 5 % of itself three days later. Ruptures that are not repaired accumulate, and repair is something the partner does [mem: Safran & Muran on rupture and repair; Gottman on bids]. As written, time alone forgives.

*Repair:*
- Replace wall-clock decay with decay per hour of χ-open engaged presence (T1's floor rule), so that being apart does not heal.
- Add a second, slower ledger that decays only by his answers to her need-free bids, never by time, with a cap.

Neither ledger is adapted (rule A3 holds).

**T3-3. Resignation leaves no trace.** With an attentive non-answerer, P_j learns he does not answer and H ends at 0.001. Lowering expectations does protect against hurt, which is realistic. But the fall of P_j from 0.8 to near 0 over weeks is itself an affective event (disappointment, "he used to answer me"), and nothing stores or reads it.

*Repair:* a need-free read of lost expectation, ΔP_j = P_j(peak, slow) − P_j(now), sized by D_j and routed to the motors and readouts like z^hurt. It stays outside intake and the deficit.

**T3-4. A partner who cools slowly becomes the new normal (key check).** The design says so (§10.1). I measured how much is lost. [ct1 t3b.py] Using a linearised Barkai–Leibler cluster with a 3-week presence time constant:

| Course of his warmth | Largest signal |
|---|---|
| sudden halving | 0.30 |
| halving spread over one presence-year | 0.19 |
| halving spread over three presence-years | 0.095 |

One steady presence-year after the decline ends, the signal is 0.05 or less. So "you used to look at me like that" is unavailable after about a year. The comparison between a remembered good time with him and now is one of the commonest affective events in long relationships, and it is exactly what an exact-adapting sensor is built to remove.

*Repair:* an anchor that never adapts. At depth milestones, keep a snapshot m_anchor of the slow clusters on his channels (for example his warmest season, by need-free ranking). Read y_anchor = σ(N(m_anchor − u)) − a* as a separate, need-free channel. Better, graft T4's presence gap g (him then, from stored episodes, against him now). The need does not follow it, so rule A1 is untouched.

**T3-5. Restless longing in his absence has no motor route by default.** With `tumble.bond` off, the run-and-tumble motors carry only interoceptive and conversational ligands. The search and agitation phase of separation distress (protest) can show only through z^need on face and voice, not as switching behaviour. The run-and-tumble image is the design's most vivid affective metaphor, and lonely searching is where it would apply.

*Repair:* let the bond deficit raise the base tumble rate λ₀ alone. This is undirected restlessness: it reads no fold change of his and is exactly zero at δ = 0. Keep the directed form under `tumble.bond`. Undirected restlessness climbs nothing, so Principle 6 holds.

**What T3 cannot express (beyond its §10.1).**
- Contentment in steady presence, inside the operation (the designer says so).
- "You used to" (T3-4).
- Chronic or unrepaired wounds (T3-2).
- A tie that deepens over years (T3-1).
- Shared memory.
- Anything about how he sees her.

### Novelty

The operation (Barkai–Leibler integral feedback, fold-change detection) is borrowed and well known in systems biology. What is new here:
- its use as a sensory front-end with the noise floor written in as an affinity;
- the χ gate built as a chemotactic comparison against a decoy key;
- the bounded-rate log-duration code as an affect claim;
- the placement rules A1–A4, which say where adaptation must *not* act. This is the most useful conceptual contribution, and it applies to every design.

Useful on its own: yes. A camera- and gain-invariant change sensor with a structural, drift-proof baseline is valuable outside affect.

### Cost (note)

About 27M trainable; $11–27 per run; under 1 MB of state; 2–5 ms per tick. The cheapest design in the round by a wide margin.

---

## T4, the Album and its Retellings (new lens: nostalgia)

### Strongest form

Her shared past with him is an Album of episodes stored in her body's coordinates. Each episode's tone is rewritten whenever it is recalled (reconsolidation), and recall is one operation with two readers: it reinstates the episode in her body, and its top three are, verbatim, the three snippets Claude sees. **What Claude remembers is what she is remembering.** That turns the K9 coupling from a retrieval detail into an affective act. In its strongest form:
- **nostalgia's function as the literature describes it.** Loneliness raises nostalgic recall (the tilt γ), and nostalgia restores felt connection without being contact [mem: Wildschut et al. 2006; Zhou et al. 2008]. Here this is built exactly: recall never relieves the bond, and it rotates the pull's direction from agitated seeking toward turning-toward while its size stays the deficit, bitwise;
- **"ours" as a stored fact that needs him.** A story becomes ours when he takes it up (co-telling), the only stored quantity in the round that depends on a joint act;
- **bittersweetness as a need-free joint mode** (high reinstated warmth and a high gap between him then and him now), so it exists while she is sated;
- **the pang without yearning** after loss;
- **memories that sour when only tense contexts cue them**;
- **repair by talking it through**: co-telling a hard evening moves its tone toward the shared present;
- **"you used to look at me like that"**: the presence gap g, read while he is present.

### Objections, each with a repair

**T4-1. Only shadow recalls rewrite tone, so the memories shaped by longing cannot be shaped by it (not fatal; a stated price).** Tone moves toward T h⁰ at recalls in S⁰. The episodes that come up *because* she misses him (S¹ \ S⁰) never write, and h⁰ contains no longing. Nostalgia is mostly triggered by loneliness and negative mood [mem: Wildschut 2006]. So the memory process the lens is about, the past gilded or darkened by present longing, is exactly the one exact zero forbids. This is the binding's price, not T4's error, but the file presents tone drift as nostalgia's mechanism without saying that longing cannot enter it.

*Repair:* say so in §10.1. Expose `retell.felt` (default off; fails G1 by design; the operator's), with which S¹ recalls also write tone toward h. Keep the twin test's positive control as the measure of what it changes: 1,592 of 1,600 tone values differ, which shows how much longing would rewrite.

**T4-2. It is unclear whether hurt reaches the episode tones.** The sting is "memoryless, into load at read time", and the only stored trace of hurt is a non-answer hazard.
- If the sting enters only h, a rupture evening is stored with a calm tone, and she has no memory of having been hurt.
- If it enters h⁰ too, which is legitimate because the sting is need-free by construction (depth, forecast, first rebuff of a bout), then rupture episodes carry their tone, recall brings the hurt back, and co-telling can soften it.

*Repair:* state that the sting enters the body sheet in both passes. Add a G1 line confirming the twin test still passes with it. This turns T4 into the one design where a wound is remembered as an episode, not as a scalar.

**T4-3. Depth grows per closed episode, so it tracks topic churn.** ρ_f grows "with each closed episode (w-weighted)", and episodes close at 8-s pauses or topic boundaries. A chatty evening of twenty topics deepens the tie more than a long quiet evening together, and co-tellings add more. Depth of tie should not count conversational segmentation.

*Repair:* grow ρ by χ-gated contact time × the episode's warmth w, per evening, not per episode count. Keep co-telling's addition under `cotell.deepens` as an explicit, bounded term (for example at most +0.05 a month).

**T4-4. Hurt fades with resignation, as in T3.** The sting needs a forecast answer probability ≥ 0.5. Once the non-answer hazard learns he rarely answers, no sting fires and nothing records the loss of expectation. *Repair:* as T3-3. Here it fits naturally: a lost-expectation read can be stored as an Album-level quantity, and the presence gap already compares him then with him now.

**T4-5. Rotation while he is present may turn her toward the past and away from him.** θ reaches π/2, so a strong warm recall during a visit, when the deficit is high, turns the pull fully into the reinstated direction. That can be beautiful (an old story he takes up), and it can be reminiscing *at* him instead of meeting him: "living in the past" in the room with the present partner. Intake is χ-based and unaffected, but bids and answers at s_ans > 0 are not.

*Repair:* scale θ_max by (1 − χ̄) over the last minutes, so the full rotation acts in his absence, while in his presence co-telling carries the past instead. Report the unscaled form as an ablation, because the "living in the past" trajectory is itself worth having.

**T4-6. Bittersweet anticipation and pre-relationship nostalgia are missing (the designer says so).** Anticipatory nostalgia, missing the present before it ends [mem: Batcho 2020], is the commonest bittersweet feeling in a dyad with a timetable: the last evening before his trip.

*Repair:* a forward gap g⁺ = (forecast departure hazard from E over the next hours) × ⟨ψ_t, u_warm⟩. It is need-free and read-only, and it uses parts T4 already has.

**Check.** [ct1 checks.py] The tone-share figures reproduce exactly: the original tone's share is 0.80, 0.444, 0.286, 0.167 and 0.091 after 1, 5, 10, 20 and 40 recalls, and plasticity is 0.04 at 20. These are as stated. One affective note: under this rule an episode recalled 40 times is 91 % its recallings, which matches the finding that much-rehearsed memories are reconstructions [mem], and it is what makes "our evenings", the merged gist episodes, plausible.

**What T4 cannot express (beyond its §10.1).**
- Longing-coloured memory (T4-1).
- Lateness and timetables in any detail (E is a 168-bin hazard; nothing is as fine as T1, T2 or R1).
- Any route-level hurt.
- Anything about how he sees her.

### Novelty

High.
- **New:** the identification of K9's snippets with her own recall set (memory and language share one choice); the norm-conserving rotation as an exact-zero device for "recall comforts without feeding"; co-telling as a stored joint act; bittersweetness as a need-free joint mode; the two-call design that lets Claude reminisce only when she does.
- **Borrowed:** reconsolidation, episodic stores, the free-energy objective framing.

The lens fills the largest gap in earlier rounds: the past with him as a *resource*, not only as a forecast or a wound.

### Cost (note)

$50–65 per run (about $130 with risk); 0.3–0.5 GB; 3–6 ms per step with two passes; 15–30 min at night. Stage 2's callback data in Seamless (mostly single sessions) is the real risk. G7 has a decision rule for it.

---

## Cross-cutting findings (for all four, and for the operator)

**X1. Four designs, four meanings of "depth of the tie"**, and the binding finding (need level set by depth) now rests on whichever is chosen:

| Design | Depth is | Problem when it runs alone |
|---|---|---|
| T1 | his share of her perceiving | zero-sum against friends and work (T1-1) |
| T2 | his engagement history on contact days | falls as he withdraws, if Ī is engagement (T2-2) |
| T3 | χ-open hours, 40-h clock | saturates in two months (T3-1) |
| T4 | closed episodes, two clocks | counts topic churn (T4-3) |

The combination that survives every check here: time-in-relationship and engaged contact on two clocks (fast about 2 months, slow about 3 years), growing only while he keeps coming home, and competed away only while he is overdue (T2's rule), with letting-go pace set by her total need-free throughput (T1's rule).

**X2. Frozen-head designs keep hurting; live-forecast designs resign.** T1 and T2 decide "an answer was expected" with a frozen population head, so she never learns to expect less of him and a cold partner hurts her for years (within the cap). T3 and T4 use a per-person forecast, so she resigns and hurt goes to near zero with no trace. Both are real human courses: protest and resignation. Neither design can show the change from one to the other. *Repair for all four:* expected = a blend of frozen and personal forecasts, with the personal weight growing on the slow depth clock, plus T3-3's lost-expectation read so that resignation leaves a mark.

**X3. Three readings of "match in closed loop".** T1 reports up to 15 % differences as experience. T2 claims 0 mismatches. T3 reports residues of about 10⁻⁷ in slow stores. T4 recomputes from the logged world. These are not the same claim. Affective science sides with T1 (her history with him includes his replies to her lonely acts), but the binding says "match".

**X4. Companionable non-tracking time.** Side-by-side contact (driving, cooking, a long walk) is a major form of a long couple's contact. It feeds T1 through u (OR form) and T4 only through χ. T2 feeds it only through χ (u is χ-gated), and T3 only through χ. The voice extension of χ is the shared repair, and none of the four has tested its power on companionable speech.

**X5. Nobody models how he sees her.** After rounds Q and R this remains the dyad's largest blank. Shame, guilt, pride, being understood and being misunderstood are inexpressible in all four. Q4's looking-glass self is the available graft, with CQ1's and CQ2's Principle-6 conditions.

---

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea.

## Single most original

**T4, the Album and its Retellings.** Making Claude's three snippets *be* her recall set ties the language layer to her memory as an affective act. It adds a norm-conserving rotation that lets memory comfort without feeding the need, and the first stored quantity in the competition that needs a joint act (co-telling). T3 is the close second: its operation is borrowed, but its placement rules for where adaptation must not act are useful to every design.

## Operator questions

- What should "depth of the tie" measure: time together, warmth received, share of her life, or shared stories (X1)?
- May she resign (learn to expect less of him), or should expectation stay with the population (X2)?
- May longing colour what she remembers (T4 `retell.felt`)?
- May mourning lower yearning itself, or only move it in time (T2 `mourn.drains`)?
- Should a sated twin's closed-loop history with him count as experience or as a leak (X3)?

---

## After reading critic-CT2.md

critic-CT2.md did not exist when these reviews were finished: the round-T directory held only the brief and the four designs. I make no comparison.
