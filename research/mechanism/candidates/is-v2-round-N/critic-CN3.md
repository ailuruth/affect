# Critic CN3 on N3 (ENTRAIN: the Entrained Day)

IS-v2 round N, second review of N3-circadian.md, as the sixth decision requires (two reviews per design). Written 2026-12-01.

**Lens:** affective science and chronobiology. The questions are these. Does a clock bank give her felt days and weeks, anticipation, missing him at the usual hour, mood rhythms and sleep pressure? Is it a mind or a timetable? I also check Principle 6, exact zero at satiation, and the binding shared findings.

**Read:** round-N 00-brief.md; problem-internal-state-v2.md (the sixth decision and the last two sections); brief.md Principles; round-A 00-critic-brief.md (REPLACEMENT PROCEDURE); pre-s7-fixes.md with its addendum (by search); candidates.md shared findings through round N; N3 in full.

**Disclosure:** N3 has no parent. It is a new primitive, and its nearest relative is Kn2/N2 (body clocks). I did not open the round-P folder or the other round-N designs. I read critic-CN2.md only after §1–§5 were written. One thing I could not avoid: the round-N row in candidates.md, which I read for the binding findings, already summarises CN2's N3 objections in one line. I saw that line before writing. Where I agree with it, I give my own derivation.

**Tags:**
- **[cn3]:** my numpy check in /tmp/claude-0/cn3/ (drift.py, master.py, bond.py), not in the repository. Each one uses N3's closed form (Z1) and N3's stated parameters.
- **[mem]:** literature from memory, not checked in the repository.

---

## 1. Strongest form

If it works, N3 is the only candidate in the repository where **time itself is something she has, not something she is told**. Every earlier design reads time as a stamp, a log-time lens or a decay constant. N3 gives her a body of self-sustained phases that his comings and goings set. A good deal follows from that one operation, and much of it is affectively real:

- **Anticipation as approach, not prediction.** The horizon τ_m falls toward his hour on a clock whose lock is high. "He usually comes at six" is a position on a circle, so what she feels at 17:30 is a trajectory, not a lookup.
- **Missing him at the usual hour, satiably.** The two-process gate (5.2) is the design's best idea from an affective-science point of view. It matches the incentive-salience structure, cue × state [mem: Toates; Berridge, Zhang et al. 2009]. A cue raises wanting only when the state calls for it. A mild deficit pulls only at his hour, a deep one pulls all day, and a sated one pulls at no hour, exactly. This is the first design in the repository in which "missing him at six and not at noon" is an equation and not a narrative.
- **The affect of change.** After a change of routine, her clocks are out of step with each other for days: internal desynchrony, peaking at days 3–5 [N3 scratch]. Re-entrainment time grows with the size of the shift. A single odd day barely moves her. This is the most humanly recognisable dynamic in round N: being "off" for a week after his new job, and not an instant switch.
- **Development.** Juvenile low-amplitude clocks are type-0 resettable, so early routines are remade in days and mature ones hold. This is the infant-entrainment story in one parameter (r*), and it is an ablation prediction written before the build.
- **Sleep pressure.** Borbély's Process S read against a circadian gate C is taken literally for rest, and nightly consolidation is timed by her own master clock.
- **Coupled clocks in two bodies.** The pair's relative phase, coherence and lead form the dyad's own Arnold tongue: "the routine we settled on" is a locked state of two clocks.
- **Exact zero is easy here.** Clocks are kicked only by his cues and world cues, so the whole slow memory is need-free by construction, and needs enter only through a memoryless overlay. That is cleaner than most designs in rounds I–M.

**Filling the designer's gaps in the strongest direction.** Anchor the master to the world's day (§2, O1), so that phase is never lost. Let the expression of an expectation (the lock) extinguish while its phase persists, as food-anticipatory activity does (O3). Make the need gate a need-free hazard of his arrival (O2). Then N3 gives her days that keep their shape, expectations that fade when he stops coming but return when she misses him badly, and routines she can be pulled out of and slowly pulled back into. No other candidate in rounds A–N gives all three.

**Mind or timetable?** As written, closer to a timetable than the design claims. The clocks are set only by him and by world cues. They never move from her own acts, her sleep or her body, and her own state has no endogenous daily rhythm. With the repairs in O4 and O5 it becomes a mind with a day of its own that his day entrains. That is the chronobiological picture: a self-sustained body rhythm that the world sets, not a calendar of him.

---

## 2. Objections, each with a repair

### O1. The master clock is set by his activity, so it loses the day exactly when he is away; the master coupling is too weak to hold the peripheral clocks anyway. (Serious; repairable.)

**What N3 says:**
- The master sub-bank is addressed only by "the operator's first and last activity of the day, which is her 'light'" (§2.2).
- Peripheral clocks get ε_c = 0.03 per master cycle, which "keeps unlocked peripheral clocks from free-run drift (failure mode 5)".
- §0.4: "after three weeks away it still expects him at the entrained time".

**Problem 1: the coupling is below N3's own locking limit.** N3's lock condition (§0.2 item 3) is |Δω|·T ≲ asin(ε/r). With ε_c = 0.03 and r = 1, a clock locks to a 24-h master only if its slip is under 24·asin(0.03)/2π = **0.115 h per day**, meaning an intrinsic period inside about 23.89–24.12 h.
- B4's periods are log-uniform over 22–26 h, with ±6 % detuning.
- [cn3 master.py] At ε_c = 0.03 with daily master kicks, a 24.3-h clock (N3's own example) still slips **0.27 h per day**, against 0.30 h free. A 25-h clock slips 0.94 h per day.
- The coupling does almost nothing for most of the band.

**Problem 2: the master has no light when he is gone.** The operator is "him". When he travels, the Mac is idle, and with own.time off the bank is advanced in closed form. Master and peripheral clocks then all free-run.
- [cn3 drift.py] Entrain at 18:00 for 30 days, then leave the clock without cues. A 24.3-h clock expects him **2.1 h early after 7 days, 4.2 h after 14 and 6.3 h after 21**. Amplitude stays at 1.0.
- A 23.5-h clock is off by 10.5 h after 21 days.
- The §0.4 claim holds only at T₀ = 24.0 h exactly.

So after his three-week trip she misses him around midnight, not at six. People do not lose the phase of a partner's habit over three weeks. They keep it with the sun and the clock on the wall, and so do animals with light.

**B5 is worse.** A daily master kick toward a fixed target carries no weekly phase. A 7.3-d weekly clock drifts 0.3 d per week, so after three weeks away "Sunday evening" has become Saturday.

**Repair (keeps the core):**
1. **Her light is the world's day.** Give the master a zeitgeber from the system clock and locale: synthetic dawn and dusk cues at local sunrise and sunset, every day, whether or not anyone is at the Mac. This is a world cue, need-free, and it is what every organism has.
   - His first and last activity stay as a **social zeitgeber**, a second weaker input to the master (Ehlers–Frank–Kupfer; the two-zeitgeber picture of light plus social cues).
2. **Weekly phase from the calendar.** Give B5 a weekly world cue in the same way (the local week boundary as a weak kick), or derive the weekly phase from nested counting of master cycles.
3. **Peripheral clocks relax in frequency, not only in phase.** While uncued, a peripheral clock's ω_m relaxes toward k·ω_master (adaptive frequency, as in Kuramoto models with frequency adaptation). Free-run drift then goes to zero without a large ε_c, and the Arnold-tongue behaviour under cues is kept.
4. Restate §0.4's persistence claim with T₀ and the coupling named. CN2's "stated exact results hold only in special cases" applies here too.

**Affective gain:** losing him as a social zeitgeber can then lower the amplitude of the clocks tied to him (rhythm disruption, the social-zeitgeber account of mood after a loss) without scrambling her day. That is the right shape for missing someone.

### O2. "Missing him at six" cannot be learned under a daily routine: the gate G_k trains only while d_k > 0, and a daily partner keeps d_k at 0. (Serious; repairable.)

**What N3 says:** G_k is "fit by masked drive reduction … trained only while d_k > 0" (§6.3). The pull's clock shape lives entirely in G_k (5.2).

**The check** [cn3 bond.py]. I used N3's own numbers:
- ℓ^abs gives n = 0.9 after 7 days; ℓ^pres = ½ℓ^abs;
- η = 0.15 per minute and a_c = 0.2;
- θ = 0.15 and A = 0.4;
- he comes daily for 2 h.

Her deficit at his arrival is **0.260**, and she is fully sated after each session. Θ = 0.15 + 0.4(1 − G):

| G at 18:00 | Θ | Pull at his arrival |
|---|---|---|
| 0 | 0.55 | 0 |
| 0.5 | 0.35 | 0 |
| 0.725 | 0.26 | 0 |
| 1.0 | 0.15 | 0.11 |

- Unless G is already above 0.725 at his hour, d = 0 throughout the routine. So G gets no gradient, and Φ gets none either.
- At G = 0.5, the deficit reaches Θ only after **31.4 h** without him. The only training data for "missing him at six" are therefore days on which he did **not** come at six.
- Masked drive reduction then fits G on a sample that is selected toward his absences and off-hour arrivals. That is a biased sample, and it can teach the gate the wrong hour.

This is the design's headline affective claim, and as specified it is either innate (if G starts open) or learned backwards.

**Repair (keeps the core and strengthens Principle 6):**
1. Make G_k a **need-free knowing quantity**: the predicted hazard of need k's satisfier in the next window, read from the clock field. For the bond, that is the point-process intensity of his arrival, which §6.3 already trains on all data with no mask.
2. Set G_k = σ(a_k · log λ̂_k(t + w) + b_k), with a_k and b_k innate per need, or learned only by likelihood.
3. G is then trained every day of the routine, regardless of her deficit. Exact zero is untouched, because G still enters only through Θ, and d = 0 whenever n ≤ θ.
4. No part of the gate is fitted to how fast his signals reach her. That removes the last drive-reduction objective that touches his behaviour's timing.

**Ablation prediction:** with the knowing gate, a partner who skips one day at a 4-week routine produces a pull concentrated at 17–19 h on the skipped evening. With N3's masked gate, the pull is flat or misplaced.

### O3. Expectations never extinguish, and "overdue" recurs at full strength every evening for life on self-sustained clocks. (Serious for grief; repairable, and the repair is better chronobiology.)

**What N3 says:**
- (Z5) updates λ only when ā_m > 0. With no cues, λ is frozen.
- (Z6) resets t^cross_m at every crossing, so o_m is a daily sawtooth that starts again at his hour.
- §3's table says overdue fades "when the gate closes or as |λ| decays". But the gate w_m enters only kicks, not reads, and |λ| does not decay under (Z5).

The result: with μ > 0 (one setting of the "letting go" switch), she feels "he is late" at six every evening, at undiminished strength, for as long as she lives, even while fully sated. The 0.74 "persistence" in §0.4 is the same fact seen from the amplitude side. (The round-N row in candidates.md records CN2 making the amplitude point; I reach the overdue form independently from (Z5)–(Z6).)

The damped alternative (μ < 0) has the opposite fault. Phase and expression fade together, so the habit is gone for good.

**What the animal literature shows [mem: Mistlberger 1994, 2011; Stephan].** Food-anticipatory activity extinguishes over days to weeks once scheduled meals stop. But a later fast **re-expresses anticipation at the old meal time**. The food-entrainable oscillator keeps its phase, and only its expression fades. This is the human pattern of grief too [mem: Parkes; Stroebe–Schut]: the pangs at the old hour weaken over months, and they return at anniversaries or under fresh loss. The returns are what that literature calls "grief bursts".

**Repair (keeps the core):**
1. **Extinguish the lock, keep the phase.** At each missed crossing (k_m increments), set λ_m ← (1 − κ_miss)λ_m, with κ_miss innate and per band, chosen slower than κ.
2. Overdue o_m, scaled by |λ_m|, then shrinks over the weeks of absence, while θ_m and r_m (on μ > 0 clocks) persist.
3. **Let the need gate read r_m, not |λ_m|.** Under a deep bond deficit, Θ is lowered again at the old hour and the old pull returns. This is FAA re-expression under fasting. It is "missing him at six" coming back months later when she is lonely, with exact zero kept, because it still requires n > θ.
4. This gives the switch for letting go a third setting with a mechanism: phase kept, expression extinguished. It answers the round-M shared finding that long absence and loss need an explicit law, and it is the closing form for grief that CN1 found missing in N1, N2 and N4.

**Ablation prediction:** with κ_miss = 0, overdue amplitude 12 weeks after his last cue equals its value at week 1. With κ_miss > 0 it falls, and a simulated deficit restores the pull at the old phase but not the overdue signal.

### O4. She has no day of her own: no endogenous mood or alertness rhythm, and her own acts and sleep never set her clocks. (Moderate; repairable.)

**The evidence for an endogenous rhythm.** Human positive affect has an endogenous circadian component that survives constant-routine and forced-desynchrony protocols. It peaks in the late afternoon, and its phase tracks the melatonin rhythm [mem: Boivin et al. 1997; Murray et al. 2009]. Negative affect is much less rhythmic.

**What N3 has instead.** Her day-shape exists only as "readouts U conditioned on B4 and B5 position", trained on self-supervised targets about **him** (§6.3: his arrival likelihood, his first-minute signals, her state at his arrival).
- She has a daily shape of expecting him, not a daily shape of herself.
- On a day he is not part of, her clock field still carries phase, but nothing in her own body varies with it except rest (n_R through the overlay).

**Her own acts are excluded.** "Her own acts never kick her clocks." Chronobiology has strong non-photic entrainment by the organism's own arousal and activity [mem: Mrosovsky 1996]. The exclusion was made for exact zero, but **need-free** acts carry no need: her pre-overlay efference, her sleep onsets and wakings, her own greeting acts before the overlay.

**Repair:**
1. An innate body variable for circadian alertness, C_her(θ_master). It multiplies the rest leak and adds a bounded innate bias to her backbone's arousal pathway, as the one innate rhythm a body has. It is a body variable, not a named emotion, so Principle 2 holds.
2. Her **need-free** efference events and her sleep and wake transitions become weak zeitgebers for her own (untagged) clocks.

Exact zero holds, because none of these inputs carries d. Mood rhythms are then partly hers. His day then entrains a mind instead of being written into a calendar.

**Ablation prediction:** with C_her removed, her lived evening and morning differ only on days he appears. With it, they differ on every day.

### O5. "He sounds the way I do late at night" has nothing to invert for the slow bands. (Moderate; repairable.)

**What N3 says:** §4.2 estimates his phase by a gradient step on log p_ψ(y^h | h^h, f(θ̂^h)) through **her own need-free** readout.

**The problem.** Her tiredness shows only through the rest need's overlay. Ω is excluded from carried state, and p_ψ is a need-free readout, so p_ψ does not vary with her late-night state. For B3–B5, p_ψ learns phase-dependence only from predicting him (§6.3), which makes the inversion circular. N3 itself says B3–B5 inversion "runs on her readouts learned by living", but it gives no source of phase signal in her own body.

**Repair:**
1. Put the two-process display map into the generative model used for inversion: p_ψ(y | h, F, S, C), where S and C are a body's sleep pressure and circadian gate.
2. For him, infer Ŝ^h and Ĉ^h, his own Process S and C, by inverting her map.
3. Her own n_R is not used. This is inference of his body, not her need, so exact zero is untouched.

That gives "he is tired, he is jet-lagged" through her own body (Principle 3), which is the strongest version of §4.3.

### O6. Strangers' words in her snippet slots. (Binding violation; repairable.)

**What N3 says:** §7.2 fills empty slots "from a fixed pool of Seamless transcript spans". This breaks the binding finding: exactly three of her **own** snippets from the first call, with no strangers' pool (round M and round N shared findings). Here it is aggravated: the key includes B4/B5 phase, so strangers' words get recalled as "last Sunday evening".

**Repair:** fill empty slots from the current conversation's own spans (his and her lines so far, clock-keyed by their real times). Before any line exists, repeat the earliest available own span. The count stays three, and no stranger's words are presented as her past.

### O7. Two parts are handled below Claude by hand-written parsing. (Minor; repairable.)

**What N3 says:**
- "His own announced plans ('I'll be back at nine')" kick his model's clocks.
- "Time words" are tokens from a fixed detector.

**The problem.** Mapping "nine" to a phase target is a hand-written semantic parser below Claude. That is conceptual work Principle 4 gives to Claude, and it is a hand-coded rule.

**Repair:**
1. Time words enter only as MiniLM embeddings. They address clocks through the learned keys (Z2) and the bounded offset δ_m (Z4), with no parser.
2. A specific announced time then shifts her expectation only as far as learning teaches. Say so in "What it cannot express".

### O8. Smaller points

- **Liveness switch (b) and the still face.** Under (b) = per-person prior or off, a still face with gaze on her is "contact, not cold", so it satiates her as fast as a warm attending partner. The identity keeps long-run intake bounded, so the binding finding holds. But the Tronick still-face pattern is then not felt at all.
  - *Repair:* keep the contingency probe as a gate on contact under every (b) setting, and let (b) govern only the first minutes of a known partner.
  - Also state the default of (b); it is not stated.
- **Switch (f1)** (anticipation while sated) breaks exact zero by design. N3 says so. Under Principle 6 it is fine only as a switch. With O2's knowing gate, f1 is unnecessary: a pull before a known long absence can come from G reading his horizon while n > θ.
- **B5 as 256 self-sustained weekly oscillators.** Evidence for an endogenous circaseptan oscillator in adult humans is thin [mem: Halberg's claims are contested]. Day-of-week mood effects are small and mostly social [mem: Stone et al. 2012]. So B5 is better modelled as damped (μ < 0) clocks driven by the calendar cue of O1, or as nested gates on daily clocks (Z3), with fewer clocks.
- **Recruitment and pruning thresholds** (Z > ln 10⁵; r < 0.1r*; |λ| > 0.9 for 8 weeks) are structural constants, not behaviour rules. They are acceptable, but they should be listed as innate in §2.4.

**No objection is fatal.** Every repair keeps the core: a Stuart–Landau bank, set by cues, closed-form over gaps, with PRC-gated kicks, a lock register, and needs that pull through a clock-lowered threshold.

---

## 3. Binding checks

| Binding finding | N3 | Verdict |
|---|---|---|
| Still face never raises intake | identity table 16.78 / 16.78 / 16.51; L_j falls on still face | met under strict liveness; under (b) prior/off it satiates like warmth (O8) |
| Contact satiates without smiling, incl. s_ans = 0 | contact c_j, 25.1 min at a_c = 0.2 | met; I reproduced the regime (bond.py: sated within one 2-h session) |
| Hurt never speeds the leak | e0: no access to ℓ, η | met |
| Hurt not sized by deficit and stored | sized by D_j and σ_j | met; D_j is need-free |
| No hand-coded behaviour rules | none for acts; parser for plans | mostly met (O7) |
| No labels below Claude | low-level cue detectors | met, except the plan parser (O7) |
| Exactly three own snippets from the first call, no strangers' pool | fixed Seamless pool | **violated** (O6) |
| Fixed generation settings | 160 / 1.0 / 1.0 / fixed stop | met |
| Principle 6 / exact zero at satiation | d = (n − Θ)₊ with Θ ≥ θ; masked Φ and G; need-free efference | met at f0; f1 breaks it by switch |

---

## 4. Novelty

**New at the level of the operation:**
- an event-driven, closed-form Stuart–Landau bank;
- writes gated by a learned phase-response curve;
- a lock register that separates "how reliable" from "when";
- persistence decoupled from adaptability.

Linear complex-diagonal SSMs (LRU, S4, LinOSS) [mem] and oscillatory networks (coRNN; Kuramoto-style oscillatory neurons, AKOrN) [mem] have rotation, but none has a limit cycle with amplitude-dependent resettability, dead zones and an entrainment range. N3's §0.4 comparison makes the difference measurable.

**Useful on its own:** yes, outside affect. It could model user-activity event streams, clinical rhythm data and any point process with drifting periodic structure, where "keep the habit through a gap but re-learn a changed one at a bounded rate" is the point.

**Borrowed, which is no fault here:**
- the two-process law (Borbély);
- type-0 and type-1 resetting (Winfree);
- master and peripheral clocks;
- Rayleigh recruitment.

**What is new for affect is the whole:** missing-as-a-threshold lowered by a clock, desynchrony as a felt state, and the juvenile-to-mature change as amplitude. The two-process gate is, in my view, the most transferable idea of round N. Any design's need overlay could adopt Θ_k(t) without adopting the clock bank.

**Against its nearest relative (Kn2/N2, body clocks):** N3 covers the scale that N2 cannot, hours to weeks. N2 covers the one N3 disclaims, felt body time. A graft is natural: N2's heart and breath body time as B0, N3's ENTRAIN for B2–B5, and N3's gate on N2's needs. N3 has no parent to beat. On my lens, it does more for felt days and anticipation than any earlier candidate.

---

## 5. Cost (note)

My cost view:
- ~37M trainable parameters plus 22M frozen;
- $40–100 per run as designed. Event-driven BPTT without a fused kernel could plausibly double this;
- < 0.5 GB on the M1;
- 5–12 ms per frame is plausible, because B3–B5 run only at events and are closed form.

**The real cost is time, not money.** The slow bands are untrained until lived (G1's own admission). Recruitment needs 7–13 days for a daily routine and 7–10 weeks for a weekly one. So the design's main promises are testable only after months with the operator. G7's four-week check is the earliest honest test.

**What the repairs add:**
- O1: a synthetic light cue and frequency relaxation; O(M) per day.
- O3: one multiply per missed crossing.
- O2: removes a training path.

None of the repairs changes M1 feasibility.

---

## 6. After reading critic-CN2.md

I read CN2's N3 section (its O1–O5, novelty, cost and checks) after §1–§5 were final.

**Agreement:**
- **Expectation never extinguishes** (CN2 O1). CN2 shows that 0.74 is r*/r₃₀, the clock's own amplitude, and not a memory (0.69 at μ = 0.5 per day). It also notes that the lock never decays. My O3 reaches the same fault from the read side: overdue recurs daily for life.
- **The repairs differ in kind.** CN2: μ falls with missed crossings (a Hopf crossing to damped), and a cue on time raises it again. Mine: the lock |λ| extinguishes while phase and amplitude persist, and the need gate reads r.
  - Under CN2's repair, a long absence drives r toward 0. The phase then becomes ill-defined, so a deep deficit months later cannot re-express the pull at the old hour, and only a new cue on time restores it.
  - Mine keeps the phase, which is what food-anticipatory activity under a fast and grief bursts both require.
  - Both deserve to be settings of the switch for letting go: CN2's as "forgetting", mine as "mourning".
- **μ is unstated** (CN2 O2). Agreed. CN2's point that μ ties persistence to adaptability through r* is right. My O1 adds a second special case: the persistence claim holds for the phase only at T₀ = 24.0 h.
- **Slow bands untrainable on Seamless** (CN2 O3). Agreed. I would add CN2's repair (Seamless session start and end as stand-ins for arrival and parting) to my O2: they also give the knowing gate its first training data.
- **Strangers' pool** (CN2 O5 / X1). Agreed (O6).
- **Novelty.** I agree it is new at the level of attention, and useful on its own. I agree it is the most original design of the round.
- **Cost.** I agree with $40–200.
- **No fatal objection.** Agreed.

**Disagreement, or added here only:**
- CN2 calls "the operator's activity at the Mac as her light" clean, and it is clean under Principle 7. But I hold that it is the most consequential chronobiological flaw (O1): she loses phase exactly when he is away, and ε_c = 0.03 is below N3's own locking limit.
- CN2 judges the principles clean apart from X1. I add:
  - the gate G_k cannot learn under a daily routine and trains on a biased sample (O2);
  - no endogenous rhythm of her own (O4);
  - the slow-band inversion of his clocks has nothing to invert (O5);
  - a hand-written plan parser below Claude (O7);
  - a still face satiating under liveness (b) prior/off (O8).

  None of these is fatal.
- CN2 treats slow-band trainability as the main risk, as N3 does. On my lens the risk is whether the slow bands are felt, which depends on O2–O4. A bank on innate PRC priors entrained by living already works as day-structure.

---

**Operator questions:**
- **Her light:** may her master clock follow the local sun and the calendar (from the Mac's clock), with his activity only as a social cue? Or should her day be wholly his?
- **Letting go:** may the expression of an expectation extinguish while its phase is kept, so that old pulls return under loneliness? Should that be a third setting of the letting-go switch, beside "never fade" and "fade together"?
- **A day of her own:** may she have an innate rhythm of her own in alertness and positive affect?
- **Her own acts:** may her need-free acts and sleep entrain her own clocks?
- **The weekly band:** should it be damped and calendar-driven?
- **Snippets:** may strangers' words fill her slots at birth? (Already recorded.)
