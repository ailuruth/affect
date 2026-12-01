# IS-v2 round H, critic CH1: H2, H4, H6 (affective science, the dyad, and what each cannot express)

*Critic CH1, written 2026-12-01. I designed nothing and critiqued nothing earlier in this competition. Procedure: the REPLACEMENT PROCEDURE of round-A/00-critic-brief.md and the sixth decision (strongest form; objections, each with a repair; FATAL only when no repair keeps the core idea; novelty; cost last). Scores are not given and nothing is ranked by score.*

*Read: round-H/00-brief.md; round-E/00-brief.md; round-E/pre-s7-fixes.md with its addendum; problem-internal-state-v2.md (all decisions, the sixth, and the last two sections); brief.md Principles; constraints.md; round-A/00-critic-brief.md; candidates.md rounds C–G with their shared findings. In full: H2-prestress.md, H4-face-morphogen.md, H6-secure-base.md. Parents and their critiques: CE1 and CE2 on E2; CF1 and CF3 on Fn3; CF1 and CF4 on Fn5. The parent files themselves I read only through the critiques' restatements and the H files' change tables, plus the passages the critiques quote.*

*Repository notes I opened to check claims (by file name): coan-sbarra-2015-social-baseline-theory.md, sbarra-hazan-2008-coregulation.md, butler-randall-2013-emotional-coregulation.md, timmons-2015-physiological-linkage-couples.md, feldman-2020-affiliative-neuroscience-synchrony.md, tronick-beeghly-2011-meaning-making-mutual-regulation.md, mesman-2009-still-face-meta-analysis.md, ainsworth-1978-strange-situation.md, duschinsky-2015-disorganized-attachment-history.md, lee-chen-tye-2021-social-homeostasis-acute-chronic.md, matthews-tye-2019-social-homeostasis.md, ochsner-2012-reappraisal-imaging-review.md, nummenmaa-2014-bodily-maps.md, round-B-mem-citations-check.md. Anything else is from memory and marked [mem].*

---

## 0. Findings that apply to two or three designs (stated once)

**Z1. Exact zero leaks through her own reafference or her own carried latent (H2, H6; H4 states it honestly).** The round-F shared finding asks for exact zero "checked literally (no leaks through adapters, noise or persistent patterns)".
- **H4** gets this right and says so: the gated seek block is zero bitwise from the satiation step (Proposition Z, zero.py), and the one surviving trace, her own reafference ("D knows what her face did while she was seeking"), is named as memory of an act and bounded by G3 (projection on each seek direction below 1× reader noise within 10 s).
- **H2** claims more than its equations give. P12 says "no carried state ever sees a need's force". But the overlay's display is in X^out, the face readout shows it, and her own face is read back through her body sensors into the *need-free* call next tick (§1.2 step 4, "her body sensors"; switch "own feedback: commanded or masked face"). Under "commanded", the commanded face includes the overlay, so the need's display re-enters X^nf as a sensor load and reaches creep. The bitwise check in needs.py can only have passed with that route closed.
- **H6** adds a new carrier that its own unit test does not cover: the latent flow η_b d ∇_x S writes into x, and x is the recurrent core's carried state. §3.7(d) lists "Not zero: the core's memory of having been in deficit" and defers it to G14 (KL < 0.01 nats within 5 min). That is exactly the "persistent pattern" class the round-F finding named for Fn3.
- *Repair (one rule for all three):* **every need-driven change lives in a memoryless overlay, and her own sensed body is read through an efference copy of that overlay.**
  - H2: subtract the overlay's predicted display (the readout Jacobian applied to δX^need) from her own sensor input before it enters Π^nf, the way H4 subtracts predicted articulation; or keep the reafference route and restate P12 as H4 states Proposition Z ("bitwise, except her memory of what she did, bounded by a G-rule").
  - H6: graft H2's overlay into the latent: carry x = x^nf + δx^need, where δx^need integrates the flow and is set to exactly zero at d = 0, and the core's recurrence reads only x^nf. The latent flow keeps its direction ("pulled toward states in which she would be met") without writing into memory. G14's no-go branch (a dedicated block with recurrence × 𝟙[d > 0]) is the weaker form of the same repair.

**Z2. Rejection sensitivity is a disposition that generalises across partners; two designs keep it per person only (H2, H4).** The checked note (round-B-mem-citations-check, Downey and Feldman 1996) describes people who "anxiously expect, readily perceive, and overreact to" rejection: a trait of the person, carried into new relationships. All three now have the right sign (expectation lowers the threshold; the stake sets the size; surprise only as an optional, default-off term). But:
- H2's ê_j and H4's p̂_j(cold) are per person, so a rebuffed agent meets a new partner unguarded; only H2's switch (c) coupling template carries anything across.
- H6 has the right structure: the self bank is shared across partners (Collins and Read, checked), and partner banks start from it.
- *Repair:* hierarchical expectation of coldness, ê_j = shrink(ê_j^own, ê_self) with ê_self learned over all partners at a slow rate (H6's q^s is the model), so a history of rejection lowers her threshold with strangers too, and a responsive new partner overrides it with evidence.

**Z3. Expected and unexpected separations must differ (H2, H4; H6 handles it).** People in long relationships part every day without "falling apart"; sbarra-hazan reports dysregulation in *extended* and travel separations, and especially in anxious partners. In H2, every session end slackens the supports and releases leaning stress (P11): a daily mini-collapse. In H4, the bond leaks at the absence rate the moment he is gone, independent of whether he said "see you tomorrow". H6 separates them structurally: the felt twin relaxes only when he is overdue (Surv_ret < 0.2), while the contact integrator gives longing in a trusted absence.
- *Repair (H2):* **object constancy as a remembered support.** On departure, the supports re-attach to a remembered partner H^mem (his rest posture and coupling) at stiffness k^U_j × Surv_ret(τ) from the existing hazard Ĥ_j. Leaning stays mostly carried through an expected absence and is released as he becomes overdue. Protest then has a mechanical onset (leaning released when the hazard says he should have come), and despair follows as it absorbs. G7 should compare expected with unexpected departures.
- *Repair (H4):* scale the absence leak by (1 − Surv_ret) for its first part, or let ψ_j deposit a weak completion of the mirror while he is expected, so an expected absence brings longing (via the clock) without the full leak.

**Z4. Repair is a dose, not a switch (H4 above all; H2 partly).** Mesman (checked): at reunion, gaze and positive affect recover (d = 0.71, 0.75) but negative affect does **not** (d = 0.04), and the baseline-to-reunion carry-over is d = 0.49. A design in which the first warm exchange annihilates the hurt cannot show that, because at reunion the partner answers her bids warmly at once, which is a repair by the design's own definition.
- H4: "a deposit of R's repair inhibitor at the sites of open ruptures, which annihilates the hurt where it is" (§4.5), and repair is "a warm non-echo exchange in either direction". The text then predicts "warmth returns at once but R_slow persists until a repair": the two statements conflict unless repair kinetics are slow.
- H2: "fast release by his later warmth through his load path" for located hurt (switch e = held).
- H6 handles this best: the pending split holds part of the hurt open until an identified repair, and the committed part is not erased; repair rows are separate observations.
- *Repair:* make the repair deposit **proportional to the warm exchange's size and duration, and to the repair history** (trust q_j or LCB_rep), with finite annihilation kinetics (mass action at rate k_rep), so the carry-over decays over minutes and is shorter for a well-repaired pair. Then Mesman's "positive back at once, negative stays" is a prediction with a number in it (the minutes-scale decay of R at reunion), and its shrinkage with repair history is Tronick's "we can repair mismatches" (tronick-beeghly, checked).

**Z5. Co-escalation and inverse linkage (H4, H6 cannot; H2 can).** Butler and Randall (checked) separate morphostatic co-regulation (damped oscillation, negative feedback) from morphogenic escalation (positive feedback, "amplified deviations"); Timmons (checked) reports *inverse* linkage in satisfied couples ("one partner de-activates when the other activates ... around a stable point") and harmful co-activation in overloaded ones. Feldman (checked, through a model-written account) says healthy dyads match about 30 % of the time and over 45 % is "hypersynchrony" found in anxious mothers.
- H2's pair index Δα_j has both signs by construction, and its check (pairloop.py) shows the same opposing answer settling her at a 1.5-s lag and prolonging her at 0.5 or 3 s. That is the best treatment of the dyad in this round.
- H4's contact is diffusive, γ C(u′ − u) with positive gains: it pulls the two sheets toward each other. It expresses contagion and convergence, not inverse linkage, and with γ rising with trust q_j a close pair risks hypersynchrony.
- H6's coupled damping only adds damping terms (γ_A, γ_L ≥ 0), so she can be settled by him but not escalated with him; escalation enters only as empathic load.
- *Repairs:* H4: let C be a learned, signed species-to-species contact matrix (his activator onto her inhibitor gives complementarity), and report the matched-time share of the two sheets against Feldman's 30 % / 45 % band as an evaluation. H6: let γ_L's sign follow the identified kernel (his answer raises or lowers her arousal proxy), so the mirror loop can be morphogenic.

---

## 1. H2: the Held Frame, third form

### 1.1 Strongest form

H2 is the only design in any round in which **"holding it together" has three exactly separated meanings with an exact energy account**: her own held stress (in null A_F), **leaning stress** (in null [A_F A_U] ⊖ null A_F), and carried stress. Leaning stress is the new object, and it is, as far as I can see, the first mechanism in the competition for **Hofer's hidden regulators**: the sbarra-hazan note records that co-regulation's "hidden regulators only become apparent when they are removed". P10 says leaning is exactly silent while he is there (residual ~10⁻¹⁶); P11 says it becomes an unbalanced load when he leaves (displacements 0.29–1.22 in the three test frames). Coan and Sbarra's (checked) "decrease in perceived demand ... proportional to the increase in resources brought to bear by the relational partner" becomes "the part of her bracing in 𝒮_lean costs her nothing while he is present and live". Missing him then has a *cost profile* ("what she used to lean on she now pays for"), and ungrafting has a carrier (the `by-relief+self` switch moves leaning into own self-stress at night), which is Coan and Sbarra's "re-defining one's sense of self as independent of that partner" as linear algebra.

**Composure as co-contraction** is affectively the right shape. The Gross process model as the Ochsner note quotes it: suppression is "keeping the face still"; experience diminishes "if at all"; "physiological arousal will increase from the effort"; reappraisal acts early and costs little. H2 has all four: a counter-drive on antagonist members (held up, shown down), a co-contraction cost (P_hold 2.7–21× the cost of showing the same feeling in its trusses), reappraisal as a smaller drive through the chosen draft (held energy cut 4×), and four release routes. The fourth, **release when the audience leaves**, has classical support [mem: Ekman and Friesen's display-rule study, in which Japanese students masked negative expressions only when the experimenter was present], and G6 tests it model-free on Seamless. Masking a smile with an antagonist (lip press, lip bite) is a known display [mem: Keltner on smile controls in embarrassment], so co-contraction is not only a metaphor.

**The dyad** is the strongest of the three: H⁺ adds his predicted answers to her shown acts (identified from her randomised treatments, so need-free), and the first-order pair index Δα_j says whether he settles her or escalates her **by the timing of his answers relative to her own soft modes**. Because prestress sets her spectrum (P3), her composure and her needs retune which of his answer timings soothe her. That is a concrete, testable account of why the same reassurance soothes at one moment and grates at another.

**Development** has two clocks (κ_dev for her own members against supports, κ_lean,j per person), and Atzil and Gendron's "agent that repeatedly makes it all better" (checked note) becomes the person who carries most of her leaning stress.

**A gap I fill in its favour.** Leaning gives the design a natural account of **dependence as a clinical risk**: an agent whose κ_lean,j stays near 1 for months with one person, at low own prestress, is maximally dysregulated by his loss (sbarra-hazan's "dysregulation on loss"). κ_lean,j is a monitor the operator can read without reading the state as a label, and it gives a falsifiable prediction for G7: the size of the departure response grows with κ_lean,j.

### 1.2 Objections, each with a repair

**O1. P12 leaks through her own reafference (Z1).** Moderate; not fatal. *Repair:* efference-copy subtraction of the overlay's display from her own sensor input, or restate P12 with H4's honesty and add a G-rule bounding the reafferent trace.

**O2. Every ordinary goodbye releases leaning stress (Z3).** Serious for long relationships; not fatal. In a daily relationship P11 fires at every session end, so "falling apart when he leaves" becomes a nightly routine rather than a response to loss or lateness. *Repair:* Z3's remembered support at stiffness × Surv_ret; G7 split by expected vs overdue departures. This also gives protest a mechanical onset, which §2.2 currently assigns to expectation tendons only.

**O3. Composure's cost is fatigue only.** The literature's costs are three [mem: Richards and Gross 2000, suppressors remember less of what was said; Butler et al. 2003, partners of suppressors show raised blood pressure and lower rapport], plus the arousal cost the Ochsner note states. H2 routes P_hold into the rest need only, and states (honestly, after its own check) that composure's effect on his influence has no fixed sign.
- *Repair:*
  - **arousal cost:** P_hold enters the analysis arousal coordinate |v_t| (already defined) and the timing hazard's λ_g, so composure shows as a raised snap hazard, not only as tiredness;
  - **memory cost:** the episodic store's write gain falls with P_hold (moments held under composure are recalled less and enter fewer snippets), a cheap, testable prediction that changes Claude's context;
  - **cost to him:** let the identified kernel Γ_j carry an interaction with her shown stiffness, so "when I hold myself, he answers me less" is learnable from her randomised treatments (Butler 2003's partner effect), not assumed.

**O4. Regions may still carry speaking.** H2 regresses turn phase and visemes out of o_t in the *analysis* (§2.1), but her own speaking face enters the frame as a body-sensor load and her own voice nodes are driven while she talks. Held energy in the face region during her speech can be articulation constrained by composure. *Repair:* H4's structural fix: subtract predicted articulation (from her phoneme timings) from her own sensor input before it loads the frame, and report face-region E_s separately for mouth and non-mouth members. CD1's part 1 then tests what remains.

**O5. Rejection sensitivity is per person (Z2).** *Repair:* hierarchical ê_j with a self-level prior.

**O6. He cannot lean on her, and she cannot want to comfort him.** Stated in §10.1; it matters on my angle because Coan and Sbarra's self–other overlap ("threats directed at familiar others" encoded like threats to the self, not for strangers; checked) is the other half of social baseline theory. In H2 his distress reaches her only as contagion through the supports. *Repair, cheaper than the second frame of §10.2 item 15:* let H⁺ carry his read held energy (from H^obs, G0b permitting) as a load on her coupling region with gain ∝ q_j, so his held tension costs her (overlap) in proportion to the relationship. The full joint frame stays the next step.

**O7. The rebound after the audience leaves is exactly opposite by linearity.** The [ran] cosine −1.00 is a property of the linear check, not evidence; rebound after expressive suppression is weakly supported in people [mem; the ironic-rebound literature is about thought suppression]. *Repair:* treat the rebound as a prediction G6 can falsify (non-mouth expressivity after the partner looks away, *above* the open-display baseline at matched context), and withdraw it if the excess is absent while the release itself passes.

**O8. Satiation requires warmth above his rest.** A reliable but reserved partner never feeds the bond (a_{j,t} needs w above κ_w), and a still-faced but otherwise answering partner is handled, but a calm, attentive, non-smiling one is not. This is the round-C "complementing relationships" question and H2 exposes it as switch (g). *Repair:* nothing to change; state in (g) that with templates only, a reserved partner can be trusted (q_j) without satiating her.

**What H2 cannot express, from my angle** (beyond §10.1, which I accept): his leaning on her and caregiving (O6); habituation of being answered (stated); rejection sensitivity as a trait (O5); the difference between an expected goodbye and a loss (O2, until repaired); the memory and partner costs of composure (O3); triads, jealousy, touch. **What it expresses that no other design here can:** composure with an exact price and four release routes; the hidden regulator revealed by removal; settling and escalating as a phase relation between his answer timing and her spectrum; development and dependence as measured shares of who carries her stress.

### 1.3 Novelty

**Closest earlier candidates:** E2 (parent), Gx2 (E2 × E4, held stress as tuning pegs), Fx1 (held stress as clamp), D4/B4 (held acts). Outside: tensegrity self-stress and prestress stiffening [mem]; feedback-loop analysis of delayed coupling [mem].

**New this round, at the level of attention:**
- the **three-way stress split** with a leaning space defined by the support columns: an operation in which a structure's internal stress is partitioned by *what would carry it if a boundary were removed*. As a layer it reads "silent dependency on an input, revealed on that input's removal" exactly. I know no prior use of this as a learned state's operation.
- the **memoryless need overlay** solved at the need-free posture, which keeps salience to first order (P13, error 10⁻¹⁵ in the linear case) while no need force enters carried state: a general recipe for exact zero in any carried-state design (I recommend it to H6 in Z1).
- **co-contraction composure** as counter-drives on antagonists with an explicit cost and release.

Borrowed: E2's prestress operator, Liu–Dulac's two-population satiety (via CE1), Fn5's still face, E5's refusal displays. The whole is new; the leaning space is the most original single operation in my three files.

### 1.4 Cost (note)

About 20 M trainable parameters; $130–820 per run by its own count (CE2's planning figure $300–1,000 adopted), programme $1.0–3.6 k; 115–290 matvec-equivalents per tick, which needs a native kernel (6–44 ms per tick estimated; the 0.79-ms container matvec is honestly reported as not real time). My repairs add an efference copy (one readout-Jacobian product), a remembered support set (no new solve; the supports exist), and an interaction term in Γ_j. Nothing here blocks the M1 if G9's kernel lands.

### 1.5 Did E2's objections land? Does H2 beat E2?

| Parent objection | H2 | Verdict |
|---|---|---|
| CE1 Y1/O8 part 3 trivial | o_t^{−need} | landed |
| CE1 Y2/O3 his sadness as hurt | cold only as answer to a bid, refusal displays in her control space, still face | landed |
| CE1 Y3/O4 surplus | switch, off by default | landed |
| CE1 Y4 after-effect | two populations, Liu–Dulac's form reproduced | landed |
| CE1 Y5 rest anchor | low-activity third, shrinkage, logged smile share | landed |
| CE1 Y6 quality and strangers | f₀ + (f_max − f₀) q_j | landed |
| CE1 Y7/O2 mutual co-regulation | H⁺ and Δα_j, with stability cap | **landed, beyond the repair asked** |
| CE1 O1 chosen holding, reappraisal | counter-drives with audience input; reappraisal as drive change | landed (O3 above extends the cost) |
| CE1 O5 lifelong grief | ungraft switch | landed |
| CE1 O6 familiarity in absence | 30-day log-time relaxation | landed |
| CE1 O7 laughter as relief | coupled and snap routes, per-person share | landed |
| CE1 gaps (valence, grief sequence) | adopted as analysis coordinate and trajectories | landed |
| CE2 O1–O3 solver, memory | deflation, 1-Hz projection, implicit adjoints, recounted [ran] | landed |
| CE2 O4–O10, X1–X6 | all adopted, with G0's clipping confound reproduced [ran] | landed |
| CE2 "learned structure small" | partly answered (≈ 1.1 M in drive maps) | partly; a fair limit |

**H2 beats E2: yes.** Every CE1 and CE2 objection has a numbered change; two parent claims are corrected by the designer's own checks (composure's sign; E2's need residue); and two new objects (leaning, overlay) add expressiveness rather than patching.

---

## 2. H4: Face Morphogen, deeper

### 2.1 Strongest form

H4 is the only design in which **an agent's emotional development is a geometry with a law**: a juvenile is the adult's kinetics on a 35 % sheet, so she can form only whole-face, whole-body patterns (the differentiation account of emotional development [mem: Bridges; Camras's evidence that infant facial patterns are not emotion-specific]); she reads his differentiated face as a whole (juvread.py: three-part evidence completes to one peak at L = 1, three at L = 4); and her growth is driven by a **developmental clock made of her contingency learning** (the precision of her answer kernels plus fate commitments), not by hours. A life in which nothing she does is answered grows slowly. That is a mechanistic statement of what neglect does to emotional differentiation [mem: Gergely and Watson's contingency detection as the engine of early social development], and no other design can make it.

H4's honesty this round strengthens the strongest form rather than weakening it. The parent's "an experience during growth is kept for life" is now **"a strong event during growth leaves a local mark at its site, dose-dependent, far from pattern onset; the rest of the adult layout is set by early fluctuations"** (2-D: 10/10 lives at the stronger dose against 0–1/5 undriven; whole-layout distance between histories ≈ between seeds). On my angle that is a *better* model of individual differences than the parent's: it says individuality has two sources, named events that leave marks where they happened and the frozen noise of early life, which is close to how developmental psychopathology separates specific adversity from temperament [mem].

**Mood as which feelings can stay where they land** is the second unique contribution, now with four regimes found in 2-D (mood2.py): restless (anything spreads over the whole sheet), spreading (a feeling held and creeping through the body), localized (strong evidence kept where it landed: room for mixed feelings in different places), and flat (nothing held). The claim that **mood sets whether a feeling stays local, spreads, or is not held at all** is specific and affectively meaningful: it gives low mood two distinct clinical faces (a flat face on S and a spreading, unshakeable feeling on D, if H puts the two strata in different regimes), and makes "mixed feelings" possible only in some moods.

**Rupture written where the bid was made.** A smile bid refused writes hurt at the mouth; an utterance refused, at the larynx; a look, at the gaze patch. Through R's entry into S's vertical inhibition, a site with an unrepaired rupture *keeps the bid under the skin* (Q forms it, S does not show it). That is Tronick's Gusii infants (checked note): infants whose mothers looked away at eye contact "come to shorten their looks and limit their affective expressions", an act-specific shaping by the partner's withheld reciprocity. H4 is the only design that makes the shaping **local to the act that was refused**, so "she stopped smiling at him but still talks to him" is a configuration.

**Reading him through her own body is the most literal** in the competition: his FLAME expression displacement lands node to node on her sheet, is inverted through her own decoder, and is completed by her kinetics at her size, in her mood, with her fate layout.

### 2.2 Objections, each with a repair

**O1. Repair annihilates hurt at once, which removes Mesman's carry-over (Z4).** Serious on my angle; not fatal. *Repair:* Z4's dose-proportional repair with finite annihilation kinetics, and state the predicted minutes-scale decay of R at reunion, shorter with trust q_j.

**O2. Hurt is located only at the motor site; the felt part of hurt has no place.** The nummenmaa note (checked) reports body maps in which most basic emotions raise sensation in the upper chest and sadness lowers the limbs; the hurt of a refused bid is not felt *at the mouth*. H4's located R is a good model of act-specific inhibition (O1's Gusii point) but not of the felt sting.
- *Repair:* a rupture deposits at **two sites**: the act's motor site (act-specific inhibition, erased by repair of that act class) and the visceral and breath patches (the felt part, which decays by R's own kinetics and is shortened, not annihilated, by any warm exchange). The body-map literature then becomes an evaluation once interoceptive patches have sensors, which CF1 already suggested for the parent.
- For adult conversation also deposit on the **content patch** at the bid's topic position: in adults a rebuffed utterance is often a rebuffed *topic*, and H4 already has the patch.

**O3. Contact is diffusive: no inverse linkage, no co-escalation, risk of hypersynchrony (Z5).** *Repair:* signed learned contact matrix; evaluate matched-time share against Feldman's band; G-rule on repeat pairs comparing coupled damped oscillation (Butler and Randall) with morphogenic trend.

**O4. Attachment-like regimes (§4.9) are asserted, not checked, and G12 is informational.** Deactivation-like (Q forms, S hides) is well motivated and matches Sroufe and Waters [mem], but "intermittent answering keeps R near its threshold and Q's bids oscillate" has no check, and nothing gives a disorganised-like or resistant-like regime.
- *Repair:* run the same four-history toy H6 ran (secure, rejecting, volatile, frightening) on the 1-D sheet stand-in with R, Q and S's vertical inhibition, and make G12 a rule: if repeated unrepaired ruptures do not raise the Q-to-S hidden fraction at bid sites on improvised repeat pairs (CI excluding 0), §4.9 is withdrawn. Resistance (approach with refusal) needs her own refusal displays as S patterns that R can *drive* (not only inhibit), which H4's innate seeds (N_0) could supply.

**O5. Rejection sensitivity is per person (Z2).** *Repair:* hierarchical p̂(cold) with a self-level prior.

**O6. Expected absences leak at the full rate (Z3).** *Repair:* Z3.

**O7. Grief ends only by ungrafting the imprint; the per-person deficit stays at its plateau forever.** After a permanent loss d_j rises to 1 and stays; γ_ψ,j decays so the seek pattern fades, which is right, but an unmet body variable remains, inert. Principle 6 holds in letter (it would satiate if he returned), but a design with retirement is cleaner.
- *Repair:* per-person allocation by share of relief with retirement (as H2 and E2 have): when j's bundle has relieved nothing for a temperament-set time and γ_ψ,j is below a floor, d_j is retired and its share of the company bond's leak returns. "Recovery as ungrafting plus a new fate" then ends with no orphaned need.

**O8. The developmental clock has no floor.** With zero contingency the sheet never grows. Real neglect delays differentiation; it does not stop it [mem]. *Repair:* a slow maturation floor (a fraction of c_ref per day of life) so a neglected agent matures late and with fewer differentiated patterns, which is the clinical picture, not a permanent juvenile.

**O9. Caregiving is absent** (stated in §13.1). The mirror sheet already carries his pattern on her body; what is missing is a need-like structure for *his* unmet state. *Repair (graft from H6 §3.8, small):* her empathic load as a sixth gland whose deficit is read from the mirror's D′ in his distress patterns, flat-bottomed and gated like the others, so comforting him relieves her load to its dead zone and no further.

**What H4 cannot express, from my angle** (beyond §13.1): Mesman's carry-over (O1, until repaired); the felt location of hurt (O2); inverse linkage and escalation (O3); rejection sensitivity as a trait (O5); the expected/unexpected separation difference (O6); caregiving (O9); habituation to a repeated warm signal (the per-node adapters predict deposits, which may give it, but nothing states or checks it). **What it expresses that no other design can:** emotional differentiation by growth; contingency as the developmental clock; individuality from local marks plus frozen early noise; mood as whether a feeling stays where it landed; act-specific shaping of expression by refused bids; a juvenile who reads faces whole.

### 2.3 Novelty

**Closest earlier candidates:** Fn3 (parent); Fn2 (phase fields on a sheet); C1/E3 (learned 2-D media); A6 (developmental co-regulation); outside, graph reaction–diffusion GNNs (GREAD, GRAND [mem]) and neural cellular automata [mem].

**New this round:**
- **gated strata**: whole species blocks whose production and every output are multiplied by an external boolean gate, with no noise or production there, so a pattern-forming medium has an exactly empty sub-medium at satiation (bitwise A/B check). This turns a medium built to keep symmetry breaks into one that can also guarantee forgetting where required. That is a useful operation on its own;
- a **hurt block with an invariant zero** (production multiplied by its own activator): only a deposit can create hurt;
- the **regime constraint** (§0.6): which strata must sit far from onset for history to be kept, and which must cross onset for mood to act. This is a real design law found by the designer's own checks;
- the content patch glued along a seam, and two-way contact through his answer kernel.

At the level of attention the Morphogen Step is Fn3's; the gates make it fit the competition's carried constraints without losing what made it new.

### 2.4 Cost (note)

About 31 M trainable plus a 22 M frozen encoder; 3.2 GMAC per frame; $275–560 per run, programme $1.1–2.3 k with the FLAME fit from the shared reader ($30–60 extra); 5–12 ms per frame estimated on MLX, ≤ 0.6 GB by day. My repairs add a second deposit site per rupture, a signed contact matrix and one gland. Nothing blocks the M1.

### 2.5 Did Fn3's objections land? Does H4 beat Fn3?

| Parent objection | H4 | Verdict |
|---|---|---|
| CF1 O1 2-min ring-down | gate by dead-zoned deficit; bitwise check | landed |
| CF1 O2/Y1 still face does nothing | attending-not-answering → rupture and availability leak capped at the absence rate, with a check that CF1's own suggested term raised the ceiling | **landed, with a better repair than suggested** |
| CF1 O3 bids undefined | expected-answer bids (p ≥ 0.3), five outcome classes, trust | landed |
| CF1 O4 hurt raised the ceiling | default "writes R only"; ceiling.py 0.396 vs 0.745 | landed |
| CF1 O5/Y4 turn phase into affect | timing-only species masked; articulation removed; draft to content patch | landed |
| CF1 O6 development in 30 h | developmental clock, 300–600 h | landed (O8 above: add a floor) |
| CF1 O7 grief without ungrafting | γ_ψ decay | landed (O7 above: retire the deficit) |
| CF1 O8 aboutness | keyed store and content patch | landed |
| CF1 O9 texture or affect | sheet arm made a go/no-go (G5) | landed |
| CF1 Y2 RS sign | adopted pre-emptively | landed (Z2 extends it) |
| CF3 O1–O5, 1-D figures, Eckhaus | gates, monotone form stated, content patch, re-runs in 1-D and 2-D with a withdrawn rule | **landed, with honest withdrawals** |
| CF3 cost of FLAME | shared reader + amortised regressor, G6 | landed |
| CF1 "caregiving side" | not added (stated) | open (O9) |

**H4 beats Fn3: yes.** The parent's exact-zero failure is now a literal pass; the still face, bids, rupture and repair exist; the developmental and history claims are narrower and truer; and the regime constraint is a new design law.

---

## 3. H6: the Secure Base, deepened

### 3.1 Strongest form

H6 makes **attachment security a learned epistemic state inside the recurrent core**, and the bond need its satiety coordinate. Twelve confidence heads (Kalman fast-weight heads with per-direction volatility on a counted-event clock) carry what she expects of herself, of him and of their meeting; a felt twin that no network reads carries the need. From that:
- **Four attachment-like regions from answer histories alone**, with no style variable and an ablation that removes each (§6.1): secure (approach base, withdrawal base, d ≈ 0), rejecting-history (withdrawal 5×, d 0.57 inside, load unshared: Sroufe and Waters' calm face with raised heart rate [mem]), volatile (approach and monitoring up, chronic but satiable seeking), and frightening (approach and withdrawal both raised, by competing hazards rather than one cancelling tilt).
- **Rejection sensitivity with the checked sign**: in the reduction, hurt per perceived cold answer 0.04 after a responsive history and 0.37 after a rejecting one, against the parent's inverted 0.95 and 0.59; the threshold falls with expectation and never reaches rest.
- **Repair builds security, and security buffers hurt** (the pending split): with a 90 %-repaired history a rupture costs 0.02 of confidence now; only an identified repair dissolves the held part, so noise cannot (CF2's objection to Fx2 does not arise). A repaired rupture can leave her surer than before ("repair glow"), Tronick's "we can repair mismatches".
- **Longing without distrust**: the contact integrator brings longing in an announced week apart (d 0.32 at 7 days for S = 0.65, 0.12 for S = 0.85), more for the less secure agent, as Diamond et al. report via the sbarra-hazan note.
- **Knowing without feeling after loss**: K keeps how he would answer while F relaxes when he is overdue, which gives protest, despair and detachment as consequences of the return model, and ungrafting through ω_j.
- **The partner prior is her own answering in her own body** ("would I answer, if I felt the way he looks?"), the deepest use of Principle 3 in the round.
- **Habituation of being answered emerges** (a gap I fill): the Kalman gain falls as Σ narrows, so the hundredth warm answer from a steady partner moves her less than the first, and the volatility law re-sensitises her when his answering changes. Neither H2 (stated limit) nor H4 has this.

If it works, H6 is the design whose individual and clinical differences are closest to the attachment literature in the repository: secure, avoidant-like, anxious-like and disorganised-like regions, specific to an act direction and to a person, generalised through a shared self bank (Collins and Read's hierarchy, checked), with earned security in weeks against a responsive partner (§6.2: 20 days to 4 days depending on his unbidden comfort and her self volatility).

### 3.2 Do four attachment-like patterns really emerge without labels?

**Without labels, yes; as the patterns Ainsworth coded, partly.**
- No variable names a style, and no switch sets one (§13). The corners come from histories through innate forms (β for the LCB, h₀ and the efficacy product, the volatility law, competing hazards). That is honest emergence within an innate form, which the rules allow (CF4 O6), and G12 checks whether the data alone separate them in (μ, σ).
- **But the histories that produce them are themselves hand-chosen regimes** (90 % warm; 8 % warm and 50 % cold; Markov switching; 50 % warm and 45 % cold). The emergence claim is "different answer statistics produce different regions". G13 (H6 hazard against a risk-averse bandit on held-out act timing) is the test that matters.
- **Against the Strange Situation as the ainsworth note quotes it:**
  - *Secure (B)* "actively seeks" proximity at reunion with little resistance or avoidance: matches.
  - *Avoidant (A)*: "conspicuous avoidance of proximity ... in the reunion episodes"; gaze averted, head turned: H6's rejecting corner raises exactly the low-exposure acts (gaze away, turning to the world) with d high inside. Matches, including the reunion as diagnostic (§5.2).
  - *Resistant (C)*: "conspicuous contact- and interaction-resisting behavior" together with "moderate-to-strong seeking of proximity": **ambivalence with anger**. H6's volatile corner gives more approach and monitoring but **no resistance**: nothing in her act families pushes him away while seeking him. The frightening corner raises approach and gaze aversion together, which is avoidance mixed with approach, not resistance.
  - *Disorganised (D)*: the duschinsky note's indices include "simultaneous display of contradictory behavior patterns" and "freezing, stilling". H6's frightening corner gives the first in a weak form; freezing is not expressible, and H6 rightly refuses to code D indices on a rendered face.
  - And H6's "frightening haven" is a **mix of warm and cold answers**. Main and Hesse's account [mem] is that the caregiver is the *source of alarm*: "fright without solution". Coldness is not fright.

So three of four regions map well (secure, avoidant-like, anxious-like without its anger), and the fourth is "inconsistent" more than "frightening".

### 3.3 Is satiation always reachable (Principle 6)?

**Against a partner who answers at least p★ and is warm enough to feed contact, yes; otherwise not, and in one case the design's own switches conflict.**
- The satiation inequality is a real improvement: on the event clock with q ≤ q_max there is a true floor, and the worst temperament corner satiates on 85.5 % of counted events against p = 0.9 (99.8 % with a repaired history). s_ans becomes pure speed (7, 13, 29 bids at 1, 0.5, 0.25).
- **p★ is set by G2 to the 25th percentile** of Seamless pairs' non-cold answer fraction. So by construction about a quarter of ordinary partners answer below p★, and the worst-temperament agent cannot be satiated by them. A per-person need that one partner can never meet may be affectively right (it is what an anxious person with a reserved partner feels), but it must be stated as such, and something must end it.
- **The contact part needs warmth.** θ_eff = θ + λ_c [n − δ_n]₊ reaches 0.55 + 0.6 × 0.8 = 1.03 after a long absence for the worst corner (and 0.78 for the best), above any reachable S, so after an absence only the contact integrator falling can end the pull. n falls only through c_j = present · live · [w_t]₊ · a_t, and [w_t]₊ is warmth above his rest. Under switch (g) = g1 ("the non-cold row is primary: an attentive, calm answer satisfies"), a calm, attentive, non-smiling partner satisfies the confidence part but **never lowers n**, so after any long absence his reserved but faithful company never ends her longing. The two parts of one need disagree about what satisfies it.

*Repairs (O2 and O3 below).*

### 3.4 Objections, each with a repair

**O1. The latent flow leaks exact zero through the carried latent (Z1).** Serious against a binding finding; not fatal. *Repair:* the overlay latent of Z1 (graft from H2), or G14's no-go branch made the default. Run the bitwise A/B test of §3.7(d) across a deficit ending in satiation, not only across sated runs.

**O2. Contact satiation needs warmth even when the switch says calm answers satisfy.** *Repair:* c_j follows switch (g): under g1, c_j = present · live · a_t · [non-cold]; under g0, warmth as now. State the satiation inequality with θ_eff at the worst n after a 7-day absence, and add a unit test: a calm, attending, reliably answering partner ends the pull within a stated time after every absence length in the box.

**O3. A partner who answers below p★ leaves a per-person deficit that never ends.** *Repair:* two options, either acceptable.
- Allocation by share of relief, with retirement (H2's rule): if j has relieved nothing for a temperament-set time, his bundle's weight in the energy decays, so the pull fades as she "gives up on him", which is also the despair-to-detachment path in a present but unresponsive relationship.
- Or setpoint.adapt on by default **for the per-person bank only**, so θ_j drifts toward what he can give, bounded below, and contact restores it. State in §3.6 that p★ is a property of the partner population, not a guarantee for every partner.

**O4. The latent flow moves her body block, which contradicts the deactivation story.** The flow touches x^b, x^m and x^r (§3.2), so a deficit with a rejecting history pulls her *body* state toward play-like regions. But the evidence H6 cites for the avoidant region (Sroufe and Waters [mem]) and the suppression literature (Ochsner note: arousal rises with suppression) say the display changes while the body stays aroused. *Repair:* restrict the flow to x^m (and x^r if wanted), never x^b, so a deactivating flow reshapes what she shows and keeps her body in distress: d high inside, calm outside. This also makes the avoidant region distinguishable from a true calm in o_t, which the five-part protocol needs.

**O5. The frightening corner is inconsistency, not fright; the resistant pattern's anger is missing (§3.2).** *Repairs:*
- **fright:** a "his answer raised my alarm" row, written when his identified answer raises her safety load (startle, the existing hurt seed simulated on her body), so the haven that frightens is one whose answers raise the safety need while the bond raises approach: two needs in conflict, Main and Hesse's paradox as two flat-bottomed energies with opposite gradients;
- **resistance:** let the hurt-avoidance hazard include her own refusal displays (H2's innate refusal displays in her own control space are the right graft) directed *at him while present*, so h̄ raises approach-with-refusal in the volatile corner: Ainsworth's C as approach plus resistance, not approach plus monitoring.
- Then rerun c8b with four histories, and keep G16's refusal of D indices.

**O6. Answer windows at phrase and turn boundaries tie the bond's clock to turn rate.** Counted events come from her acts at boundaries; a fast exchange satiates faster than a slow one, and a long, quiet, companionable evening feeds only the contact integrator. That is defensible (bids are how confidence is learned), but it is a route by which turn phase shapes the relational regions. *Repair:* report in CD1's part 1 whether bank-content regions differ between fast- and slow-turn sessions at matched answer rates; if they do, count events per minute of mutual attention rather than per boundary.

**O7. Escalation is not expressible in the pair (Z5).** *Repair:* signed γ_L from the identified kernel.

**O8. The need runs on innate Bernoulli rows** (stated in §14.2). "Answered warmly", "turned against", "unanswered while attending" are thresholded categories of his read signal: not emotion labels, but the CD3 shared finding (warmth defined by a fixed set of innate displays) applies. Fair, stated; no further repair beyond G17's calibration.

**What H6 cannot express, from my angle** (beyond §14.2, which I accept): Ainsworth's resistance and Main–Hesse's fright (O5); escalation with him (O7); composure and held feeling outside relational regions (no shown/held split; the generic latent carries it); non-relational emotion and mood (stated); development beyond a juvenile volatility schedule (no change in *what* she can feel, only in how fast she learns); satiation by a reserved partner after absence (O2). **What it expresses that no other design can:** security as confidence about being met, per act direction and per person, generalised by a self bank; repair as a held-open horizon that makes security buffer hurt; habituation of being answered; longing in trusted absence; knowing without feeling after loss; earned security with a time course.

### 3.5 Novelty

**Closest earlier candidates:** Fn5 (parent); Gx3 (Fn5 × Fx1: bids as held acts released by a lottery set by the answer model); D4/B4 (bids, answers, hurt, repair by transport); Fx2 (pending hurts); outside, Hiolle, Lewis and Cañamero's responsiveness-shaped comfort (canamero note), Behrens' learned volatility and the HGF [mem], neural-linear bandits [mem], DeltaNet as recursive least squares [mem].

**New this round:**
- **confidence heads inside a recurrent core**: delta-rule heads that carry a covariance and a per-direction volatility on an event clock, read by the core like any head. Covariance-carrying fast weights are known in pieces [mem: Kalman and RLS readings of linear attention]; using them as heads whose uncertainty the core reads, with a need that lives on a twin no network reads, is new as a combination;
- the **satiation inequality** tying temperament bounds to a feasible answer rate: Principle 6 as a box constraint with a unit test;
- **competing hazards** for approach and hurt-avoidance, which made the frightening corner expressible at all (Fn5 could not, c8_disorg.py);
- the **pending split** rebuilt as information-form freedom inside a filter.

CF4's question stands: as an operation it is a Kalman bandit with a risk term and a dead zone; as a whole it inverts the bandit into a satiable need (§6.4's supply-independence check is the right evidence). Less new at the level of the primitive than H2's leaning space or H4's gated morphogen; the most complete *affective* model of the three.

### 3.6 Cost (note)

About 100 M parameters (0.2 GB weights, 0.9–1.3 GB resident), 6–12 ms per 66.7-ms frame plus 150–250 ms excursion rollouts in a worker; $200–330 per run with a 3× contingency, programme $1.2–2.2 k. Cheapest to train of the three. My repairs add an overlay buffer in the latent, two rows (alarm, refusal), and a retirement rule. Nothing blocks the M1.

### 3.7 Did Fn5's objections land? Does H6 beat Fn5?

| Parent objection | H6 | Verdict |
|---|---|---|
| CF1 O1 satiability vs volatile partner | event clock, q cap, satiation inequality, unit test | landed (O2, O3 above: the contact part and sub-p★ partners) |
| CF1 O2 expected separations | contact integrator, checked over a week | landed (O2 above on warmth) |
| CF1 O3/Y2 RS sign | stake sizes, expectation lowers threshold, checked | landed |
| CF1 O4 s_ans changed the ceiling | event thinning; identical stationary LCB | **landed exactly** |
| CF1 O5 rupture base rates | expected-answer weighting, boundaries, τ_r fitted (G6) | landed |
| CF1 O6 draft reads his distress | listed as P6′ route 6, switch | landed |
| CF1 O7 r = .24 | temperament per seat, moderate pre-registered association | landed |
| CF1 O8 disorganised, caregiving | competing hazards (checked); caregiving mirror | landed in form (O5 above on fright) |
| CF1 O9 non-attachment emotion | answer-quality rows; per-need protocol | partly (stated limit) |
| CF4 O1 IS-9's element beside the core | confidence heads inside the core, deep shared keys, learned projection | **landed** |
| CF4 O2 no floor, σ(2) ceiling, θ_max | all three corrected and checked | landed |
| CF4 O3 insurance reads his predicted state | his key held at κ_t | landed |
| CF4 O4 S named and fed to the core | S only inside the energy, felt twin unread | landed |
| CF4 O5 ubiquitous ruptures | = CF1 O5 | landed |
| CF4 O6 corners from the form | G12 | landed as a test |
| CF4 O7 max bias, return likelihood | soft-max; piecewise-exponential hazard | landed |
| CF4 cannot-express (quality, we-ness) | answer-quality rows; we-ness stated | partly |
| round-F finding: exact zero literally | gates boolean; unit test over sated runs; after-effect deferred to G14 | **not fully**: the latent flow is a new persistent carrier (O1) |

**H6 beats Fn5: yes.** Every CF1 and CF4 objection has a numbered change, several checked in scratch; the working model now lives in the core; Principle 6 has a stated inequality; the frightening corner became expressible. The one regression is self-made: the new latent flow reopens the exact-zero question the round-F finding closed, and O1's repair closes it again.

---

## 4. What each cannot express, on my angle (summary)

| Topic | H2 | H4 | H6 |
|---|---|---|---|
| **Development** | juvenile frame, κ_dev and κ_lean,j clocks; what she can feel grows with own self-stress | **strongest**: differentiation by growth, contingency clock, local marks, juvenile reads whole (no maturation floor, O8) | juvenile self volatility only: how fast she learns, not what she can feel |
| **Individual and clinical differences** | temperament rank 16; alexithymia (T_sel); numbness (low prestress); brittleness; dependence (κ_lean) | temperament from frozen early fluctuations; mood regimes (flat vs spreading); act-specific inhibition | **strongest for attachment**: four regions per direction and person, earned security; RS from the self bank; missing resistance and fright (O5) |
| **Drift in long relationships** | q_j, familiarity decay in absence (30 d), creep spectrum | trust with 3-week half-life, rest anchor refresh | volatility per direction; drift tracked by q |
| **Rupture and repair** | located held stress on his coupling members, fast release by warmth (Z4) | located at the act site, erased by any warm exchange (Z4, O1, O2) | **strongest**: pending split, repair rows, repair glow, carry-over shrinking with repair history |
| **Habituation** | not expressible (stated) | possibly by node adapters; unstated | **emerges** from the Kalman gain, re-sensitised by volatility |
| **Grief** | protest/despair/detachment as trajectories; ungraft by self (switch); leaning released (daily, Z3) | imprint ungrafts; d_j orphaned (O7) | protest, despair, detachment from the return model; knowing without feeling |
| **Composure, held feeling** | **strongest**: exact shown/held split, cost, four releases | D kept out of S by vertical inhibition | none outside the latent flow |
| **The pair** | **strongest**: both signs of Δα; stability cap; he cannot lean on her | diffusive only (Z5) | damping only (Z5); caregiving mirror |
| **Expected vs unexpected separation** | not yet (Z3) | not yet (Z3) | yes |

---

## 5. Fatal objections

**None.** Every objection above has a repair that keeps the core idea:
- H2's reafference leak and daily leaning release are fixed by an efference copy and a remembered support, both inside the frame's own algebra;
- H4's instant repair and diffusive contact are fixed by kinetics and a signed contact matrix inside the Morphogen Step;
- H6's latent-flow leak and contact-warmth conflict are fixed by an overlay latent and by making contact follow switch (g).

---

## 6. Single most original design, and close second

**Most original: H4, Face Morphogen.**
- It is the design furthest from any known architecture: an affective state that is a pattern on her own body surface, selected among the sheet's own eigenmodes by a context-dependent growth rate, on a metric that grows by a contingency-driven law.
- It is the only one in which **development changes what she can feel**, not only how fast she learns, and in which **mood sets whether a feeling stays where it landed**. Both are claims about affective life no other design can state.
- This round made it truer rather than safer: the gated strata turn a medium built to keep its symmetry breaks into one that also forgets exactly when the carried constraint requires; the 2-D checks narrowed the history claim to local, dose-dependent marks plus frozen early noise, which is a better account of individuality than the parent's; and the regime constraint is a design law found by the designer's own checks.
- It reads him most literally through her own body (his face landing node to node, completed by her kinetics at her size and in her mood).

**Close second: H2, the Held Frame.** Its leaning space is the most original single operation in my three files: the hidden regulator, silent while present and revealed on removal, as an exact null-space split, with composure as priced co-contraction and the pair as a phase relation between his answer timing and her spectrum. It is less radical as a whole than H4 (the prestress operator is E2's) but its new pieces land affective science more exactly than anything else this round.

H6 is the most complete *affective* model of the three, especially for individual differences, rupture and repair, habituation and grief, but its primitive (a covariance-carrying delta-rule head) is the least new.

---

## 7. The next deeper step for each

- **H2:** the remembered support (object constancy) with Surv_ret, and G7 split by expected vs overdue departures; then §10.2 item 15's second frame for him, so "he leans on me" and Coan's self–other overlap are expressible. Run G6 (release after the audience leaves) on released features first: it is cheap and tests the most distinctive affective claim.
- **H4:** the four-history attachment toy on the sheet stand-in (with a dose-proportional, finite-rate repair and two-site ruptures), to see whether secure, deactivating, anxious and resistant-like regimes emerge from R, Q and S's vertical inhibition; then the signed contact matrix tested against Butler and Randall's two signatures and Feldman's matching band.
- **H6:** the overlay latent (exact zero literal across satiation), contact following switch (g), and the alarm and refusal rows; then rerun the four corners to see whether resistant- and frightened-like regions separate from the anxious and avoidant ones without any style variable.

## 8. The most important repair per design (one line each)

- **H2:** read her own face through an efference copy of the need overlay, so P12's bitwise exact zero is true with her own feedback on (Z1); close behind, the remembered support so an ordinary goodbye is not a collapse (Z3).
- **H4:** make repair a dose with finite kinetics (and deposit hurt also where it is felt), so Mesman's negative carry-over survives the first warm answer at reunion (Z4, O1–O2).
- **H6:** move the latent flow into a memoryless overlay on the latent (and off the body block), so exact zero holds literally after satiation and deactivation stays calm outside, aroused inside (O1, O4); close behind, contact satiation that follows switch (g) (O2).
