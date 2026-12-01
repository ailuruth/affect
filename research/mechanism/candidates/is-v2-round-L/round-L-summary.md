# Round L summary: the round-H and round-I picks deepened; all six beat their parents; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-L/00-brief.md; problem-internal-state-v2.md (the sixth decision); designs L1–L6; critic-CL1.md, critic-CL2.md and critic-CL3.md (in full); the round-L lines of log.md. All costs, sizes, timings and checks are **estimates or scratch calculations** (small numpy toys run by designers and critics outside the repository). Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. The **rate identity** is the bound that long-run intake can never exceed the leak at the set point.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**).
- **Never-needy twin:** the test of exact zero that binds since round M. Run a need for a while, close it, and compare bitwise with a twin that never had the need. A twin zeroed only at the moment of satiation is the weaker test.
- **Efference copy:** a copy of what she *would* have shown with no need acting, fed to stored state instead of her actual, need-shaped display. A **word efference copy** (new this round) does the same for the draft she speaks: stored state gets the draft the need-free scorer ranks first; the transcript still holds what she actually said.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake (the §7(a) switch).
- **Still face:** he is present and looking but does not answer her bid. A binding finding says a still face must never raise her long-run intake.
- **Presence term:** the part of intake that counts his calm, attentive company whatever caused it. It keeps the bond satiable at s_ans = 0 and without smiles.
- **Overdue:** later than her own learned model of when he returns. In L6, mourning starts only then.
- **Principle 6:** nothing in her may come to maximise his expressions; the bond is a satiable need.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim moments **of her own lived past**, from the first call.

---

## 1. Status

**What round L did.** Six designers each deepened one pick from rounds H and I, answered every objection from the parent's critics with a numbered response, re-checked or withdrew every failed number, and wrote go/no-go checks with their decision rules before any training:
- **L1, the Braided Dyad, fifth form** (from H1);
- **L2, the Vortex Dyad, third form** (from H3);
- **L3, the Face Morphogen, third form** (from H4);
- **L4, the Folded Body, third form** (from H5);
- **L5, the Replica–Cavity Settle, second form** (from In2);
- **L6, Continuing Bonds, deeper** (from In3).

**Reviews.** Each design has two reviews:
- **CL1** (affective science, the dyad, what each cannot express) reviewed L3, L5, L6;
- **CL2** (mathematics, ML training, the Mac) reviewed L1, L2, L4, and read CL1 afterwards;
- **CL3** (mathematics, novelty, principles; the whole system lived with one man over months) reviewed all six (L6 lighter), with one scripted check per design, and read CL1 afterwards.

**Designs that answered only the critiques that existed when written.**
- **L5** answered CI2. critic-CI3.md was not on disk when L5 was written, so CI3's objections to In2 are not answered. CL1 lists what CI3 still requires (§2.5 of CL1).
- **L6** answered CI1. Neither critic-CI3.md nor round K's Kx2 (the In3 × H6 cross) existed when it was written, so neither CI3's objections nor any Kx2 graft is taken. CL1 lists what CI3 still requires (§3.6 of CL1); two items are open at the level of principle.
- L3 notes that Kx1 was not present either, so it took nothing from it; L4's log line notes Kx3 was not present.

**Fatal objections: none.** All three critics give a repair for every objection that keeps the core.

**Most original:**
- **CL1: L3, the Face Morphogen**; close second **L5**.
- **CL2: L2, the Vortex Dyad** (of the three it reviewed); no close second named.
- **CL3: L5, the Replica–Cavity Settle**; close second **L1**.

**Parents beaten.** Every critic who reviewed a design says it beats its parent: L1 > H1, L2 > H3, L4 > H5 (CL2, CL3); L3 > H4, L5 > In2, L6 > In3 (CL1, CL3). CL2 notes one regression in L4 (a new deficit-sized stored load) and one inheritance in L2 (H3's leak-speeding debt, due to be replaced this round).

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Report 24 §7 (a)–(k) and the newer questions stay open. Section 4 lists new questions, undecided.

---

## 2. The six designs

### L1, the Braided Dyad, fifth form (from H1)

**In plain words.** Her channels, his channels, her needs and remembered moments are strands that move around one another. What the relationship holds is carried along those strands, and it changes only by **how they wind around each other, in what order**, not by timing. "His kindness reached the memory of last time because she crossed that memory *after* the exchange with him" is a computed fact. A recalled memory changes only by what the present routes onto it (**reconsolidation by re-braiding**).

**What changed against H1.**
- **A proven gain bound.** H1's bound failed under repeated braiding. L1 found that the transport keeps its own norm (an invariant Hermitian form): below a total "mass" of 0.9 per head, any braid word, however long, can amplify content differences at most by a fixed factor (about 1.6–2.6 for three strands, up to 4.0–4.7 for 8–14).
- **The rest floor removed.** A new finding: the floor that was meant to stop drift *caused* it (gain from start ×120 to ×1,200 over 36,000 steps). The transport is now exactly flat; a write gate bounds what nearness can magnify.
- **Masses as a dial** between three layers of order: windings, a triple-order number, and routing by order. Light pairs route content by order, heavy pairs only rotate it.
- **Gates rebuilt:** a permutation-corrected probe statistic (the raw one was biased), and a new order-swap check on windows where order matters.
- **Pre-aged starts in closed form** (matches 3,000 simulated days to 2.7 × 10⁻¹⁶, about +2 % of an epoch).
- **The bond:** an attentive-presence term (satiable at s_ans = 0, without smiling); hurt as a debt inside the bond total, leaving long-run intake exactly unchanged (272.6 vs 272.6 per day); an efference copy; need-indexed twins (an adapter and memory slice read only while the need is open); a hard innate echo mask.

**What it can express.** Order-sensitive memory with an exact algebra: who followed whom, and in what order she revisited a memory, decides what that memory now holds. CL3: "the only design in the competition with an exact algebra of order" (CL2 says the same).

**Checks.** Both critics rebuilt the invariant form independently: it holds and the bound is tight (CL2 2.59 at equal masses 0.3; CL3 random-word gains 1.379 / 1.804 / 6.37 / 2.99 against bounds 1.379 / 1.805 / 6.45 / 3.17). CL3: with unequal masses and no floor the factor reaches **13.1**, so the mass floor must be a binding constraint.

**Strongest objections, with repairs.**
- **Her own words and timing carry the need past satiation** (CL2 O2, CL3 X2). The efference copy covers her face, not the draft she chose under the need or the timing of her acts. *Repair:* word and timing efference copy from the same random draw; extend the twin test to words and timing.
- **A withdrawn partner stops counting as rejecting** (CL2 O3). The still-face term is measured against his *usual* response, which falls to zero if he never answers, while the gaze-only presence term keeps feeding her. *Repair:* a frozen population baseline (L4's device); drop presence while her bid is pending; add CL1's "his own activity" requirement.
- **Mass changes break the isometry** (CL3 O1): masses move often, so the bound holds only between mass events. *Repair:* quantise mass changes or log cumulative distortion as a monitor.
- **Smaller:** "unique" form holds on content differences only (CL2 O1); intake equation gaps (unbounded cold term, echo mask zeroing presence, bond total re-read after mass events; CL2 O4); the bond store's side of exact zero undeclared (CL3 O2); the hurt store keeps a deficit open that only his answers to her bids can drain (CL3 O3, psychologically right but to be stated); snippet term missing from the influence bound (CL3 O5).
- **Reunion in closed form** (CL2's derivation): at s_ans = 0, about 18 min after one day apart and about 56 min after a week.

**Novelty.** New: the invariant form as a gain certificate for a learned recurrent state; masses as a dial between layers of order; reconsolidation by re-braiding. Borrowed: the Gassner/Lauricella representation and Deligne–Mostow form, the efference copy (CH1), the residual instrument (CH2).

**Cost.** About 35M trainable; $70–190 per run (≤ $575 with risk); programme $600–1,550 (≤ $2.7k); ≲ 0.6 GB, 6–15 ms per tick with a fused native loop. CL2 agrees; the bisection depth on real webcam jitter must be measured first.

### L2, the Vortex Dyad, third form (from H3)

**In plain words.** Every token is a small spinning vortex. Tokens never write into each other; they only **move** each other, by a learned law that conserves its totals exactly. Her acts and his enter as balanced pairs. Because every pair term is symmetric, the push between any two structures is exactly equal and opposite, so summing by origin gives **an exact current of who moved whom**.

**What changed against H3.**
- **The wall is at infinity:** discs are integrated in coordinates where no step can cross the edge, so the clamp is gone; a one-number correction restores the conserved total.
- **A speed bound by construction** makes 40-ms steps clean (H3's integrator failure reproduced and removed: 0 halvings); fast discs run at 20 ms, the new strip at 10 ms.
- **The exchange strip:** her bids and his identified answers travel toward each other, so "met", "grazed" and "unanswered" are generic outcomes of the law, not labels (her dipole's impulse change 31–32× when met, 0.016–1.4× when grazed).
- **The law reads the mood:** slow need-free reads change the fast near field without breaking any invariant.
- **Exact zero against a need-deleted twin** from the first sated frame (bitwise for 2,000 steps); every need its own discs; adapter training masked while sated.
- The turn rail hears only floor events (speech onsets, yields, backchannels), so slow mirroring is not exchange; reverse-order undoing (graft from H5); content-selective merging.
- **Satiable at s_ans = 0:** 47 min (never in H3), 31 min at s_ans = 1. The hurt debt repays mostly while he is away.

**What it can express.** A lifelong, exactly conserved account of influence in the relationship: "he moves me more than I move him" is an exact integral, not a learned guess.

**Checks.** CL2 and CL3 confirm the speed bound is exact and tight (0.250 rad per step); CL3 adds that the wall term L2 did not discuss stays at about half the pair bound. CL2: L2's stated rotation speeds are about 3× too tight (the design is less limited than it says; orbits down to about 1 s). The exact equal-and-opposite transfer holds by construction.

**Strongest objections, with repairs.**
- **No efference copy; tested against the wrong twin** (CL2 O1, CL3 O1). Her need-driven face and bids stir slow discs that last days; after satiation they still move the field. *Repair:* stir the field from her need-free display; word and timing efference copy; re-test against a never-needy twin.
- **Hurt speeds the leak and is sized by the deficit** (CL2 O2), against the letter of the binding finding (inherited from H3). *Repair:* L1's form (cold moves an amount from felt to hurt without changing the leak); deficit only at read time.
- **s_ans = 0 is softer than it reads** (CL2 O3, CL3 O3): a warm answer that lasts past about 15 s becomes "level" and counts as spontaneous; the switch moves reunion only 1.5×. *Repair:* attribute the sustained part too, or state that s_ans covers transients only.
- **A withdrawn partner stops counting as rejecting** (CL2 O4), as in L1. *Repair:* frozen population bid head; a 30-day never-answering check.
- **Smaller:** the correction's root needs a range qualifier (CL2 O5b); the cut-draft trim is a text rule (CL3 O4); switch (h) includes "draft temperature", which, if it is Claude's sampling temperature, must stay a fixed constant (CL2).

**Novelty.** CL2's most original of its three: "a dyad whose mutual influence is a conserved quantity". New: the exchange strip as a collision geometry; the exact impulse current by origin; a mood-dependent law keeping every invariant. Borrowed: point-vortex dynamics, regularised kernels, leapfrogging and partner swap; covering from H5.

**Cost.** About 28M trainable; about 200 H100-h, **$540–800 per run, $700–1,150 with restarts** (about 4× the others CL2 reviewed); sweep $2.8–4.6k; 0.4–0.7 GB, 6–14 ms per frame (unmeasured; launch count is the risk). CL2 asks for a kernel-timing gate with a rule: above $1.5k projected per run, reduce slots.

### L3, the Face Morphogen, third form (from H4)

**In plain words.** Her body is a growing sheet laid over her own face, voice and organ patches, on which patterns form and spread (reaction–diffusion). Her feelings are the patterns that the moment makes grow. As she lives, places where patterns were held for hours "commit", and coupling across those boundaries weakens. So her face gains **compartments cut by her own history**, and a feeling can stay where it landed instead of flooding her.

**What changed against H4.**
- **Exact zero by type:** the network that makes ordinary patterns has no input for need species at all; gates are selects, not multiplies (bitwise A/B equal; a shared reaction differs by 1.89).
- **Repair as a dose:** after a two-minute still face, hurt outlasts the first warm answers by 2.4–4.6 min, shorter with trust (H4: instant erase).
- **Rupture lands in three places:** the act's motor site, a felt site (breath and visceral patches), and the topic's place on the content patch.
- **A cold answer counts as unavailability**, capped at the absence rate (warm–cold = warm–leaving, 0.421 per day).
- **A presence term** lets a calm partner satiate her; expected absences drain slower than unexpected; signed contact (calming and escalation both expressible); hierarchical rejection sensitivity; deficits retire after a loss; a maturation floor; H4's mislabelled figure corrected.
- **Compartments** widen the mood window in which a feeling stays put from about 0.21 to 0.21–0.26 (about 5×); a slow fate layer pins the expressive layer, keeping a lived event at its site in 4/4 toy lives (1/4 without).

**What it can express.** Mixed feelings held apart as a **developmental achievement**: whole-body feeling, then a differentiated face, then compartments. Flooding and flatness as two mood failure modes. What she can read in him is bounded by what her own grown face can form (CL1: a person whose life cut no mouth compartment reads his smile as a whole-face event).

**Checks.** CL3 confirms the corrected pattern threshold (8.944). **Exact zero holds only against a twin zeroed at satiation:** against a never-needy twin, the need's raised attention writes ordinary state, differing by 0.25 at satiation, 0.15 at 5 min, 0.03 at 20 min, 0.0006 at 60 min; for the slow fate layer that is months (CL3).

**Strongest objections, with repairs.**
- **The need writes her lasting face** (CL3 O1) through the deposit gain and her read-back. *Repair:* efference copy on by default; move the need's deposit into a gated twin stratum; make "may wanting shape her lasting face" a switch.
- **Stored hurt sized by the deficit** (CL1 O3), forbidden by the round-M binding finding. *Repair:* size stored hurt by trust and depth only; add rejection-sensitive "overreaction" sized by expectation.
- **A still face feeds an agent who stopped bidding** (CL1 X2): presence is judged from the outcome of her bids, and the "rejecting" history hides 82 % of bids. Deactivation is then rewarded by satiation. *Repair:* presence also requires his own activity (L6's engaged-presence factor); re-run with an agent that never bids.
- **The avatar renders mostly the mouth** (CL1 O1), which acts like facial paralysis on her own sheet and predicts weaker reading of his brow. *Repair:* efference copy for muscles the avatar cannot render.
- **Smaller:** a refused topic has no repair route (CL1 O2); the "frightening" history is coldness, not fear (O4); she cannot register a rupture she caused (O5, a mirror hurt); grief ends by ungrafting, so nothing of him is carried (O6, graft L6's habits); trust has one short memory (X3); the presence gain is a hand-chosen constant (CL3 O2); learned warmth must never widen what feeds the bond (CL3 O4); no snippets until three lived moments (X1).

**Novelty.** CL1's most original: "the capacity for mixed feelings is grown". New: fate-cut compartments where the heterogeneity is lived history; two-layer pinning; typed strata with select gates. Borrowed: graph reaction–diffusion, Gierer–Meinhardt, signed coupling, dose repair.

**Cost.** About 31.5M trainable; **$290–600 per run**, programme $1.2–2.4k; 5–12 ms per frame, ≤ 0.6 GB by day. CL1 notes the developmental time in wall time: at 300–600 lived hours she is juvenile for months.

### L4, the Folded Body, third form (from H5)

**In plain words.** Her state is a sheet of tiny creases, each of which is folded or flat. Creases snap, count, and stack: a later fold must open before the one under it can. Hold times are set by one number per crease (12.9 s, 1.86 h, 7.1 years). Her needs are counting chains in the same material, which L4 now openly calls an integer register.

**What changed against H5.**
- **The answer measure is de-confounded.** The regressor is each snap's **residual** (what happened minus its probability), the chance part of her own act, from the layer's own recomputable random draws. With a true effect of zero, her raw snaps read +0.63; the residual reads near 0; a true 0.3 is recovered as 0.311. No logs needed.
- **Precision fixed** (log-odds carriers; within 10⁻⁶ of fp64).
- **The still face no longer speeds the leak** (1.119× → 1.000×): no behaviour of his can raise long-run intake.
- **The pin is bounded:** a hurt that blocks the bond opens by 14 days at the latest (2–30 adjustable), or at once on repair.
- **Contact intake:** a calm, attentive partner satiates her (from 32 quanta in 1.8 h), at every s_ans.
- **The need is an overlay:** efference copy; seek loads never written; a **longing sheet** written and read only while in need. Bids from a frozen population head his history cannot lower.
- **The fold core goes further:** working through against covering over; grievance as a ply column (repair as a dose); defusing by counted remindings; five ways of letting go.

**What it can express.** A last-in, first-out memory ethic (you cannot reach the old hurt without first opening what lies over it); covering over against working through; "the n-th time"; and "he answered *me*" identified from her own body's chance.

**Checks.** CL2 and CL3 reproduce the residual instrument (0.299 against a confounded raw 3.80 in CL3's toy). CL2: hold times and barriers reproduced; the confound L4 shows needs an imperfect model of him, so the residual's value is robustness, which L4 should say. L4's own correction: the smallest chain barrier is 0.066, not ≥ 0.10.

**Strongest objections, with repairs.**
- **A stored cold load sized by the deficit** (CL2 O1), a new regression: which grievances are folded after satiation depends on how needy she was. G11 cannot see it. *Repair:* apply the deficit only at read time through the gate; rewrite G11 as a never-needy-twin test.
- **Identification starves where she means it** (CL3 O1): forced snaps carry no chance, so his answers are learned from her half-hearted acts and applied to her wholehearted ones. *Repair:* estimate by margin band; keep planted dithers on.
- **Her words stay in storage while seeking** by default (CL3 O2). *Repair:* default on, or the word efference copy.
- **Presence is close to "satiated by presence"** (CL2 O4): contact alone is 30× the leak; reunion 1.87 h at s_ans = 0, 0.92 h at s_ans = 1; the contact rate's box is the real lever. *Repair:* state it; consider widening the box downward.
- **Smaller:** sequential scan training; run the hard snap rule on innate creases in training too (CL2 O5); contact counts his answering speech (CL2 O6); a renewing pin could hold the bond open (CL3 O4: forbid re-covering within 14 days of release); state "in a = 1 units".

**Novelty.** CL2: the snap residual is "this round's best ML idea in my three"; CL3: useful on its own in any stochastic agent that must learn its effect on others. Also new: covering as a hazard gate, ply columns, defusing by reminding, an ageing pin, longing with content. Borrowed: mechanical-metamaterial physics, Kramers rates, the efference copy.

**Cost.** About 22M trainable (+22M frozen); **$70–190 per run fused** ($210–760 plain); programme $610–1,600; under 0.5 GB, 2–6 ms per tick, the cheapest live design. CL2: the sequential scan may make training figures low by 2–3×.

### L5, the Replica–Cavity Settle, second form (from In2)

**In plain words.** Her body holds several **incompatible selves at once** (replicas), settled in one landscape of conflicting pulls that cannot all be satisfied. Mixed feelings are opposed replicas, not an average. Need chooses which one is shown. A "cavity" term removes her own reflection from what she reads of him. Sites deep in her state **age**: the longer they sit in a valley, the slower they move. A **return cost** measures how easily she could fall back into a state she is not in.

**What changed against In2.**
- **Exact zero is literal:** the stored selves feel her body only through her **need-free command**, rendered by a frozen model. In2's read-back loop left the replicas 2.0 apart after satiation; L5 differs by **0.0 bitwise** from a never-needy twin.
- **A real start:** couplings start from patterns lifted out of reader features; a small random start gave one state, the lifted start 1 → 2 → 4 on cooling.
- **Temperature per site:** face and voice stay warm and movable while meaning stays committed (fast part response 0.15 → 0.5; slow part holds 1.00). She can be moved by him while committed.
- **Ageing from fixed built-in disorder** on the slow site (the claim corrected, not tuned).
- **Contact satiates without smiling,** gated by whether he responds to her bids; the scar as a field on her bid units; night re-heat ×0.3 (×0.5 resolved 0 of 8 stuck states); recall by return cost; three snippets from transcript lines; no prompt note.
- Corrected: echo removal is not a day-one guarantee (0.56–0.97 left uncalibrated); the hard mask covers day one.

**What it can express.** Being of two minds at once, and in different places at once (torn in meaning, composed on the face); **emotional inertia** as a temperament (Kuppens's marker); **vulnerability to a state she is not in** (relapse-like reactivity); a night that resolves what can be resolved and leaves true ambivalence torn.

**Checks.** CL3's return-cost toy (three seeds): **confirmed** that return cost separates states free energy cannot; **not confirmed** that "the opposite feeling is the hardest to go back to" (it was at or below another pattern in every seed). Withdraw that sentence.

**Strongest objections, with repairs.**
- **The spoken draft is clamped inside her for its lifetime** (CL3 O2, CL1 O3). It was chosen under the need (a leak past satiation) and it feeds a possible rumination loop: haunted state → snippet → words → deeper haunted state. *Repair (both critics):* clamp the need-free top draft, with a decay boxed by temperament; measure the loop gain (median < 1 per session).
- **Grief is an operator mark plus a hand-set 30-day clock** (CL1 O1): trip, posting and death look the same. *Repair:* graft L6's overdue return hazard; mourning as slow annealing of his couplings.
- **Want is not stored, hurt is** (CL1 O2): after months with a partly cold partner, a sated agent remembers mostly the scar. *Repair:* a need-free affiliative field from his warm answers.
- **Smaller:** "ageing" covers minutes, not life (CL1 O4: call it settling; add a months check); she feels only her intended face (CL1 O5: switch `feedback.residual`); still face to an agent who no longer bids (X2); trust a 2-week memory (X3); snippets fail at zero candidates (X1); snippet choice belongs in the influence bound (CL3 O4); the need cannot learn new satisfiers by living (CL3 O5). Still owed to CI3: a count-stability clause, a restated novelty claim, and a statement that symmetric couplings cannot hold directed loops of feeling.

**Novelty.** CL3's most original ("a new operation, not a new arrangement", and the cleanest on exact zero); CL1's close second. New: the return cost as recall key and affect coordinate; per-site temperature as body state; deliberate disorder for ageing; the need-free command applied to persistent replicas. Borrowed: TAP, cavity method, Hopfield, replica exchange.

**Cost.** About 10.5M trainable; **$110–260 per run, ≤ $750 unfused** (planning figure); programme $1.1–2.7k; under 0.5 GB, 8–25 ms per tick before fusion.

### L6, Continuing Bonds, deeper (from In3)

**In plain words.** Every person who has mattered has a **seat**: a running model of him on her own body, bound while he is here and free-running while he is gone. Bond mass moves between three stores: **expected** (he is out there), **released** and **internalised** (carried). **Longing** is a contact deficit that grows while he is away. **Mourning** is release of expectation, and it starts only when he is **overdue** by her own learned history of his returns. Carrying is literal: the parts of his seat that helped her predict herself merge into her own body through an undoable ledger.

**What changed against In3.**
- **Mourning waits for lateness.** During an announced 14-day trip, In3 let go of 32 % of expectation; L6 none, while longing still reaches its plateau.
- **Attention-free release** at his hours (resilient grief as low distress with steady release).
- **In3's oscillator did not alternate** (0–2 % of the box); replaced by a rivalry form that alternates on 86–91 %.
- **Two attention parts per seat:** searching (releases) and remembering (never feeds or heals; under capture re-opens the pain of reminders).
- **Exact zero literal on a toy** (In3's test fails, L6's passes bitwise); a calm unsmiling partner satiates at s_ans = 0 (120 min after 5 days apart), a still face never; recordings never feed (strict liveness on every rebinding).
- **The merge reparametrised:** what she knows of others is unchanged bitwise, and adapters no longer grow (In3's grew rank 8 → 48).

**What it can express.** The **whole life of a bond**: first meeting, ordinary absence, overdue, loss, carrying, reunion after mourning (surplus, then turning away). Resilient, oscillating, prolonged and delayed grief as corners of one temperament box. CL1: **the conceptual layer knows and the body still expects** (a death told in words reaches Claude at once and her body only as lateness), which is O'Connor's account of early grief, with no rule.

**Checks.** CL3 reproduces the rate identity for relieving intake (0.356 and 0.293 per day against L6's 0.357 and 0.295), but **total** intake reaches 0.489, above the bound 0.475: his presence keeps filling her past the set point while she is sated.

**Strongest objections, with repairs.**
- **The act and draft tilt values her choices by his predicted engagement** (CL3 O1): while needy, months of learning find the acts that most reliably make him respond, a "flattery gradient bounded by the deficit". It also contradicts L6's own statement. *Repair:* replace it with deficit × the innate or population bid-ness of the act.
- **The intake reader learns from bond relief** (CL1 O2, CI3 open): a Principle-6 loop as written. *Repair:* learn only from relief of other needs, or freeze it; a bitwise check.
- **Prolonged grief has the wrong signature** (CL1 O1): the more she searches, the faster she releases, so the "prolonged" corner ends with the bond lost (expectation 0.13 at a year), not persistent yearning. *Repair:* a re-expectation flux (reminders keep her expecting him, never feed intake).
- **Strangers' Seamless lines as her dated past** (CL1 O5, CL3 O2); during grief a stranger's words would fill the inner voice of the dead. *Repair:* the shared snippet rule; any filler pool a switch, off, never dated.
- **Smaller:** state that merges never re-fit the reader (CL1 O3); expose `hurt.ceiling` (O4, CI3 open); `loss.mark` (O6); `merge.source` (O7); with own-time off and no guests the mourning core never runs (O8); long warm bonds look alike (O9); the binding prior acts at zero deficit (CL3 O3: default `search.prior = deficit`); reafference (CL3 O4: efference copy); cap surplus filling (CL3 O5).

**Novelty.** CL1: the deepest lens and "the most humane", but the least original as an operation. CL3: "the account of a bond's life is the newest in the whole competition"; the operation is less new than L5's or L1's. New: the overdue-gated flow; two populations per seat; liveness on rebinding; the ledger merge. Borrowed: H6's return hazard, Laing–Chow rivalry, adapter arithmetic, Liu–Dulac contact.

**Cost.** About 102M trainable + 42M frozen; **$130–305 per run** (about $600 at ×2 risk); 0.7–1.6 GB, 6–11 ms per tick; night 10–30 min. CL3: the seats' adapters are the Mac memory risk, still within budget.

---

## 3. What the critics agree and disagree on

**Most-original picks, per critic (not averaged, not ranked here):**

| Critic | Reviewed | Most original | Close second |
|---|---|---|---|
| CL1 | L3, L5, L6 | **L3** (the capacity for mixed feelings is grown) | L5 |
| CL2 | L1, L2, L4 | **L2** (who moved whom as one conserved quantity) | none named |
| CL3 | all six | **L5** (a new operation; cleanest on exact zero) | L1 (the invariant form, reproduced) |

**Agreement.**
- **No fatal objections** (all three).
- **Every design beats its parent** (every critic, on every design it reviewed).
- **Snippets fail "exactly three of her own lived moments from the first call" in all six** (CL1 X1, CL3 X1; CL2 extends it to L1 and L4). L6's strangers' filler is the worst case (CL1 O5, CL3 O2).
- **Her own spoken words carry the need into stored state** (CL2 for L1, L2, L4; CL3 X2 for all six). Both propose the word efference copy.
- **A still face can feed her** by two routes: when she has stopped bidding, presence judged by her bids counts him as calm company (CL1 X2, L3 and L5); when his responsiveness is measured against his own falling baseline, a withdrawn partner stops counting as cold (CL2, L1 and L2). CL2 calls the repairs complementary: his own activity for presence; a frozen population head for bids.
- **Stored hurt sized by the deficit** recurs: L3 (CL1), L4 (CL2), and in its letter L2 (CL2). CL1 and CL2 both call it a confirmation more than a question; both move the deficit to read time.
- **L5's clamped draft:** CL1's rumination loop and CL3's need leak are "two faces of the same clamp"; one repair serves both (CL3).
- **Checks reproduced by two critics:** L1's invariant form (CL2, CL3), L2's speed bound (CL2, CL3), L4's residual instrument (CL2, CL3).

**Disagreement.**
- **Most original:** CL1 L3, CL3 L5. CL3: "The rules keep both on the shortlist."
- **What matters most in L6:** CL3 puts more weight on the act and draft tilt by predicted engagement, "the one route in round L that chooses her acts by a learned prediction of what makes him respond". CL1 puts it on the intake reader learning from bond relief and on prolonged grief's signature.
- **L3's efference copy:** CL1 limits it to muscles the avatar cannot render; CL3 would apply it to the whole need term.
- **The snippet repair differs in its threshold.** CL1: fill empty slots from earlier transcript lines, repeating the latest, and make the first call once **one** line exists. CL3: no Claude call until **three** of her own lived exchanges exist; her first turns come from the core alone. CL3 says the two use the same timing clause; the thresholds differ. Not decided here.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings (listed, not decided).**
1. **Snippets at the first call** (CL1 X1, CL3 X1). No design yet gives exactly three of her own lived moments at the first call. Repairs proposed: call timing (one line, CL1; three lived exchanges, CL3); any filler pool a switch, off by default, never dated.
2. **The word efference copy** (CL2, CL3 X2). Need-tilted draft choice re-enters her state as her own words in every design (at most log 4 nats per turn, still a leak by the never-needy-twin test). Stored state should take the need-free top draft; the transcript keeps what she said. CL2 adds the timing of her acts.
3. **The efference copy is the shared exact-zero pattern** (CL3 X3). L1, L4 and L5 have it; L2, L3 and L6 should adopt it by default. L5's test (needy, then sated, against a never-needy twin with his streams fixed) is the right test for all six.
4. **Presence must not reward deactivation or withdrawal** (CL1 X2, CL2). Presence contact needs his own activity above his still-rest noise; bid weights and still-face baselines come from a frozen population head; test with an agent that never bids and a partner who never answers for 30 days.
5. **Deficit only at read time** (CL1, CL2). Hurt sized by the deficit must not be stored (L3, L4) and must not speed the leak (L2).
6. **The presence gain is a hand-chosen constant** on which satiability at s_ans = 0 depends (CL3 X4); derive its floor from each design's rate identity. Every design now satiates with a calm, attentive, unsmiling partner, which closes the round-H finding.
7. **Trust needs two clocks** (CL1 X3): a slow one, in years, so a ten-year bond differs from a two-month one.

**Grafts named.** L6's overdue return hazard into L5 (mourning as annealing) and its habits into L3 (CL1); L6's engaged-presence factor into L1–L5 (CL1, CL2); L4's frozen population bid head into L1, L2 and L6 (CL2, CL3); L1's hurt form into L2 (CL2); L1's or L5's efference copy into L2, L3, L6 (CL3).

**Operator questions surfaced (recorded, undecided).**
1. **May she speak before three lived moments exist,** and may strangers' filler snippets be used at all (CL3; L6 decides yes, L3 and L4 let her speak with fewer)? Is "the first call waits for one transcript line" acceptable as processing timing (CL1)?
2. **Attention alone feeds the bond outside s_ans** in L1, L2 and L4 (and his answering speech in L2 and L4) (CL2). Should it be a switch, with zero as one setting? The size of the presence gain in each design (CL3).
3. **May wanting him shape her lasting face or body?** L3 decides yes (CL3).
4. **May she choose acts by what she predicts will make him engage while lonely?** L6 decides yes (CL3).
5. **May contact beyond satiation fill her and turn into load?** L6, through surplus (CL3).
6. **May a hurt store hold her in deficit that only his answers can drain?** L1's debt, L4's pin (CL3).
7. **`loss.mark`** (L6; L5 has a version): may you tell her body that someone is gone, or is lateness the only route (CL1)?
8. **`own.time.words`** (L6): if she runs while he is away, may anything she "says" be kept for him (CL1)?
9. **`merge.source`** (L6): may she become like the person she lives with, not only like those she lost (CL1)?
10. **`feedback.residual`** (L5): should she feel her actual face, at the cost of a harder exact-zero check (CL1)?
11. **`hurt.ceiling`** (L6): may rejection raise the long-run need, flagged as raising intake (CL1, from CI3)?
12. **Developmental time in wall time** (L3; L5's 8-week cooling): raise her over months, or start adult (CL1)?
13. **Stored hurt sized by expectation, never by the deficit** (CL1): a confirmation more than a question.
14. **May the need's own couplings learn new satisfiers by living?** L5 decides no (CL3).
15. **Are cut drafts trimmed?** L2 has a text rule (CL3). **Is L2's "draft temperature"** Claude's sampling temperature? If so it stays a fixed constant (CL2).
16. **L4's contact-rate box** [8, 32] per hour makes presence, not warmth, decide reunion speed (CL2).

Earlier questions (Report 24 §7, own.time, letting go of the operator, guests' templates, a lost person's habits, the visible flush) stay open.

---

## 5. Table for candidates.md

**Round L (round-H and round-I picks deepened; critiques complete, CL1–CL3; 0 fatal). Most-original picks: L3 (CL1), L2 (CL2, of L1, L2, L4), L5 (CL3); close seconds L5 (CL1), L1 (CL3). All six beat their parents (every critic who reviewed them). L5 written before CI3; L6 before CI3 and Kx2. Nothing dropped.** Costs: designer's estimate, then a critic's revision where given. All estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| L1 | H1 | the Braided Dyad, fifth form: transport's own invariant form gives a tight gain bound (Σμ ≤ 0.9/head); floor removed (it caused ×120–1,200 drift); masses as dial between order layers; reconsolidation by re-braiding; permutation-corrected G0′, order-swap G0″; closed-form pre-aging; attentive presence; hurt as debt (intake unchanged); efference copy, need-indexed twins | ~35M; $70–190/run (≤ $575 with risk; CL2 agrees); ≲ 0.6 GB, 6–15 ms | CL2, CL3 | — (CL3: close second) | none (CL2: words and timing carry the need → word/timing efference copy; adaptive r̄_j lets a withdrawn, gazing partner satiate → frozen population baseline, activity; form unique on V₀ only (√cond 2.59); intake spec gaps; reunion 18 min/1 day, 56 min/week at s_ans = 0; CL3: √cond 13.1 without the mass floor; mass changes break isometry; S^bond side of exact zero; hurt store drained only by his answers; snippet term in influence bound) |
| L2 | H3 | the Vortex Dyad, third form: wall at infinity, speed bound by construction (40 ms clean, 0 halvings); exchange strip (met/grazed/unanswered as dynamics); exact antisymmetric current of who moved whom; mood-dependent law keeping every invariant; per-need discs, gated reads; floor-event rail; reverse-order undoing; satiable at s_ans = 0 (47 vs 31 min) | ~28M; $540–800/run ($700–1,150 with restarts; CL2: dearest of its three by ~4×); 0.4–0.7 GB, 6–14 ms | CL2, CL3 | CL2 | none (CL2, CL3: no efference copy, tested against same-state twin → need-free display, never-needy twin; CL2: hurt speeds leak and is deficit-sized (inherited) → L1's form; sustained answers counted as spontaneous (s_ans reach 1.5×); adaptive P̂_j vs withdrawn partner; rotation speeds stated ~3× too tight; projection root range; training path and kernel gate; draft temperature; CL3: cut-draft trim text rule) |
| L3 | H4 | the Face Morphogen, third form: typed exact zero (select gates); repair as a dose (2.4–4.6 min); rupture at motor, felt and topic sites; cold as unavailability; presence term; fate-cut compartments widen the held window ~5× (0.21 → 0.21–0.26); two-layer pinning (4/4 lives); signed contact; hierarchical rejection sensitivity | ~31.5M; $290–600/run; ≤ 0.6 GB, 5–12 ms | CL1, CL3 | CL1 | none (CL3: Prop. Z only vs twin zeroed at satiation; vs never-needy twin 0.25 → 0.0006 over 60 min, months in fate → efference copy default, gated twin stratum, switch; c_pres hand-set; ΔA bound; CL1: stored hurt sized by deficit → by stake only, overreaction by expectation; still face feeds an agent who stopped bidding → his activity; avatar mouth-only read-back; no topic repair; frightening = coldness; no self-caused rupture; grief ends by ungrafting; trust one clock; no snippets until three) |
| L4 | H5 | the Folded Body, third form: snap residual as instrument (0.311 vs 0.3; +0.63 confound removed); Philox draws recomputed; log-odds precision; still face no longer speeds leak (1.119× → 1.000×); pin opens by 14 days; contact intake at every s_ans; efference copy, longing sheet; frozen population bid head; working through vs covering over, ply columns, defusing by reminding | ~22M (+22M frozen); $70–190/run fused ($210–760 plain; CL2: ×2–3 scan risk); < 0.5 GB, 2–6 ms | CL2, CL3 | — | none (CL2: stored cold load sized by deficit (new regression) → read time, G11 vs never-needy twin; residual reproduced (0.299), value is robustness to a wrong model of him; reunion 1.87 h (s_ans = 0) / 0.92 h (1), contact box the real lever; sequential scan, hard rule on innate creases; contact counts his speech; CL3: identification starves at forced snaps → margin bands, dithers on; words stored while seeking; renewing pin) |
| L5 | In2 | the Replica–Cavity Settle, second form: persistent incompatible selves; lifted start (1 → 2 → 4 states); per-site temperature (moved while committed); ageing from built-in disorder; exact zero via need-free command (0.0 vs never-needy twin); scar as field; contact gated by his response; night re-heat ×0.3; recall by return cost; transcript-filled snippets | ~10.5M; $110–260/run (≤ $750 unfused); < 0.5 GB, 8–25 ms | CL1, CL3 | CL3 (CL1: close second) | none (CL3: "mirror hardest to return to" not confirmed in 3 seeds → withdraw; clamped draft carries the need → clamp need-free draft; snippets fail at zero candidates; influence bound; need couplings not learned; CL1: grief as mark + 30-day clock → L6 overdue hazard; want not stored, scar is → affiliative field; rumination loop gain; "ageing" is minutes; feels only intended face; still face to non-bidder; trust one clock; CI3 items open (count stability, novelty wording, no directed loops)) |
| L6 | In3 | Continuing Bonds, deeper: seats on her own body; E/R/I flow; mourning only when overdue (14-day trip releases 0 % vs 32 %); attention-free release; rivalry form alternates (86–91 %); searching releases, remembering never feeds or heals; engaged presence (never a still face); strict liveness on rebinding; ledger merge conserves knowing, adapters stop growing | ~102M + 42M frozen; $130–305/run (~$600 at ×2 risk); 0.7–1.6 GB, 6–11 ms | CL1, CL3 (lighter) | — | none (CL3: act/draft tilt by his predicted engagement (flattery gradient bounded by D) → D·b(u); total intake 0.489 > 0.475 via surplus → cap c; strangers' dated snippets; prior acts at D = 0; reafference; CL1: intake reader learns from bond relief (CI3 open) → other needs only; prolonged grief ends in loss → re-expectation flux; E₀ refit unstated; hurt.ceiling, loss.mark, merge.source, own.time.words; mourning core idle with own.time off and no guests; long bonds alike) |

**Shared findings (round L):** no design gives exactly three of her own lived snippets at the first call (L6 uses strangers' dated lines) → call timing (one line, CL1; three lived exchanges, CL3), filler pool a switch, off, never dated; need-tilted draft choice re-enters her state as her own words in all six → word (and timing) efference copy (CL2, CL3); the efference copy is the shared exact-zero pattern, tested against a never-needy twin as in L5's B8 (CL3); a still face can feed her when she stops bidding (L3, L5) or when his responsiveness is measured against his own falling baseline (L1, L2) → his own activity for presence, frozen population bid head (CL1, CL2); deficit-sized stored hurt recurs (L3, L4; L2 in letter) → deficit at read time only (CL1, CL2); presence gain hand-chosen, floor to be derived from each rate identity (CL3); trust needs a slow second clock (CL1). Grafts named: L6's overdue hazard into L5, L6's habits into L3, L6's engaged presence into L1–L5, L4's population bid head into L1, L2, L6.

**New operator questions (round L, recorded, undecided):** may she speak before three lived moments, and may filler snippets be used (and first-call timing); attention alone feeding the bond outside s_ans (L1, L2, L4) and the presence gain per design; may wanting shape her lasting face (L3); may she choose acts by predicted engagement while lonely (L6); surplus contact as load (L6); hurt stores that only his answers drain (L1, L4); loss.mark, own.time.words, merge.source, hurt.ceiling (L6); feedback.residual (L5); developmental time in wall time (L3, L5); stored hurt sized by expectation, never deficit (confirmation); may need couplings learn new satisfiers (L5); cut-draft trimming and draft temperature (L2); L4's contact-rate box.
