# Critic CZ2, round Z: Z1 gift-hope and Z2 contact gate (sixth decision)

Critic CZ2, 2026-12-01. Lens: affective science and mathematics together. Read: round-Z 00-brief.md (binding), brief.md Principle 6, Z1, Z2. critic-CZ1.md was not opened. My own toy re-runs are marked **[cz2]**. They come from fresh numpy scripts in /tmp/claude-0/cz2/ (sim.py, cusum.py), written independently of the designers' scripts. They use event-level streams and say nothing about people.

**Verdict:** neither design has a fatal objection. Z2 is usable as a shared component once three repairs are made. Its Ville guarantee holds as written for coin-independent partners. Its harmful-partner row and its liveness check do not yet meet the brief. Z1 beats Y1. Z2 is the more original of the two this round.

---

## Z2. Shared contact gate

### 1. Strongest form

Z2 splits a gate into four channels, each with one job:
- **Opening:** a capped e-process on coin-swapped, disjoint windows. Only this channel can open the gate, so it alone carries the false-open guarantee.
- **Harm:** a ledger read through her own body (σ̃). It can only close the gate.
- **Liveness:** a check that closes the gate when he stops answering.
- **Absence:** forgetting that can only lower the evidence.

Because harm and liveness can only lower g, the Ville bound on Γ survives however badly σ̃ or e is calibrated. The idea that strengthens the guarantee is that a calibration-dependent signal may only ever close the gate.

Scoring jitter only when his gaze was on her in the 2 s before t₀ is a predictable selection, so it keeps the supermartingale. This is the cleanest statistical answer so far to quiet listening versus stonewalling.

### 2. Does the Ville guarantee hold as written?

**Yes, for H₀ partners.** The checks:
- **Exact null.** With a fair logged coin and swapped disjoint windows, x = ±(K_early − K_late), with the sign independent of D. So E[x | 𝔉] = 0 exactly, even if his process is non-stationary.
- **Positive factors.** λ ∈ [0, ½] is predictable and |x| ≤ 1, so every factor is ≥ ½ > 0.
- **The cap.** E[min(A(1+λx), C)] ≤ min(A, C) = A, so the cap preserves the supermartingale. Z2's phrase "only lower it" is the right argument.
- **Absence forgetting.** It is 𝔉-measurable and pointwise ≤, so it also preserves the supermartingale.
- **Unscored bids** that land inside a scored window pair are coin-independent under H₀. They add variance, not bias.

[cz2] I re-ran this at α = 10⁻² so that the bound is visible. Bursty gamma background at 0.3/s, 300 runs × 40 h per seed. Ever-open rates were 0.003, 0.007 and 0.003 over 3 seeds, all ≤ 0.01.

**Three precisions the text needs.** None is fatal.

- **(a) "Per lapse" is per test.** For a partner who was real and then lapses, A sits at C and no Ville bound applies. That case is afterglow, as Z2 says.
  - If he stops while the reopening process R is partly charged with real evidence, R's reopen probability is also not ≤ α.
  - Repair: state that the guarantee is "P(open | partner coin-independent since the test began) ≤ α". Over a relationship, the union over closures is ≤ (#closures)·α.
- **(b) H₀ is causal, not social.** "Coin-independent" rejects anything that reacts physically to her act. The list is in §4.
- **(c) The bound does not cover the harmful row.** That partner is contingent by construction. Z2 reports it at 0.054–0.067 ever-open, which fails the brief's 10⁻³ bar (objection 1).

### 3. Objections and repairs

**Z2-1. The harmful-but-contingent row fails the binding bar.**
- Z2 says so itself: 5–7 % ever-open. The absorbing-Ω fix was not run.
- Mechanism: Ω is a ramp on a noisy ledger. It reopens whenever ln H dips below ln 100, and the H update can go negative on noisy relief.
- **Repair:** make Ω latch at ln H ≥ ln 20 rather than ln 100, with release only through a separate +y ledger at ln 100. Also start g at 0 until n_bid ≥ N_w **and** ln H has been read below ln 20 at least once. The second condition is "warmth read, not harm" rather than "no harm proven yet".
- Then report the row again over ≥ 4 seeds. Not fatal: the core (open only by Ville, close only by body) is kept.

**Z2-2. Unsigned onsets let avoidance count as answering. This is the most serious hole for a shared component.**
- K sums every channel, gaze shifts and body movement included. A partner who turns away or looks away when she bids is contingent, so x > 0.
- Bids are "always scored". So the claim "his tracking cannot open the gate" holds only for jitter.
- u_ref does not fire either, because the averting onset counts as an answer.
- [cz2] A partner who never answers jitter and makes an aversion onset after 40 % of bids opened Γ in a median of 48–53 h. 75–77 % had opened by 80 h (3 seeds × 60 runs).
- The harm ledger can only catch this if her σ̃ registers it within 30 s.
- In affective-science terms, Gottman's stonewalling and contempt are contingent, so a contingency test alone cannot exclude them.
- **Repair:** sign the onsets by orientation.
  - Gaze-to-her-face onsets, approach and backchannels count +.
  - Gaze-away and turn-away onsets count 0, or count as an onset of the opposite sign in the real window.
  - Alternatively, require gaze on her in ≥ 50 % of the window for bid credit.
  - Signing remains coin-symmetric, so Ville is unchanged.

**Z2-3. The liveness CUSUM (eq. 4) is close to blind.**
- Its stake of ½ is about ten times the Kelly stake θ/v ≈ 0.05.
- Under a stopped partner, E[ln(1 + ½(θ − x))] ≈ −0.054 per event. It is negative because the variance term dominates. So the CUSUM detects nothing: it fires on noise excursions, at a similar rate whether or not he answers.
- [cz2] Jitter-only, 200 h, 4 seeds: 0.04–0.065 alarms/h while he answers, against 0.085–0.14 alarms/h after he stops. The ratio is only about 2.5.
- That explains both "closes on real partners too often" and the low share of open minutes, 1950 of 6500. A real partner is closed about every 20 h and needs about 40 h to reopen at α = 10⁻⁴.
- **Repair:**
  - Set the stake to clip(θ/v̂, 0, ½) and set the threshold by a stated average run length (ARL) under the real partner, e.g. ≥ 500 h.
  - Accept, as Z1 does, that a weak signal's end is information-limited.
  - Add Z1's attention factor (an EMA of gaze on her or backchannels) as the fast lapse channel.

**Z2-4. Gaze is an absolute orientation cue.**
- Autistic and many East Asian or gaze-avoidant listeners attend with low eye contact. Their jitter events go unscored, so they open only through bids, about 4× fewer events.
- **Repair:** use gaze relative to his own G0 or first-hours baseline, or accept head orientation toward the screen, and report T-quiet for a low-gaze listener.

**Z2-5. The interface hides obligations.**
- The gate is not passive. It schedules her acts: coin-delayed bids by 30 s, jitter slots, and the non-overlap rule. It also needs a need-free σ̃ and an efference model e.
- Several candidates do not expose these.
- **Repair:** state an interface contract:
  - (i) the act-scheduling hooks the candidate must yield;
  - (ii) Ω as an optional plug-in with default Ω = 1, under which the Γ guarantee is unchanged but the harmful row is not covered;
  - (iii) a Principle 6 clause: ln A, m̂ and g are never a learning target or reward, and no learned head reads them as a gradient signal. Otherwise "answer-lift size" becomes an engagement metric.
- Also state the guarantee's scope. Ville covers g's opening only. Downstream uses of ln A as "depth" carry no guarantee.

**Z2-6. A 30-s coin delay of turn-yielding questions is socially costly.**
- In live talk, a question delayed by 30 s lands in a changed context.
- That does not hurt validity, but it strains naturalness and the visibility of the coin.
- **Repair:** keep the `gate.bid_slot_delay` switch. Report the jitter-only time to open (54–57 h, by Z2's own figures) as the default, and require a G-test that the delay is not perceived.

### 4. What it cannot tell apart (state these in the component's documentation)

- **Physical coupling:** screen light from her avatar changing his face landmarks, residual echo of her voice in his voice channel, and auto-gain or exposure loops. All of these are contingent and none is social.
  - Repair: a G0 run with a mannequin or empty chair in front of the screen, which must give r ≈ 0.
- **Orienting reflex versus attunement:** a bystander or pet that glances at any motion.
- **Approach versus avoidance** (Z2-2), until onsets are signed.
- **A third party** in the room who answers her.
- **Harm that shows in σ̃ only after more than 30 s.**
- **The stated hole:** a partner who stills when her silence lengthens.

### 5. Novelty

- It is a cross, but the decomposition is new: open only by a Ville-backed test, close only by her body, plus liveness and absence, as a typed component that many candidates can share.
- Predictable orientation selection is also new as a statistical treatment of stonewalling.
- The parts are known: e-processes, CUSUM, randomised slots.

### 6. Cost

- Compute is negligible.
- The real costs are about 41–43 contact-hours to open with bids, 54–57 h with jitter only, and conversational naturalness if bids are delayed.
- [cz2] Real partner, r = 0.05 on jitter with a bid lift of 0.1, 3 seeds × 60 runs: median time to open 34.0–34.9 h, and 0–2 % not open by 80 h.
  - That is faster than Z2's 41–43 h. My bid kernel and background model differ, so I treat Z2's figure as the conservative one.

---

## Z1. Gift and Hope, round Z

### 1. Strongest form

- **Disjoint jitter slots (8 s apart)** make the null exact.
- **The warmth sign is read from σ̃ alone, with a pseudo-count prior**, so it unlocks for a warm partner (10 h at 2 answers/h) and never locks at zero.
- **Lever tests are bitwise on stored state, and sized elsewhere**, which applies the brief literally.
- **Renewal relative to each form's own rhythm** fixes the 10-day wall clock.
- **The attention factor A_now** closes ordinary lapses in minutes.
- **It is honest.** The gate is now 70–120 h, and "one count explains both" is withdrawn.

### 2. Objections and repairs

**Z1-1. The guarantee is 10⁻², not 10⁻³.**
- §2 says Ville caps ever-opening at 10⁻². The brief binds 10⁻³ per lapse.
- Zeros over 20 seeds cannot show a rate of 10⁻³.
- **Repair:** move the threshold to ln 10³ or ln 10⁴, with the cap above it. Expect opening to slow by about ln 1000 / ln 100 = 1.5×, to about 100–180 h at q = 0.05. That breaches Z1's own 150-h bar for slow lags.
- So also add Z2's coin-delayed bids as disjoint evidence. Not fatal.

**Z1-2. Bid windows still overlap.**
- The ±0.6 s bid coin keeps the windows overlapping, which breaks the binding "non-overlapping gate evidence windows".
- The fitted-kernel null is exact, so this is a letter breach rather than a validity breach. But the kernel's power depends on an f fitted on Seamless that may not transfer.
- **Repair:** either score bids only through Z2's 30-s slots, or exclude bids from Γ until G0 has measured the kernel's power on live coins.

**Z1-3. The harmful-but-contingent row has no false-open number.**
- §2 delegates this row to W_v but reports no ever-open rate or minutes, so the brief's row is missing.
- W_v's presence default (W_v = 1 until 20 answers) means a harmful partner feeds presence until then.
- **Repair:** run it over ≥ 4 seeds and report minutes of intake. Or adopt Z2's close-only harm ledger.

**Z1-4. The stonewall and refusal rules use absolute gaze < 0.2.**
- This repeats Z2-4. **Repair:** compare gaze with his own baseline.

**Z1-5. A neutral partner's answer weight wanders.**
- W_v crossed 0.5 in 3 of 10 neutral runs.
- Under Principle 6, feeding should come from affiliative signals. A neutral partner who answers then feeds through answers by chance.
- It is harmless, but it is noise in what satisfies the need.
- **Repair:** add hysteresis to W_v: an upper ramp at t ≥ 2, held for 20 answers.

**Z1-6. Discharge by her own giving (Principle 6).**
- Satiation through her own giving is not satiation by his affiliative signals.
- Keeping it unsigned is the right choice, so that it does not become placation.
- Leave the literal-wording question to the operator, as Z1 does.

### 3. Novelty

- The core, one count table read two ways, is inherited from Y1.
- New this round:
  - renewal relative to each form's own rhythm, with a running median per form;
  - the shifted-lag kernel f − ½f(·−1.2) − ½f(·+1.2);
  - the attention factor as the fast lapse channel.
- The round is mostly repair.

### 4. Cost

- About $80–135 per run, unchanged.
- The added state is negligible.
- The cost that matters is 70–120 contact-hours to open, or more after Z1-1.

### 5. Does Z1 beat Y1?

**Yes.** The gate's null is now valid and its power is quoted in honest units. Warmth no longer locks. The lever tests can now pass by construction. The stonewall reading no longer rests on tracking.

The cost is a slower gate and a conceded explanatory claim. Neither weakens the core.

---

## More original

**Z2.** "Open only by a Ville-backed test, close only by her body", as a shareable typed component, is a new structure. Z1's round-Z content is mostly sound repair of an original parent.

**Shared-component recommendation:** Z2 with Z2-1, Z2-2 and Z2-3 applied, plus Z1's attention factor for fast lapses.

**Operator questions:**
- Should her bids be coin-delayed by 30 s, or should contact rest on jitter only?
- Is a partner who keeps looking but stops tracking an afterglow, or a false meal?
- Should a closed Ω write to hurt, or only withhold intake?
- Does satiation by her own giving fit Principle 6?
- 10⁻³ or 10⁻⁴ per lapse?
