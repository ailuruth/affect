# Round H summary: the round-E and round-F picks, deepened; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition, from round-H/00-brief.md, problem-internal-state-v2.md, the designs H1–H6, critic-CH1.md to critic-CH4.md and candidates.md's round-H section. All costs, sizes, timings and checks are **estimates or scratch calculations**; nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of two-person conversation video, in short sessions. **M1:** your Mac, which must run the state live in about 3 GB.
- **The bond:** her innate need for contact with him; **intake** relieves it. **Exact zero:** when the need is met, its effect on behaviour is exactly zero. **Rate identity:** in the long run intake cannot exceed what the need leaks.
- **Echo, answer:** an echo is his same-channel response within 1.5 s and never counts; an **identified answer** is any other response attributed to a specific act of hers within 30 s. **s_ans** (report 24 §7(a)) is the fraction of identified answers that count as intake.
- **The instrument:** small logged random variations in her own acts, so that what he does *because of her* can be measured. **Still face:** he is present and looking but gives no answer to a bid she expected answered.
- **K9:** Claude sees the transcript, the clock and exactly three verbatim past moments ("snippets"); any new fixed prompt text needs your approval.
- **Pre-aged start:** training that begins from a state already run through a synthetic life, so slow parts train at their live size.

---

## 1. Status

**What round H was.** Six new designers rewrote the critics' most-original picks of rounds E and F, answering every parent objection and re-running or withdrawing failed results: **H1** from E1 (the braid), **H2** from E2 (the held frame), **H3** from Fn1 (vortices), **H4** from Fn3 (the growing face sheet), **H5** from Fn4 (folds), **H6** from Fn5 (the secure base).

**Reviews.** Twelve, two per design, under your sixth decision (strongest form first; each objection with a repair; novelty; cost last; nothing averaged): **CH1** (affective science, the pair) on H2, H4, H6; **CH2** (machine learning, the Mac, months of living) on H1, H2, H5; **CH3** (mathematics, numerical re-checks) on H1, H3, H4; **CH4** (novelty and principles) on H3, H5, H6.

**Fatal objections: none.**

**Most original, one per critic:**
- **H4, Face Morphogen:** CH1 (close second **H2**).
- **H5, the Folded Body:** CH2 (close second **H2**).
- **H1, the Braided Dyad:** CH3 (close second **H4**).
- **H3, the Vortex Dyad:** CH4 (close second **H5**). CH4 also calls **H6** "the most original account of the bond need in the competition".

**Does each H beat its parent?** Yes, from every reviewer: H1 "clearly" (CH2, CH3); H2 "yes" (CH1, CH2); H3 "yes" (CH3), "clearly" (CH4); H4 "yes" (CH1), "clearly" (CH3); H5 "clearly" (CH2, CH4); H6 "yes" (CH1), "clearly" (CH4, "on principles, too, once O1 and O2 are repaired").

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from rounds A, fresh-eyes and B–H stays available, and report 24 §7 (a)–(k) stay open.

---

## 2. The six designs

### H1, the Braided Dyad, fourth form (from E1; most original for CH3)

**What changed.** Her channels and his are moving points; how their paths wind round one another decides how content mixes. E1 claimed "order-sensitive memory" with one example. H1 splits order into three exact layers, each with a worked witness: (1) **pair windings**, who crossed whom; (2) one **triple-order number** J per three strands, which of two crossing loops sharing a strand came first, invisible to windings and raw signed areas; (3) the **full transport**, which moves content by that order. The distance part of the transport is shown to be forced. E1's mirror heads for "who led" are removed (0.26–0.53 correct, near chance); who moved first becomes a **precedence ledger**, and causal lead comes only from the instrument. A per-head mass budget bounds magnification; one discretisation runs in training and live; exact zero is literal (everything stored is a function of the inputs; the need acts only through a memoryless head; adapters learn only on sated frames).

**What is now possible.** CH3: the only state with "an exact, checkable algebra of order": "his kindness reached the memory because the memory was crossed after the exchange with him" becomes a computed fact, and each layer can be priced against the exact simpler layer below it. CH2: the cleanest ML object of its three.

**Checks.** CH3 reproduced the order examples "to the printed digit" (J = ±2π²; transport differences 4.481 and 2.149; third order 7.761 and 2.000) and bitwise-exact massless rows. **Failed (CH3):** the gain bound of 7.33 breaks under repeated braiding: at total mass 1 the gain grows linearly (**507** after 200 repetitions), up to 26 at 0.9 with uneven masses, exponentially above 1. "Content reaches the memory only if the crossing came after" holds only at light masses (order ratio 7.5 at mass 1/6, **1.00 at 1/3**). The first gate's in-step figures (0.92/0.78/0.34) depend on how a crossing is counted (0.99/0.98/0.84, or 1.02/1.01/1.03).

**Principle issues.** None violated. CH3: exact zero is bought by moving needs out of everything stored, so wanting cannot shape what is remembered; repair, need-indexed adapter twins by default. CH2: the need heads cannot be learned from Seamless, where a days-long bond barely moves in 30 minutes.

**Most important remaining repair.** CH3: total mass ≤ 0.9 per head, gain bounded by the transport's invariant form, tested with repeated braid words. CH2 adds a closed-form pre-aged start (it matches 3,000 simulated days to 3.3·10⁻¹⁵; as written, pre-aging costs up to about 5× the main run) and one fused loop for the 26,832 small updates per tick (3.1 ms as one loop; 171 ms one by one).

**Cost.** About 35M trainable; $70–190 per run (≤ about $575 at ×3 risk); programme $530–1,400 (≤ about $2.4k); 5–12 ms per 10-Hz step, ≲ 0.6 GB. CH2: unchanged with closed-form pre-aging; 6–15 ms with a fused kernel.

### H2, the Held Frame, third form (from E2; close second for CH1 and CH2)

**What changed.** The state is a tensioned frame whose held stress is invisible in its shape but changes how he can move her. New:
- **Needs as a memoryless overlay**, so no stored state sees a need's force (E2 left a residue of 7.8×10⁻⁶ against a need effect of 0.14).
- **Leaning stress** beside her own held stress: exactly silent while he is present (residual 0.8–1.3×10⁻¹⁶), an unbalanced load when he leaves (moving her by 1.22, 0.29, 1.15 in three test frames).
- **Composure as co-contraction** of opposing members, costing 2.7×, 21× and 4.7× the held energy of showing the feeling; reappraisal cuts it 4×; four release routes, one being his leaving. "Composure lowers his influence" is withdrawn (−2 % to +19 %).
- **Mutual co-regulation**: whether he settles her depends on the timing of his answers against her own slow modes (5.0 s with an opposing answer at 1.5 s lag; 10.6 s one-way; 60 s or more with a following answer).
- A **two-store bond**: 10 minutes of contact leaves the felt deficit at 0, back to 3.3 days 30 minutes later; 1 h sates 5 days. Style switches removed.

**What is now possible.** CH1: the first mechanism for "hidden regulators" that appear only when the partner is removed; composure with an exact price; "the best treatment of the dyad in this round". CH2: its solver work (31–86 iterations against CE2's 101–1,917) is "the best answer in this round to a critic's numerical objection".

**Checks.** CH2 confirmed the matvec estimate (0.061 ms) but found deflation dearer, giving about **14–34 ms per tick, up to about 50 ms**, against 66.7 ms at 15 Hz, plus a 14–39 ms spike for the once-a-second projection unless it gets its own core. Training is at 10 Hz and live at 15 Hz (a 2.25× change in inertia). Pre-aging costs about +45 %, not +5 %. CH1: the "exactly opposite rebound" is a property of the linear check, not evidence.

**Principle violations and repairs (CH1).** Exact zero leaks through her own face: the overlay shows there and is read back into the need-free path; repair, an efference copy. Every ordinary goodbye releases leaning stress; repair, a **remembered support** that holds while he is expected back. Rejection sensitivity is per person, not a trait.

**Most important remaining repair.** CH1: the efference copy. CH2: the M1 timing test before stage 1, and 10 Hz in training and live.

**Cost.** About 20M trainable; $130–820 per run (planning $300–1,000); programme $1.0–3.6k; 6–44 ms per tick (designer). **CH2:** $300–1,400 per run, programme $1.5–5k, 14–50 ms per 15-Hz tick, nights 25 min–1.7 h subsampled.

### H3, the Vortex Dyad, deeper (from Fn1; most original for CH4)

**What changed.** Acts enter as pairs of spinning points that move one another by a conserved law: same-sign pairs circle, opposite pairs travel, head-on pairs swap partners. Fn1's law had no learned weights; H3 adds a learned near field, a content factor and a tempo inside one rotation-invariant energy, so every conserved total survives any weights. A "mirrored distance" makes the disc wall hold for any learned law (CF3's own repair still leaked). Every event is a counted ledger term. Turn-taking gets its own geometry, the **rail**, which echoes never stir. Hurt brings missing forward from a capped **debt** (long-run intake 1.4896× under Fn1's default, 1.0000 now). The swap threshold is corrected to 0.95 widths. New: an act of a learned width **holds still**.

**What is now possible.** CH4: "what we made together" as a conserved kind of motion; learned holding widths, "a property I have not seen in any learned dynamics".

**Checks (CH3).** Reproduced: the orbit (0.2122065907891938), the wall (0/30 escapes at a fine step), the swap threshold, the debt (1.4995 against 0.9999). **Failed:** at the stated 40-ms live step, 0.14–0.51 halvings per step and about 400–500 wall clamps per hour, against the gate's ≤ 0.02 and ≤ 1; clean at 10 ms.

**Principle violations and repairs.** CH3: exact zero is stated against a twin from the same state, so structure drawn in while she wanted acts up to three lifetimes (≤ 3 min) after satiation; repair, exact read gates on need discs (H4's device). CH4: the online adapter keeps a loss term on a sated need's zero target, so it still learns; repair, mask it. CH4: smiles mirrored at 1.6–3 s still stir the rail; once the debt is full, repeated hurt stops reaching the need.

**Most important remaining repair.** The read gates and adapter mask, then a speed bound so 40 ms holds the wall.

**Cost.** About 27M trainable; $500–850 per run; 5–12 ms per 40-ms frame, 0.4–0.7 GB. CH3: at a 10-ms step, about $0.7–1.3k per run unless speed is bounded.

### H4, Face Morphogen, deeper (from Fn3; most original for CH1, close second for CH3)

**What changed.** Feelings are patterns on a sheet shaped like her face and body, which grows with fixed weights. The need now acts only through a **seek layer** whose production and outputs are multiplied by an exact on/off gate, with no noise: after satiation two runs are bitwise identical (the parent held a seeking display for 1,200 s). Bids, five outcomes, the still face and **located hurt** at the bid's body site (mouth, larynx, gaze), erased there by repair. A still face lowers his availability, capped at the absence rate (0.416 per day, as if he left; CF1's own term gave 0.745). Hurt no longer speeds the leak by default (0.396 against 0.745). The history claims, re-run in 2-D, are narrowed: grown sheets keep 5 spots against 26 formed directly; a strong event leaves a **local** mark at its site (10/10); the whole-layout claim is withdrawn; nothing holds near pattern onset. Growth follows her contingency learning (300–600 lived hours).

**What is now possible.** CH1: development changes *what* she can feel; a life in which nothing she does is answered grows slowly; individuality from local marks plus early noise; mood as whether a feeling stays where it landed; "she stopped smiling at him but still talks to him".

**Checks (CH3).** Reproduced: the onset threshold 8.94, growth in 1-D and 2-D, the dose marks (0/5, 2/5, 5/5), the four mood regimes. One label wrong (g = 0.25, not 0.35). New: a feeling is held locally only for a mood setting of about 0.215–0.225, about 8 % of its range; and the grown adult is "a stretched juvenile", so the layers that differentiate carry no history.

**Principle issues and repairs.** CH3: exact zero depends on an unstated point, whether the shared reaction reads the seek layer; repair, a block mask. A cold but present partner stops her missing him; repair, count cold answers in availability. CH1: repair erases hurt at the first warm answer, removing the reunion carry-over (negative affect does not recover, d = 0.04; carry-over d = 0.49); hurt only at the motor site; contact only pulls the sheets together; no maturation floor.

**Most important remaining repair.** CH1: repair as a dose with finite speed, and hurt also where it is felt. CH3: the block mask.

**Cost.** About 31M trainable plus 22M frozen; $275–560 per run; programme $1.1–2.3k; 5–12 ms per frame, ≤ 0.6 GB. Not revised.

### H5, the Folded Body, deeper (from Fn4; most original for CH2, close second for CH4)

**What changed.** The body is a lattice of two-state creases with closed-form hold times. CF2's suggested gradient fails on a coupled chain from two of three starts; the exact gradient plus a local floor succeeds from all three. Need chains now count down (one-phase infeasible, slack −0.106; two-phase 0.062; 1,000/1,000 sequences exact). A covered fold cannot open while a later overlapping fold sits on it (0/2,000 violations; Fn4's version opened in 0.99 h). Exact zero: 0 of 11,015 sated ticks. Counting is no longer claimed unique. New: intensity as plies, provenance ("partly his"), reminding by resemblance, grievance stacks, and hurt that **pins** intake from him until repaired in the same matter.

**What is now possible.** CH2: "the third time he cut her off", "we never dealt with the first thing", "I can't take in your warmth until you address this", "repair unwinds in reverse" as properties of one layer. CH4: a content-keyed last-in-first-out lock enforced by the dynamics, the most portable primitive of its three.

**Checks (CH2).** The answer measure is confounded: with a true effect of zero, regressing on her snaps gives **+0.42/+0.25/+0.09** at 0.33/0.67/1.33 s; on a snap minus its probability, −0.001/−0.004/+0.001. In 32-bit floats a deep crease's rate underflows to exactly 0; logging every random draw costs 3.5 GB per hour; pre-aging costs about +1.6×. CH4: the "computed" lever adds no expressiveness over a gated gain.

**Principle violations and repairs (CH4).** The still face speeds the bond's leak, which raises long-run intake (CH4's toy, own parameters: 1.60× against 1.00×); repair, H3's debt. A pinned hurt can leave the bond with him unsatiable indefinitely; repair, a pin that ages or expires. "Hurt" is a named crease class (mild).

**Most important remaining repair.** CH2: the snap-minus-probability instrument (it feeds s_ans, cold evidence and liveness). CH4: the still-face debt.

**Cost.** About 21M trainable plus 22M frozen; $55–145 per run fused; programme $550–1,450; 2–6 ms, < 0.5 GB. **CH2:** $70–190 with cached pre-aging; programme $650–1,800; most M1 headroom of its three.

### H6, the Secure Base, deepened (from Fn5)

**What changed.** The bond is met by confidence of being answered. The working model now sits inside the core as twelve **confidence heads**: memory heads that also carry their uncertainty and how fast it changes, updated at her acts on a counted-event clock. **Felt security** lives only inside the need, in a twin no network reads. A volatility cap lets the worst temperament satiate on 85.5 % of counted events against a partner answering 90 % (99.8 % with a repaired history); s_ans only sets speed (7, 13, 29 bids at 1, 0.5, 0.25). A **contact integrator** gives longing in an announced week apart (deficit 0.32 at 7 days for the less secure, 0.12 for the more secure). Hurt is sized by the stake, with the right rejection-sensitivity sign (0.04 after a responsive history, 0.37 after a rejecting one; Fn5 0.95, 0.59). Repair holds part of a rupture **pending** (0.02 now against 0.07). Approach and withdrawal compete, so a frightening haven raises both. A caregiving mirror gives mutual co-regulation.

**What is now possible.** CH1: four attachment-like regions from answer histories alone; habituation of being answered, which H2 and H4 lack; knowing without feeling after loss. But the anxious-like region lacks its anger, and the "frightening" region is inconsistency, not fright.

**Checks (CH4).** The worst corner reproduces (85.8 %), but the contact term lifts the confidence needed up to 1.03: events sated fall to 0.609 after 1 day apart, 0.239 after 2, 0.034 after 3, **0.000 after 5**. Only warm contact then ends the pull, and a calm, attentive partner who does not smile never does.

**Principle violations and repairs.** CH4: satiation depends on warm contact, against switch (g)'s setting that a calm answer satisfies; repair, contact intake from non-cold attentive presence, or cap the needed confidence. The safe haven reads felt security at satiation and still scores drafts; repair, compute it from the knowing heads. The hurt-avoidance tilt is a hand-written choice preference; repair, hurt as a body load with learned relief. Snippet placement unstated. CH1: the latent flow writes into the core's memory, breaking literal exact zero; repair, H2's overlay. About a quarter of ordinary partners answer below the satiation rate.

**Most important remaining repair.** CH4: contact satiation by attentive presence. CH1: the overlay latent.

**Cost.** About 100M parameters; $200–330 per run; programme $1.2–2.2k; 0.9–1.3 GB, 6–12 ms per 66.7-ms frame plus 150–250 ms rollouts in a worker. Cheapest to train of its three.

---

## 3. Findings shared across designs

**Exact zero is now an architectural identity in all six** (CH3): the need's only route to behaviour carries an exact zero factor. The remaining leaks are routes it misses: her read-back face (H2), the carried latent (H6), an adapter's loss term and need-disc structure (H3), the shared reaction (H4). CH1's rule for all: every need-driven change in a memoryless overlay, her own body read through an efference copy.

**What must hold before any §7 question is put to you** (bearing on §7(a), (e), (g)):
- **s_ans = 0 and satiation (CH4).** At 0 only his unprompted warmth feeds the bond; against a responsive partner whose warmth is nearly all identified answers, the bond **cannot** satiate. H3 and H5 claim "whatever s_ans" and are wrong at 0; H6 states the case but not that it can be unsatiable. Repair: say so, or offer [ε, 1] with a stated ε.
- **Contact satiation and smiling (CH1, CH4).** In H6 after a few days apart, and in H2 for a reserved partner, satiation needs warmth above his rest; a calm, faithful, unsmiling partner never satiates her. H5's pinned hurt and H6's below-threshold partners can also leave a per-person bond that never ends.
- **Still face and intake (CH4, CH3).** A still face must not raise long-run intake: H5's leak speed-up does; H4 caps it at the absence rate; H3 uses a debt. And coldness in his presence must count: in H4 a cold present partner stops her missing him.

**Other shared findings.**
- **Rejection sensitivity is a trait** (CH1): H6 carries it across partners through a shared self prior; H2 and H4 do not.
- **Expected and unexpected separations differ** (CH1): H2 and H4 treat every goodbye as a loss; H6 does not.
- **Repair is a dose** (CH1): H4 erases hurt at once, H2 partly; H6 handles it best.
- **Escalation together** (CH1): only H2 expresses both settling and escalating; H4 and H6 only pull together or damp.
- **Pre-aged starts are under-costed** (CH2): H1 up to about 5× the main compute, H2 +45 %, H5 +1.6×; repairs bring them to nil, +3 % and +0.3×.
- **Need maps cannot be learned from Seamless** (CH2): they may learn a session-time code; add a time-shuffled control arm to the first gate and freeze them at an innate prior below 0.002 nats per frame.
- **Small K9 gaps:** H1 and H2 count answers from 0.1 s and 0.2 s, not 0 s (harmless, to be stated); H2 leaves top_p unwritten; H6 does not place its snippets.
- **Designers corrected their critics** with numbers: H1 (CE3's lead repair is identically zero), H3 (CF3's wall repair leaked), H4 (CF1's still-face term raised the ceiling), H5 (CF2's gradient fails on a chain).

**Fixed prompt notes awaiting your later approval** (none approved; each design runs without):
- **H1:** only if the approved text lacks a snippet place: *"Earlier moments from your conversations with this person, quoted exactly:"*
- **H2:** replacing the snippet framing: *"Earlier moments from your conversations, in the words that were said:"* then three lines `[{date} {time}] {speaker}: "{verbatim utterance}"` in time order.
- **H3, H4, H5, H6:** none.

---

## 4. The map after rounds A–H

Neutral; no choice implied. Each line with the next deeper step its critics name.

- **Braids (C3 → E1 → H1; Gx1 crosses it with the joint pair).** The transport's invariant form as its norm, total mass ≤ 0.9, masses as a dial between order layers; G0 with the transport's own crossing count; G0′ at its real feature count; closed-form pre-aging; the fused kernel on the M1.
- **Held frame (C4 → E2 → H2; Gx2, Fx1 as cousins).** The remembered support and a departure test split by expected and overdue; the M1 tick before stage 1 at one rate; release when the audience leaves (G6) on released features; then a second frame for him.
- **Vortices (Fn1 → H3).** Read gates and the adapter mask; a speed bound; rail stirred by turn-level acts only; then an "exchange strip" so being met is a common event.
- **Growing face sheet (Fn3 → H4).** The block mask and G3; a four-history attachment toy with dose-like repair; 2-D sweeps for a regime where grown adults both differentiate and keep marks; a signed contact matrix.
- **Folds (Fn4 → H5).** The new instrument; precision fixes; the still-face debt and an ageing pin; then the covering order alone on a synthetic nested-repair task against masked attention.
- **Secure base (Fn5 → H6; Gx3 crosses it with held acts).** Contact satiation by presence; safe haven from the knowing heads; learned withdrawal; the overlay latent; a satisficing-bandit comparator.
- **Not deepened in round H:** the watershed (C1 → E3), resonance (P7 → B5 → D5 → E4), the joint pair (F2 → B2 → D2 → E5 → Gx1), nucleation (Fn2), the living learner (D3 → Fx2), chemistry (D1 → Fx3) and round G's new lines (Gn1–Gn5). Their next steps stand as in reports 27–29.

---

## Errors or gaps in candidates.md's round-H section

Picks, close seconds, reviewers, the fatal column and most figures check out. To correct:

1. **"Online adapters must not train while a need is sated"** misstates CH4's H3 O1: the fault is H3's adapter keeping a loss term on a sated need's zero target, and the repair masks that term. H1 trains its self adapter *only* on sated frames, which CH3 accepts. It is a finding on H3, not a shared one.
2. **H1, "CH2 agrees":** only with CH2's closed-form pre-aging; as written, pre-aging is up to about 5× the main compute.
3. **H5, "1.6×":** CH4's toy with his own parameters (H5 gives none); the sign is the finding.
4. **H6, "→ follow switch (g)":** CH1's wording; CH4's repairs are contact intake from non-cold attentive presence, or a cap on the needed confidence.
5. **Row omissions:** H3, CH3's cost at a 10-ms step; H4, CH3's narrow local-holding window and history/differentiation trade-off; H2, 10-Hz training against 15-Hz live; H6, unstated snippet placement. Sizes appear only for H5 (H1 ≈ 35M, H2 ≈ 20M, H3 ≈ 27M, H4 ≈ 31M + 22M frozen, H6 ≈ 100M).
6. **Shared findings omit:** CH1's rejection sensitivity as a trait, expected against unexpected separations, repair as a dose, escalation; CH2's under-costed pre-aged starts, unlearnable need maps, answer floors.
