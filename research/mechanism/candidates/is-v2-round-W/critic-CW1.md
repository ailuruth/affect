# Critic CW1, round W: affective science, the dyad over months, and what each design cannot express

Procedure: the sixth decision (problem-internal-state-v2.md; round-A 00-critic-brief.md, REPLACEMENT PROCEDURE). For each design: strongest form, objections each with a repair, novelty, then cost as a note. Nothing is averaged or ranked. I designed none of these and had not read critic-CW2.md when I wrote this.

Checks are numpy toys in /tmp/claude-0/cw1/ (w1.py, w2.py, w3.py), with constants stated. They test one claim per design. They say nothing about people.

Literature tags marked [mem] are from memory and not re-read for this review.

---

## W1, the Condensate, deeper (parent U3)

### 1. Strongest form

W1 keeps U3's reading of affect as phase behaviour:
- onset is nucleation;
- mood is an aged droplet that recruits congruent input;
- mixed feelings are droplets that do not mix;
- flooding is spinodal decomposition.

It then closes the four dyad gaps CU1 found in U3.

1. **The ache ages.** A year apart now differs from a week apart. The difference is in how long catching up takes (13 evenings against 1), and at the moment of reunion it shows in a memoryless dissolution-flux readout ("I missed you so much"). The pull stays capped. This is the first design in the line where the length of a separation has a bounded, felt trace without the pull becoming unbounded [mem: Diamond, Hicks and Otter-Henderson 2008 on separations].
2. **Giving up reaches her need-free behaviour.** Guard-read bids fall about tenfold toward a refusing partner.
3. **A probe lets her test the waters.**
4. **Re-entrance gives "too much of a good thing" from structure.** When χ_BS < 0, excess of one component dissolves the shared droplet. This is the first mechanism in the competition for the cloying or smothering side of warmth. It fits work showing that visible, excessive support can backfire [mem: Bolger, Zuckerman and Kessler 2000 on invisible support; over-solicitousness].

**Prospects.** P⁺ and P⁻ are innate immiscible species, so hope and dread can coexist without cancelling. This is the right shape for anticipation that is mixed, not netted [mem: Larsen and McGraw on mixed emotions].

**If it works:** one operation gives mood, mixed feeling, saturation with a kept excess, a turned-away guard with hysteresis, and depth read by co-condensation, all with stores that are bounded by construction.

### 2. Objections with repairs

**W1-1. The gate never forgets across absence, so there is no re-attunement after a year (serious; the dyad over months).** M changes only on dither and answer events. It has no leak and no nightly decay (§3.4). After a year apart, a gate that was open on the last evening is still open at the first glance of reunion. His baselines are a year old, yet contact counts at once. Reunion research describes the opposite: after long separation there is a period of re-attunement, strangeness and shyness [mem: emotional cycle of deployment, Pincus et al.; reunion distress in couples]. W2 halves M nightly and so does not have this defect.

*Repair:* leak M with absence, for example M ← M·2^{−Δt/τ_M} with τ_M of a few days of absence. The gate then reopens on fresh evidence. The ageing-ache flux carries "I missed you", and the closed gate carries "you are a little strange to me", for the first half hour. A related cost is that his baselines are stale. Widen his MAD units by a factor that grows with time since contact, so his first expressions read with less confidence.

**W1-2. Prospects see only 5–60 s, and only counted contact (expressive gap).** Hope and dread over hours and days cannot be expressed: waiting for him to come home tonight, or dreading Thursday's conversation. Nor can dread of anything other than losing contact with him, such as a hard day at work or his anger when contact is assured. In appraisal terms, the stake is a single goal [mem: Lazarus; Ortony–Clore–Collins on prospect-based emotions]. A conversation that will bring more contact but a painful one reads as hope.

*Repairs:*
- (a) A slow prospect channel rolled on the keep-pool clock (nightly or hourly), fed by U2's time keys from his words only (CU1's graft, Report 43 §4 item 9). This is need-free, so it may be stored.
- (b) Sign the stake on the predicted change of the need-free 𝔅 free-energy contribution of his clients, not only on counted contact. A coming painful exchange then emits P⁻ even though contact rises.

**W1-3. Per-partner keep sub-pools settle an operator question by construction.** CU2 asked "May a new close tie thin an old one's depth?" (Report 43 §4). With a fixed capacity per person, the answer is always no. There is no `depth.zero_sum` switch in §10. The cap of 8 people also leaves the ninth undefined: who is evicted, and does eviction erase his record?

*Repair:* add `depth.zero_sum` (per-person budgets / shared), as W2 does. Specify eviction: the least deep pool is released into 𝔎₀ by ripening, and the depth record is kept.

**W1-4. Reunion growing with separation is also decided by construction.** "Should the intensity of a reunion grow, boundedly, with the length of a separation?" is an open operator question (Report 43 §4). W1 ages the ache unconditionally.

*Repair:* add W2's switch `ache.ages`, with k_min = k₀ as the off setting.

**W1-5. The probe does not fall with the guard.** p(τ) reads only the clock. The binding wording ("rises with time") is met, but CU1's form falls with the guard as well. Without that, a deeply wounded her and a lightly wounded her test the waters at the same rate once τ has run.

*Repair:* p(τ)·(1 − ½v^G), as in W2 and W3. G6b already covers the check.

**W1-6. Companionable silence still feeds only through tracking or answers (stated in §9.1).** Over months, a large share of a couple's time is low-motion co-presence: cooking, driving, reading side by side. W1 measures r per event at 4 events/s. My check reproduces its opening time.

[ran, w1.py] At r = 0.05 the gate opens in a median of 27.9 min (max 44; W1 reports 24.9). At r = 0.03 with κ left at 0.025, 5 of 12 runs never open in 2 h.

So the gate depends on G0 resetting κ = r̂/2, as W1 says. Quiet co-presence with r near 0 will not feed.

*Repair:* a co-presence channel whose evidence is a long-window e-process on **mutual orientation and voice-turn coupling**. It is gated by the same decoy rule, and it feeds at a low rate (c_cp ≪ c_att). It is then contingent, but on a much slower clock.

**W1-7 (minor).** "Too much of a good thing" acts on the shared droplet, not on the need. That is right for cloying. W1 should state that re-entrance never reads 𝔑. It does not, but the claim should be in G9.

### 3. Novelty

**New in round W:**
- an ageing ache with a flux readout;
- a bounded CUSUM gate as the M species of the coacervate;
- prospects as innate immiscible species;
- re-entrance inside plain Flory–Huggins by freeing a sign.

**Borrowed:** CUSUM (Page), Siegmund's approximation, Flory–Huggins.

**Whether it beats U3:** yes. Every CU1 U3 objection is answered with a run, except that the valence-blind depth becomes a box (`depth.met`), which is correct as an operator question.

### 4. Cost (note)

About $160–480, as U3. Prospect roll-forward at 1 Hz is the new runtime item. W1's own estimate is ≈ 1.3 MFLOP. It must be measured in G7 during flooding.

---

## W2, the Held Droplet (cross U3 × U1)

### 1. Strongest form

W2 makes a shared moment a physical object: a coacervate of her press H and his press P in a per-partner meeting pool. From one free energy it derives four things U1 had to choose by hand.

**(a) Mutual load as stoichiometry.** The droplet takes min(H, P). Pressing harder alone stays free and shows on her face as unanswered press. U1's hand-chosen min becomes the lever rule.

**(b) Stick–slip as binodal against spinodal.** A moment starts only with strong pressure and close agreement, and it holds with less of both ("our joke holds with a glance").

**(c) Fall-through as dissolution flux.** Her bound press is released when he eases, with no added spring-back rule.

**(d) Endings by three counterfactual re-solves:** released, slipped, faded, drifted, joint. Who ended a moment is a computed fact.

**Over months:**
- **Grooves.** Moments that held long wear in at their content. Worn ground nucleates at lower pressure, so old shared ground comes back easily.
- **Sore spots.** A topic where he ends things raises the barrier there. Avoidance emerges, and Claude sees only which snippets are chosen.
- **The guard ages.** An old grievance dissolves more slowly than a fresh one [mem: McCullough, Fincham and Tsang 2003 on forgiveness trajectories].
- **The guard drains by his reaching only in proportion to his answering.** The taker now drives her away in 27 of 27 grid points; for U1 it was 3 of 108.

**The relational phase portrait:**
- being in it together;
- reaching unmet;
- being reached for;
- old ground;
- the avoided topic.

These are the conversation-analytic and Gottman-style dyad quantities (bids, turning toward, perpetual problems, repair [mem: Gottman and Driver; Tronick on mismatch and repair]) as phases of one operation. No other design in the competition has all of them.

**If it works:** "we were in it together", "I was left holding it" and "we don't go there any more" become observable, conserved and need-free, and they are learnable against Seamless hold durations (loss 3).

### 2. Objections with repairs

**W2-1. Sore spots cancel grooves on the topics a couple loves most (serious; the dyad over months).** ψ is deposited by every ending by him of a mutual droplet, not only by the hurtful ones (§0.5). Ordinary moments end by him about half the time. The topics they share most are therefore also the ones he ends most. Both fields are logistic toward φ_max, so both saturate at the same bins, and the content law −κ_g φ + κ_s ψ then nets out.

[ran, w2.py] Toy setup:
- 32 bins, two loved topics, one genuinely sore topic where he ends 90 % of moments against 50 % elsewhere;
- 20 moments a day for a year;
- W2's logistic deposit and 120-night decay;
- κ_g = κ_s.

Results, as written:

| Topic | φ | ψ | Net Δχ |
|---|---|---|---|
| loved topic 10 | 0.94 | 0.85 | −0.09 |
| loved topic 24 | | | −0.13 |
| sore topic | 0.82 | 0.73 | −0.10 |

The sore topic cannot be told from the loved ones. Depositing ψ only on the excess of his ending share over a 0.5 null gives:

| Topic | ψ | Net Δχ |
|---|---|---|
| loved topics | 0.00 | −0.93 / −0.89 |
| sore topic | 0.64 | −0.18 |

*Repairs (either):*
- (a) Deposit ψ only on endings that fired hurt (the frozen head expected continuation). This is already computed in §0.4.
- (b) Keep a per-bin EMA of his-ending share and deposit at the excess over a matched null.

Also stop the saturation from erasing rate differences: deposit φ and ψ with a common normaliser, or use a ratio field log((φ+c)/(ψ+c)) in χ_HP.

**W2-2. Sore spots settle an operator question by construction.** "`hurt.avoid`: may hurt teach her to stop bringing a topic up? Off by default" (Report 42 §4) is open. W2 builds ψ and the content-spring push away from it unconditionally.

*Repair:* put κ_s and the ∂_yψ term behind `hurt.avoid` (on / off), with no default.

**W2-3. `detach` is given a second meaning, and a binding repair becomes a switch.** In Report 41 §4 item 8, `detach` lowers the depth used for the level over months. In W2, `detach` switches the whole guard's effect on approach. Two problems follow:
- With it off, giving up never reaches her need-free behaviour, which is a binding finding (Report 43 §4 item 7), not an operator question.
- The months-scale detach of Report 41 is absent.

The pre-§7 rule asks that a switch mean one thing across designs.

*Repair:* rename W2's switch `guard.turns`, or drop it and keep the guard on, as the binding requires. Add `detach` with Report 41's meaning: a need-free clock on condensed v^G that lowers dep_eff, never the record, and is reversed by his reaching or a met probe.

**W2-4. Every ending by him can hurt, including ones the world caused (serious).** A phone rings, a child cries, the pot boils over. The three re-solves classify the ending as "released by him", and hurt fires wherever the frozen head expected continuation. Over months, a responsive partner in a busy household accrues guard from interruptions. Satisfied couples attribute such exits charitably, and distressed couples do not [mem: Bradbury and Fincham 1990 on relationship-enhancing attributions].

*Repairs:*
- (a) The common-driver mask W3 proposes: exclude endings with a shared onset across both people's channels, or a loud non-speech audio event in the 1 s before.
- (b) Scale hurt by his recent unmet share ū_j, so a partner who usually turns toward her is given the benefit of the doubt. This is need-free, and it makes charity grow with his record.

**W2-5. Comforting and listening count as reaching unmet (expressive gap).** In a disclosure–listening exchange she pours out (large H) and he holds (small, quiet P). The droplet takes min(H, P), and it holds at most about 2.2 of the other side per unit. Most of her press therefore stays free, and her face shows "unanswered press" while she is being listened to well. Perceived partner responsiveness is mostly this asymmetric case: understanding, validation and care from the listener [mem: Reis and Shaver; Reis, Clark and Holmes 2004]. CU1's U1-5 (quiet responders) returns here in a sharper form, because the stoichiometric limit is now a law.

*Repairs:*
- Enter his listening acts (gaze on her, backchannels, matched pauses) as P with their own learned scale.
- Let χ_HP depend on act type, so a listening droplet can take a larger H : P ratio.
- Add a G-check that a quiet, contingent listener yields λ^mut within a stated ratio of an expressive one.

**W2-6. Moments are seconds long only (expressive gap).** τ_a = 3 s bounds a droplet to about 6–10 s past both acts. Quiet pairs need the gate and attention. "An evening that was ours", a long laughing fit, or a long shared silence while driving is not a droplet.

*Repair:* let a droplet's age lengthen the decay of the totals bound in it, τ_a(α) = τ_a·e^{c α}, bounded. An old moment then outlasts its acts, and G2b measures the hold durations. Or add a slow shared-activity species fed by co-presence evidence.

**W2-7 (observation, not an objection).** The ambivalent partner (answers 20 %, 2 bids a day) never loses her in a year. That is defensible: anxious attachment holds on [mem: Mikulincer and Shaver]. But the guard constants (η_G, η_r, β_G, f) now encode an attachment style. Name them as a temperament axis in h, so the operator sees that choosing them chooses whether she clings or leaves.

### 3. Novelty

**Genuinely new:**
- the held moment as a coacervate;
- the min of mutual load derived as stoichiometry;
- friction replaced by binodal–spinodal hysteresis in pressure and in alignment;
- endings as dissolution modes;
- grooves as heterogeneous nucleation seeds;
- sore spots as hydrotropes;
- the guard as an ageing gel.

**Borrowed:** U1's ending taxonomy and content spring, U3's operation, CU1's repairs.

The whole is more than either parent. It unifies the dyad mechanism CU1 rated strongest (U1) under the primitive both U-critics rated most original (U3), and it removes U1's hand-chosen parts.

**Whether it beats its parents:**
- **U1:** yes. The taker grid goes from 3/108 to 27/27. The min and the cone are derived. Sore spots and repair gain are present, though see W2-1 and W2-2.
- **U3:** yes on the dyad. It ages the ache under a switch, which W1 lacks. It is equal on mood.

### 4. Cost (note)

About $160–480. Endings add three tiny solves each. The meeting pool is latency-bound and can run on CPU.

---

## W3, the Pair Flock (new primitive: collective motion)

### 1. Strongest form

FLOCK makes **who leads whom, by how much and at what lag** a first-class, antisymmetric, rate-limited quantity:
- twelve channel-agents, six per body;
- his agents read through her own inverse head;
- a lead matrix ℓ;
- an order parameter;
- turning waves.

Affective science has a large literature on this quantity and no mechanism in this competition gives it directly:
- directional emotional influence in couples: whose affect drives whose [mem: Butler 2011, temporal interpersonal emotion systems; Levenson and Gottman 1983, physiological linkage; Ferrer and Helm 2013, coupled oscillators];
- leading and following in nonverbal synchrony [mem: Ramseyer and Tschacher 2011; Feldman, bio-behavioural synchrony];
- in couples' conflict, "accepting influence" [mem: Gottman 1998].

**Hand-off of the lead** is the conversational rhythm of mutual influence. A she-leads-nobody-follows region is pursuit without response.

**Prospects.** The stake sign as a forecast of rejoining or losing the flock gives hope and dread a mechanism tied to the dyad's own order parameter.

**The need.** Couzin's zones give a pull that is exactly zero inside the orientation radius. The need acts only as her turning toward him, never as steering him, and leadership is explicitly not a lever.

**If it works:** "lately she follows him in everything" and "tonight she set the mood" become measurable, need-free states, and a turning wave crossing from his face into hers is emotional contagion with a speed.

### 2. Objections with repairs

**W3-1. Complementary responding reads as him leading and as refusal (serious; what it cannot express).** FLOCK only aligns. Much of what partners do is complementary, not mimetic:
- he softens as she escalates;
- she goes small as he goes big (dominance–submission complementarity [mem: Tiedens and Fragale 2003; Sadler and Woody]);
- he calms as she gets distressed, which is soothing.

[ran, w3.py] Two 16-d heading streams at 10 Hz. B follows A at 0.4 s with the sign reversed (complementary follow). W3's ℓ_{B←A} is −0.295, which reads as **B leads A**. The aligned follow gives +0.294. The zero-lag cosine is −0.51, so B's headings are anti-aligned. This matches W3's refusal criterion ("his headings turn away, anti-aligned for more than 2 s").

A soothing partner is therefore read as leading her and as refusing her.

*Repairs:*
- (a) Align up to a learned orthogonal map per ordered pair of channel types: the target m_i = Σ_j w_ij R_ij h_j, with R_ij learned from Seamless and initialised to I. Precedence uses ⟨h_i, R_ij h_j,t−τ⟩, so complementary following is following.
- (b) Define refusal from answers and gaze (an unanswered due bid plus his gaze leaving her), never from heading anti-alignment.

**W3-2. Stillness is masked, so calm togetherness is invisible (serious, stated by the designer).** A still stream has no heading and contributes nothing. Over months this is a large share of a couple's time: holding, resting, comfortable silence, the still comforting presence. Masking was chosen so the still face cannot look aligned. The same masking also prevents being still together from registering as being together. §2's region "near-zero speed with high φ" contradicts the mask.

*Repair:* augment the heading space with a rest axis, so a stream below s_min has heading e_rest and two resting bodies are aligned. The still face is then excluded by the contingency gate and liveness, which already exclude it, rather than by masking.

**W3-3. At s_ans = 0 only unprompted warmth feeds, so the responsive partner feeds least (serious; the dyad).** I = c·W·A·G·L·[e]_+. His warmth inside an answer counts with weight s_ans, and unprompted warmth counts fully. At s_ans = 0:
- a partner whose warmth comes in answer to her, the best partner by the responsiveness literature [mem: Reis], feeds nothing through that warmth;
- a calm, contingent, unsmiling partner (W relative to baseline near 0) never satiates her, though W1 and W2 test exactly that case and pass it.

The five-way product also makes intake fragile: any factor near 0 starves her.

*Repairs:*
- Add an attention term gated by G·L, as in W1 and W2: c_att·A·G·L, which feeds at s_ans = 0.
- Let W multiply that term (1 + w·W) rather than gate it.
- Add W1's G5 row, "calm, contingent, unsmiling partner at s_ans = 0", to W3's G5.

**W3-4. Drift into indifference never hurts; she yearns at full pull beside a present cold partner.** Refusal requires G to have been open. A partner who slowly stops answering lets G and L close without a single refusal event. U stays at 0, the guard stays at 0, and D rises to D∞, so the pull is at its maximum while he sits there. Gottman's "turning away", which is ignoring rather than rejecting, is the stronger predictor of decline [mem: Gottman and Driver 2005]. W3 has no form for it, and with `detach` off nothing ends the yearning.

*Repair:* fire u^ref on a due need-free bid unanswered against his personal expected answer rate, whether or not G is open. Feed U and the guard from it. That is CU1's and W2's form.

**W3-5. The need is not produced by FLOCK (Principle 10; note).** The zones are an analogy. D is a plain leaky store with a threshold, attached beside the operation.

*Repair, partial:* define the zone radius r_o in the units of FLOCK's own surprise (the vMF NLL of his heading) and curiosity's store in the same way, so at least the other needs are FLOCK quantities. Keep the bond as an explicit constraint and say so, as Principle 10 allows.

**W3-6. Influence has no months-scale record.** P has a fast clock (15 s) and a slow one (10 min). "She has followed him for weeks" is the dyad's power and influence balance. It is not carried.

*Repair:* a need-free day and month EMA of ℓ_net per channel, read by outputs and by the snippet key. It is a statistic, not a weight, so it cannot leak a need. Also add a switch, because whether a long imbalance may change her (resentment, withdrawal) is an operator question.

**W3-7. Operator questions decided by construction:**
- **Depth not zero-sum.** "No capacity normalisation" implements only the no branch of the new-tie question. *Repair:* a `depth.zero_sum` switch with a shared-capacity alternative.
- **The need may change only her onset, never which draft is chosen.** This differs from the ≤ log 4 nats other designs allow. It is a defensible choice, but it is a choice. *Repair:* name it as a switch.
- **Fixed prompt note and the `Him:`/`Her:` tags.** These are presented for approval, which is correct.

### 3. Novelty

**New:**
- precedence-weighted alignment whose weights compare P_ij with P_ji, so the lead is antisymmetric by construction;
- rate-limited geodesic turning on the sphere;
- lead hand-off as a readout;
- the dyad as two flocks of channel-agents read through one body.

**Borrowed:**
- Vicsek alignment;
- Couzin's zones;
- leadership by delayed correlation [mem: Nagy et al. 2010, pigeons];
- the von Mises stationary law (checked by the designer);
- Granger causality or transfer entropy in spirit.

**Useful on its own:** yes. A lead matrix with a closed-form order statistic is a dyadic measurement no other primitive in the competition gives. With W3-1's rotation it covers complementarity as well.

### 4. Cost (note)

About $15–32 a run, with a $350–780 sweep. FLOCK is about 0.5 MFLOP per step at 25 Hz. Cheap.

---

## Cross-design notes (for the writer)

1. **Re-attunement after long absence:**
   - W1 keeps the gate open across any absence (W1-1);
   - W2 halves M nightly;
   - W3 decays liveness in minutes.

   None models the strangeness and shyness of reunion; W1 and W2 model only a longer catch-up.
2. **Complementarity and listening.**
   - Both W2's stoichiometry (W2-5) and W3's alignment (W3-1) read asymmetric care, listening and soothing, as unmet or as opposed.
   - The responsiveness literature puts most of the bond's value in exactly those exchanges.
3. **Interruptions by the world.** Common-driver masks are proposed only in W3. They are needed for W2's endings and for any hurt from "he stopped".
4. **Calm co-presence** without tracking or answers still barely feeds in all three. This repeats Report 42 §4 item 9.
5. **How he sees her** (shame, pride, being understood) remains inexpressible in all three.

## Fatal objections

None. Every objection above has a repair that keeps the core.

## Single most original design

**W2, the Held Droplet.** It is a cross, but the whole is new:
- a shared moment as a two-sided coacervate;
- the mutual-load min, stick–slip and fall-through derived from one free energy;
- grooves and sore spots as nucleation seeds and hydrotropes;
- a relational phase portrait that names, as phases, the dyad quantities the couples literature measures.

W3 is the close second, and it has the more novel primitive (antisymmetric lead).

**Operator questions** (raised or decided by construction here; none decided by me):
- `hurt.avoid` is built in by W2's sore spots;
- `ache.ages` (reunion grows with separation) is built in by W1;
- `depth.zero_sum` is built in by W1 (per-partner pools) and W3 (no capacity);
- `detach` has two meanings: W2's "guard acts on approach" against Report 41's depth-lowering clock;
- whether the need may choose drafts (W3: onset only);
- whether a long lead imbalance may change her (W3-6, new);
- whether hurt from his endings should be discounted by his record (W2-4, new);
- the guard constants as an attachment-style temperament (W2-7).
