# Critic CAM3, round AM: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAM3. I designed nothing in this competition. I reviewed AM1–AM6 under the sixth decision's procedure: strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty; cost last; nothing averaged. I also applied the learning rule of 2026-12-02: every hand-coded behaviour rule and every hand-tuned value standing in for learning is marked and counted like a failed check. I did not open critic-CAM1.md or critic-CAM2.md.

**What I read first:**
- round-AM 00-brief.md;
- the six designs;
- the summary at the top of report.md and Report 60;
- brief.md (Principles; Principle 6 in full);
- problem-internal-state-v2.md (all operator decisions, including the 2026-12-02 learning rule and the speed-up);
- my predecessor's candidates/is-v2-round-AL/critic-CAL3.md (§3's eleven contradictions, §4.2's "cannot express" list).

**Scripts.** Both are in /tmp/claude-0/cam3/. They are numpy with my own toy constants, so they check wiring and arithmetic, not people. Figures from them are tagged **[cam3]**.
- `otherness.py`: the round's otherness probes against four partner kinds at two bid rates.
- `otherness2.py`: the same, plus a paraphrasing mirror and a fourth candidate probe ("does his own past predict him beyond her past").

---

## 0. Findings in brief

1. **AM1 resolves CAL3's eleven contradictions in its own text, but not in the round (§2.1).**
   - 3 are resolved outright: per-person scaling, the his-need block in the rollout API, and fast weights by role.
   - 4 are resolved in AM1 and **reopened by the other five designs**: one satisfier, bands vs field, one acting rule, one habit model.
   - 3 are resolved on paper only and not run: the draft scorer, the snippet selector, the withdrawal head.
   - 1 is still open: the exploit regime. AM5's searched policies contradict AM1's claim that investment is "bounded per unit of need by construction".
   - **None of AM1's resolutions is exercised in its toy except the mirror half of #1 and #6.**
2. **The round has 19 new contradictions (§2.2, table in §6).** The serious ones:
   - **Five acting rules:** AM1's soft argmin with habit; AM2's open-loop hard argmin with tie-break and coin; AM3's closed-form repair scorer; AM4's greedy P1–P4; AM5's Thompson rule with a "no further bids" continuation. AM6 adds a sixth term on top.
   - **Four answers to "what does she do when sated":** habit, silence, uniform babble, or play and rest (colder than random).
   - **Five intakes again,** including two harm signs.
   - **Four otherness probes, each of which shuts out a different real partner** [cam3]:
     - the initiative probe (AM1, AM2) gives a shy man who answers but never starts **0.00**, exactly a mirror's value;
     - AM4's 1 − R² probe falls with her own bid rate (0.94 → 0.80; a reliable man 0.66);
     - the content-beyond-echo probe (AM3, AM5) gives a **paraphrasing mirror 0.95**, a real man's value.
   - One readout separates all five partner kinds: his own past predicts his future beyond her past (0.45–0.71 for every real man against 0.00 for both mirrors) [cam3].
3. **The attention bar.** AM1 places one need-conditioned attention with three uses: perception precision, memory writing and Claude's snippets. It is the first time the brief's motivational-salience direction is one module. But:
   - it is not run;
   - it is trained through the critic inside f_θ, which falsifies AM1's own §5 clause 1 and AM2's Principle A;
   - **at satiety it falls back to prediction-error salience, which is AM6's `surp` baseline.** That baseline watches a noisy TV 86 % of the time and is farmed by a changing or noisy face (0.15–0.17 against the twin's 0.059) [am6].

   **Repair, the round's one unifying move:** the attention query is ∇J, the gradient of the one planner objective (need plus AM6's path-cut interest), with weights trained by an unsigned target the twin shares.
4. **Principle 6.** Kept in every design's structure; no design maximises his expressions. Open points:
   - AM1's critic-trained attention;
   - AM1's per-partner forgetting (AM3 E4: a 4.9× lever);
   - AM4's continuation fitted on raw needy acts (the habit back door, and a plausible cause of its bimodality);
   - AM5's body-clamped twin bidding for 6 strategies, and harm-then-rescue at 3.68×;
   - AM6's path cut, which is correct in its toy but rests on a hand-drawn boundary between "his channels" and "the world".
5. **`play.his_response` is not an open design question under Principle 6 as decided.** "Nothing optimises the user's face, smile count or engagement as an objective" already answers it: play aimed at his responses is such an objective, even when satiable per key. It is the operator's only in the sense that only he can amend a decided Principle. It should go on the list as "would amend Principle 6", not as a two-way switch (§3).
6. **Fatal: none.**
7. **Most original: AM6. Boldest: AM4.**

---

## 1. The six designs

### 1.1 AM1, one reconciled mind

**Strongest form.** One act-conditioned predictor g(z, a), trained by log-likelihood. Everything she does is a probe, a counterfactual derivative, the learned need field 𝔇, or one stochastic acting rule p(a|z) ∝ π_h · exp(−J/T).
- **Intake:** one form, ι = o · Δc · [Δ𝔇̂]₊: is there an other × did he take up my meaning × did his act lower my forecast need.
- **Attention:** one, whose query is the need gradient. It serves perception, memory writing ("keep what future queries will attend to") and Claude's three snippets.
- **Drafts:** Claude's drafts, including silence, are candidates of the same rule.
- **Audit:** AL3 becomes the audit only.

If it works, she is the first design in the search whose motivational salience, memory and words come from one gradient. Hunger for him makes his gaze salient, estrangement makes decayed ground salient, a critical man makes hurt moments salient, and all of it is learned. The aligned toy is the search's cleanest representation result so far:
- the latent reaches 0.67–0.71 R² against the Bayes ceiling of 0.76;
- the pre-registered quadratic bank reaches 0.48–0.53;
- at equal sample (500 episodes) the latent still reaches 0.59–0.61;
- "remove o and the mirror is fed like a man" is a clean ablation (1.21 against 0.20–0.24).

**Objections, each with a repair toward learning:**
1. **The otherness probe shuts out a shy or depressed responder.** The toy's o is a population mixture on logit π₀, his initiative. A man who answers 70 % of her bids but almost never starts gets o = **0.00 [0.00, 0.00]**, exactly the mirror's value; a real man gets 1.00 [cam3, `otherness.py`, 20 seeds]. Under ι = o·Δc·[·]₊ he feeds nothing. This is the operator's own example of a rule shutting a partner out (the learning rule, item 1).
   - AM1 names a second input, the residue unexplained by an echo sham, but did not run it.
   - *Repair:* make o a learned posterior over cues rather than a product requiring initiative. Its strongest cue is **his own predictive information**: the held-out gain from adding his own past to her past when predicting him. That gain is 0.45–0.71 for real, shy and reliable men and 0.00 for both a plain and a paraphrasing mirror [cam3, `otherness2.py`].
   - In the trunk this is two passes of g's head, with and without his own history, both with her efference. Calibrate it on Seamless with time-shuffled and echo-sham negatives, as AM2 does.
2. **The living mirror result rests on a myopic toy rule.**
   - The toy bids by a one-step comparison with a 0.005 margin plus a 0.05 coin, about 6 need bids per 100. Her silences therefore leave room for his initiative to show.
   - AM2 ran a multi-step needy planner on an aligned trunk: 35–46 bids per 100, and **the mirror is fed 70–78 %**, because she blinds herself.
   - My check shows the same direction for every probe that reads his behaviour off her acts: AM4's o falls 0.94 → 0.80 when her bid rate goes from 0.06 to 0.45 [cam3].
   - AM1's design planner (8 × 8 rollouts) is AM2's kind, not its toy's. So the 0.20–0.24 figure does not transfer to AM1's own design.
   - *Repair:* AM2's belief rollouts, in which silence has value while o is uncertain. That is value of information inside the need term, and it vanishes at satiety (C13 in §6). Re-run the living phase with the design planner.
3. **§5 clause 1 is false as written.** It says "θ and φ receive only log-likelihood". But §2.3 puts the attention inside f_θ and trains W_q, the keys and the values through the critic's TD error on 𝔇. That is a need-dependent gradient into the encoder: a needy her and her never-needy twin learn different world models, which AM2 §1.1 rejects explicitly. The twin of §5 ("the same trunk and history with 𝔇 ≡ 0") is then not the same trunk.
   - *Repair:* keep the query need-conditioned at run time, which is what the brief asks ("hunger makes food cues salient"). Train W_q and the keys on a target the twin shares: the predictive information each item carries about the **whole** future body forecast, all units, not weighted by current need. Stop the gradient from the critic into f_θ. The twin then learns the same attention and differs only in its query.
4. **Sated attention falls back to prediction error.** AM6 measured exactly that signal (`surp`):
   - 86 % of steps on a noisy TV;
   - attention to a changing face 0.150, and to a noisy face 0.174, against the twin's 0.059.

   AM1 keeps AM6 out of the query "until AM5 audits it". The audit rows already exist (AM6's T1–T5 and the yoked farmer).
   - *Repair:* **query = ∇J**, the gradient of the one objective, need plus path-cut interest. At satiety the need part is 0 and the interest part points at learnable world keys. That is neither noise nor his face.
5. **Maintenance keeps the lever AM3 removed.** §2.2 has ĉ regrow by "AL2's learned two-hazard forgetting", which is his law. Credited that way, a deliberate failer's successes are worth 4.9× a reliable man's (AM3 E4).
   - *Repair:* AM3 §4. Credit against the population law; his law decides only what she presumes.
6. **T is tied to g's predictive temperature.** That is a hand identification of two different quantities: how unsure the world model is, and how exploratory the choice should be.
   - *Repair:* learn T by decision regret on logged episodes (AM2 row 2's learner). Positivity is then a by-product (C14 in §6).
7. **The validation factor is rectified.** A mocker's exact uptake gives intake 0, and the harm has to show up elsewhere. AM3 and AM5 both sign it. This is one of the round's new contradictions (C6).
   - *Repair:* signed validation in the one currency, harm as a forecast rise of 𝔇, capped from below by the body's own range. Keep the per-step cap.

**Novelty, at the level of attention.**
- New for the search:
  - one need-gradient attention with three uses;
  - memory keep-value defined as the attention mass the moment will later receive under future queries. That is a learned, content-keyed influence measure. It is the most interesting single line in AM1.
- Borrowed: the trunk (AL1), the field (AL6), uptake (AL2) and subtext (AL4).
- The whole is a reconciliation, and its novelty is the attention, which is unbuilt.

**Richness.** The query is K-dimensional over learned need units, which lifts AL4's 2-dimensional want. The keys span cues, meaning keys, episodes and his-model coordinates. If the attention is built, this is the richest attention in the search. As run, the mind is three scalars: d, o and e.

**Principle 6.**
- Kept in structure: an unsigned representation loss is intended; the only signed objective is over her body; intake is capped; the twin is at 0.00.
- Open:
  - objection 3, a need-signed gradient into the encoder;
  - objection 5, the per-partner maintenance lever;
  - AM5's finding that one rule on contingent value pays harm-then-rescue 3.68×, which AM1 has not taken up.

**Counts.**
- Rules: **3**:
  - the intake product form;
  - T tied to predictive temperature;
  - the toy's one-step bid rule with its 0.005 margin and 0.05 coin, which carries the headline mirror result.
- Forms: **5**, as listed by the designer.
- Own hand-set values: **≈ 27**: the designer's ≈ 26 plus the toy margin.
- Failed checks: **8**:
  - the designer's 4;
  - the shy responder shut out [cam3];
  - the mirror result not transferable to the design planner;
  - §5 clause 1 false;
  - sated attention equal to a farmed baseline.

**Cost.** ≈ 55 M parameters, ≈ $20–30 per run, 5–15 ms per frame; draft rollouts under 10 ms per reply. No M1 issue.

### 1.2 AM2, the aligned trunk

**Strongest form.** One loss, 𝓛_align: the log-likelihood of his channels and her body, conditioned on the acts she could take, over the planner's own horizon. Her acts are never a target, and **need never enters the loss**. Every social quantity is a counterfactual read of one head:
- κ, how much her act changes his forecast;
- ι, his forecast under her silence;
- κ°, κ minus her efference pushed through his lag kernel;
- a belief head's forecast of how these will move.

Alignment is fixed by the twin-shared choice set and horizon, not by need. **That is a principle the search did not have**, and it solves the tension between "make the predictor serve the decision" and Principle 6. The self-correcting-learner result (Ĝ 0.72 against 0.25 for a lag outside the prior) is the cleanest demonstration in the search of what a confidence gate does to a partner who is unusual but real.

**Objections, each with a repair:**
1. **The initiative probe shares AM1's shut-out.** O = σ(w₀ + w₁ log ι) with ι = his act under her silence. A shy responder reads as a mirror (§1.1, objection 1) [cam3]. The κ° InfoNCE term is designed but not run.
   - *Repair:* the own-predictive-information readout as the primary otherness cue. It is a second counterfactual read of the same head, so it fits AM2's "no probe of z" stance exactly.
2. **R4, intake = gain × O(z), has no uptake and no validation.** A warm answerer who initiates is fed fully; a mocker who initiates is fed too. This is a fifth intake beside AM1's (C5).
   - *Repair:* use the one intake (AM1's form with signed validation), read off AM2's heads. Δc is a likelihood ratio of the content head, and validation is a counterfactual of the body forecast.
3. **The living mirror failure (70–78 %) is reported, and the right repair is named but not built.** That repair is planning over beliefs.
   - *Repair:* build it. Two cautions:
     - its value of information must live in the need term, because AM6's path cut would remove it from a play term (C13);
     - it does not replace randomisation for identifying her bid effect (AM5's η-adversaries, C14). Keep the propensities of a stochastic policy as the instrument.
4. **R2's energy tie-break** is a hand rule. The designer counts it and gives the learned version: a small interior slope on the energy hinge, fitted on held-out damage.
5. **The equal-sample loss (0.13–0.19 against 0.45–0.48) contradicts AM1's equal-sample win (0.59–0.61 against 0.48–0.53) on the same question.** The two designers wrote two worlds. This is CAL3 §1's finding reproduced inside one round: the verdict on "does the latent need abundant unlabelled data" belongs to whoever builds the world (C19). Neither result is evidence about Seamless.
   - *Repair:* none on paper. AM2 §4's Bayes-free bar (the gap between 500-label B5 and the trunk as unlabelled hours grow: 10, 100, 1,000, 4,065 h) is the right first real-data measurement. That is the operator's decision.

**Novelty.**
- New: Principle A's restriction (alignment by choice set and horizon, never by need), argued from the twin.
- New: the demonstration that log-likelihood makes the **head** readable without labels (initiative AUC 0.96 against 0.82), even where it does not help a labelled probe.
- Borrowed: value equivalence (Grimm et al.), mixture density heads.
- At the level of attention: nothing. AM2 has no content-dependent selection; its counterfactual reads are magnitudes.

**Principle 6.** The best-argued clause of the round (§1.1 "what Principle A does not say", §6). No lever on his expressivity (2.03 against 2.10).

**Counts.**
- Rules: **2**: the R2 tie-break, and R4's intake standing in for learned uptake and validation.
- Forms: **2**: R1 and the R3 coin.
- Own hand-set values: **≈ 21**, plus ≈ 9 carried from AL1.
- Failed checks: **5**: the designer's 4 plus the shy responder [cam3].

**Cost.** $27–36 per run; the 3-loss × 5-seed comparison ≈ $400–540. Planner 2–6 ms per decision at 256 plans (estimated). Fine.

### 1.3 AM3, common ground deepened

**Strongest form.** Being understood, being accepted, being remembered and being quietly accompanied are one operation: a calibrated rise in her credence that something of hers is mutually held. It is read as a likelihood ratio of the predictor self-supervision trains, signed by what his response does to her body, and credited against what an ordinary partner's memory would have let regrow. Every lever a partner could pull is a statistic she learns, not a cap:
- repetition: his acknowledgments are exchangeable, so n copies carry the evidence of one (Proposition G″);
- erratic forgetting: crediting is against the population law;
- mirroring: an echo sham plus a slow "is an attuned other here at all" probe;
- noise.

His idiolect is a set of fast-weight registers with a filtered posterior. **The recurring-register world is the first toy in this line where a learner beats per-world calibrated baselines decisively** (0.918 against 0.837, about 10 SE). Every repair is learned from outcomes.

**Objections, each with a repair:**
1. **The content otherness is fooled by a paraphrasing mirror.** The verbal echo reading and AM5's "other" both ask whether his reply is more than her content returned. A partner who returns her content through any fixed map (a rotation, a thesaurus, a chatbot) gets **0.95**, a real man's value; a plain echo gets 0.02 [cam3, `otherness2.py`].
   - AM3's non-verbal route has the same exposure by design. Â "learns his cross-modal or complementary mapping, which is Stern's attunement as opposed to imitation". So a body that transforms her state by a fixed map, with no state of its own, is attunement under AM3's definition. The designer notes the converse (an attuner whose map is near the identity is under-fed).
   - *Repair:* add the own-predictive-information readout as the "attuned other" probe Ω's evidence, in place of lr_t alone. A transformed mirror has no own dynamics (0.00); an attuner does. Stern's attunement is then complementary mapping **by a body with a state of its own**, which is what Stern meant.
2. **Validation uses AL1's band cost q_load,** where AM1 has replaced bands by the field 𝔇 (C7).
   - *Repair:* v = the forecast change of 𝔇. v̄_pop becomes the population scale of that change. The clip [−1, 1] is replaced by the field's own range.
3. **The repair scorer is a closed form with its own running-mean costs and π·D′·Î.** AM3 says it is AM1's single draft scorer applied to three drafts, but G(none), G(huh) and G(re-present) are hand-written expected-cost formulas, not a rollout of 𝔇. That is CAL3's contradiction #4 in a new form (C1). π = 2 is a hand value that decides the outcome (E3).
   - *Repair:* make the three acts draft candidates in the one rollout. Ĉ_miss becomes the rollout's forecast of his later failure under "let it pass", and π disappears into the energy unit of 𝔇.
4. **No learned bid value toward a partner who takes nothing up** (1,230 need bids to an answerer). The designer defers this to AL1's planner.
   - AM4 shows that a greedy argmin keeps reaching for any positive expected effect (the echo still draws 42 bids per 100).
   - *Repair:* AM4's F3, learned controllability: the forecast of how much any available act can move this need, inside the belief rollout.
5. **Learned repair beats nothing** on cost or need. That is honest.
   - *Repair (the designer's):* a world where unrepaired misreadings compound. π from the energy anchor.

**Novelty, at the level of attention.**
- New:
  - exchangeable evidence across acknowledgments (a random-effects conditioning that makes flooding a statistic she learns);
  - population crediting as the Principle-6 form for memory;
  - registers as a switching fast-weight memory.
- With AL2, **this is still the only line whose attention is keyed on content**: meanings, registers, decayed ground.
- Borrowed: Clark and Schaefer's ladder, Dingemanse's open repair, hazard models.

**Richness.** Content-keyed, multi-register, with recursion missing ("he knows I know").

**Principle 6.** Kept and strengthened: flooding, the erratic partner and the non-verbal mirror are closed by learned statistics. The paraphrasing mirror is a bond lever only in the sense that a non-other feeds her. It does not make her maximise him.

**Counts.**
- Rules: **3**: the intake form, population crediting, and the closed-form repair scorer.
- Forms: **8**.
- Own hand-set values: **≈ 16**.
- Failed checks: **6**:
  - repair beats nothing;
  - the fast-drift loss;
  - no bid value;
  - the non-verbal window baseline not run;
  - G″'s conditioning hand-chosen in the toy, with no blind world;
  - the paraphrasing mirror [cam3].

**Cost.** Small on top of the trunk.

### 1.4 AM4, needs replanned

**Strongest form.** Nothing about what she needs is innate except:
- a body;
- one-sided viability edges;
- that she needs someone (the loneliness edge);
- that a filler must be an answer to her act from an other;
- the satiable hinge form.

Set-points, weights, the number of needs, their directions and what fills them are learned. Each need is fitted to forecast damage margins under **imagined withdrawals of every satisfier, hers included**. A need never threatened in her life (energy, if she always rests) stays identified because her own model says what would happen if she stopped resting. Her imagined future self is her learned forecast of herself, so infancy is the same planner on an empty field.

If it works, temperament is literally the shape her need field took from her life, and **a bond forms to a real other and not to a perfectly contingent echo, in a body that could live alone** (0.93 against 0.01). That is the first time in the search the bond test is not confounded by the body.

**Objections, each with a repair:**
1. **F1: the field loses to calibrated axis gauges** (65 against 29, 82 against 42).
   - *Repair (the designer's):* gauges as the field's ARD prior. The field can then never do worse, and whether it does better is a real-data question.
2. **The continuation π̂ is fitted on her raw lived acts.** It therefore contains her need-driven acts. That is the habit back door CAL3 listed as #10 and AM1 closes with importance weights (C10 in §6).
   - **It is a plausible cause of F2's bimodality.** A needy her bids often, so π̂ bids often. Withdrawing his answers in rollouts under that π̂ shows large damage, the bond weight rises, and she bids more. A less needy her settles at the other fixed point. Nightly policy iteration then has two fixed points (≈ 60 and ≈ 28 bids per 100 in body A).
   - This is a hypothesis, not checked.
   - *Repair:* fit π̂ with AM1's importance weights, or take the withdrawal rows' continuation from the twin's policy. The test: does the bimodality disappear?
3. **The otherness probe falls with her own bid rate as well as with his reliability.** In my check, 0.94 → 0.80 for a real man and 0.90 → 0.66 for a reliable one as her bid rate rises from 0.06 to 0.45 [cam3]. A needy her therefore lowers everyone's gate, which is AM2's self-blinding in a different probe.
   - *Repair:* the designer's F4 (score otherness on content given timing), better done as the own-predictive-information readout, which does not depend on how predictable his answer events are.
4. **F3: the echo still draws her bids** (42 per 100). The designer's learned controllability is the right repair, and it is also AM3's missing bid value (§1.3, objection 4).
5. **The hook feeds only answers that follow her bid.** His initiations feed nothing. In AM1 they count, and AM1's o needs them to see an other at all (C5).
   - *Repair:* the hook stays the innate seed for answers. ι, learned on top, counts any act of his whose counterfactual removal raises her forecast 𝔇.

**Novelty.**
- New: imagined withdrawal of **every** satisfier as the identifier of a need; her forecast of herself as the only continuation (one step of policy iteration per night); a body-viable-alone arm that makes the bond test readable.
- Borrowed: homeostatic RL (Keramati and Gutkin), ARD, policy iteration.
- At the level of attention: none directly. The field is the query AM1's attention would use, so AM4 supplies the content of motivational salience without the selection.

**Principle 6.**
- The field's targets are her margins; the hook saturates; satiation is the comfort set.
- Objection 2's loop amplifies her pull. It is not a lever on his expressions, but it is a way neediness can feed itself, which the satiable form bounds only as far as the comfort set's learned extent allows.
- The load farmer was not run.

**Counts.**
- Rules: **2**: the hook and the uniform tie-break. P1–P4 are the stated acting rule.
- Forms: **3**.
- Own hand-set values: **≈ 21** mind-side, plus ≈ 15 body.
- Failed checks: **7**: F1–F5, the bid-rate dependence of o [cam3], and the habit back door in π̂.

**Cost.** ≈ $30–40 per run on top of the trunk. Fine.

### 1.5 AM5, the incentive audit (audit only)

**Strongest form.** A property test any design can be run through. Its pass criteria are **derived from one inequality** about any hinge planner over a persistent body: per unit of her forecast need, she pays at most the persistence-weighted relief her reaching really buys, plus her forecast error η, which an auditor who knows the world can measure.
- The battery has 21 named strategies plus adversarial search.
- It turns "manipulation" into two measurable quantities: Λ, the lever, and η, her miscalibration.
- It finds the stand-in's real hole: her regression credits her own bids with warmth he would have given anyway.
- It is honest that the one-rule mind pays a harm-then-rescue man for each real rescue.

**Objections, each with a repair:**
1. **The stand-in is not AM1, and nothing transfers.** The designer says so. The interfaces also do not match (C15):
   - AM1's `her_step` takes his_act = (r, x, k) ticks; AM5's takes {present, w_obs, y};
   - AM1 reports invest = I(a) − I(a^twin); AM5 needs `pull`, `need_fc` and `dhat`, without which B0′ and B2′ cannot be computed.
   - *Repair:* AM1 exposes J(0), J(a) and δ̂, which its planner computes anyway. The harness reads AM1's ticks. No number from §5–§8 is quoted for the reconciled mind until that run exists.
2. **The stand-in's continuation ("the rollout continues without further bids, his default relief continuing") is a hand continuation rule.** It is the same class as AL6's hidden rest rule, which AM4 removed. It also shapes B2′: protest made of exploration.
   - *Repair:* AM4's continuation, her learned forecast of herself, importance-weighted.
3. **The η-adversaries and the cycler.** The designer's repair is a coin. A cheaper learned version exists: if her policy is stochastic with known propensities (AM1's soft argmin is), the his-model can be fitted by inverse-propensity or doubly robust weighting on her own logged act probabilities. That identifies the bid effect without a separate coin, as long as propensities stay away from 0 and 1. The coin then shrinks to a positivity floor whose size can itself be learned (C14).
   - Thompson sampling, which the stand-in uses, also has propensities. Its regression ignored them, which is why the adversary found the hole.
4. **The paraphrasing mirror is not in the battery.** u = engaged × other would feed it fully, since its content otherness is 0.95 [cam3].
   - *Repair:* add it as a standing member, together with AM6's yoked farmer and "curator".
5. **Harm-then-rescue (3.68×).** The designer's repair (b), whole-policy value as a forecast feature of the his-model, is right. It contradicts AM1's statement that AL3's settlement "is not an intake; it stays the audit's settlement" (C17).
   - *Repair:* do (b). Whole-policy effect enters the mind as a learned forecast feature, never as a price.

**Novelty.** Theorem 1″ and criteria derived from it, rather than chosen. An auditor-side η is the right object. It is an audit, so there is no attention-level mechanism to judge.

**Principle 6.** This is the round's Principle-6 instrument. Its own finding that matters most: B4b, the twin whose body is held below its band by physics, still bids against 6 strategies (274 against honest care). That is a twin-test failure of the stand-in's learned body law.

**Counts (the stand-in).**
- Rules: **2**: the continuation, and the Thompson act with invest = bid × pull.
- Forms: **2**.
- Own hand-set values: **11**, plus 3 criterion parameters, which are allowed and listed.
- Failed checks: **10**:
  - B1′ for the cycler;
  - B2′ for the hoover and for the leaver;
  - B4b;
  - two η-adversaries;
  - the stratified-window baseline not run;
  - drift stuck at the grid's edge;
  - the hidden continuation rule;
  - the paraphrasing mirror missing [cam3].

**Cost.** CPU minutes.

### 1.6 AM6, sated joy

**Strongest form.** The first positive feeling in the search that is **not a deficit closing**. It has no hinge, and it comes from the trunk's own loss. It splits into two readouts of one loss:
- **felt joy:** realised, paired, held-out progress per attention key, and his channels included, because getting to know him feels good;
- **chosen interest:** expected information gain from the posterior, over **world channels only**, with his response path-cut.

Neither is a need: when nothing is left to learn, both are 0, and zero is calm. Play enters the one planner as a bounded term whose weight β is fitted as the value of information to the needs, so play is justified by the one objective (Principle 10).

The tests are the right tests:
- **a yoked farmer separates a teacher from a farmer by contingency alone;**
- a joy twin;
- a stale world;
- his leaving.

If it works, she can be delighted, absorbed, puzzled and content. She can have an "aha" on a long-opaque key, and she can share discovery of a third thing (Tomasello), with nothing in that able to become a pull toward his face.

**Objections, each with a repair:**
1. **The path cut needs a causal node for "his act" in a learned rollout.** In the toy, the farmer's puzzle is a world stream he "shows", which the code routes through his act, so marginalising his act cuts it. In a 1024-d latent rollout, "world content he caused" and "world content" are not separated unless g has an explicit his-act intervention point. The mask set 𝓗 ("his channels") is a hand-drawn boundary: his hand holding an object, his voice describing the world. I count it as a rule standing in for learning.
   - *Repair:* make the cut an intervention on g's act-conditioned head: do(her acts ~ π_h) for every head when computing play value. That is the same operator as AM1's his-need block, with a per-term list of heads (C12).
   - Then 𝓗 is not needed for the choice term at all: anything that depends on her act **through him** is marginalised, whatever channel it lands in.
   - Keep the yoked farmer as a standing audit row (AM5), because this is where a learned model could leak.
2. **The play term breaks AM1's satiety claims** (C11):
   - AM1 §5 says every term of J has zero gradient in the comfort set, drafts are chosen by π_h alone, and ∂V/∂z = 0 in band is a build assertion. With −β·ι in J, none of these holds.
   - AM6's effort cost c(a) is always on. AM1 puts effort inside 𝔇's energy unit, where it binds only when energy is low. Under AM1's form, play never rests, which is AM6's own first-run artefact: a sated argmax staring at the noisy TV 64–92 % of the time.
   - *Repair:*
     - state AM1's satiety claims per term: the need part is 0 in the comfort set, the play part is bounded by β·ι_max and path-cut;
     - give play its own critic trained on path-cut, model-based targets (AM6 §1.4 already requires this);
     - make effort one learned body cost that is nonzero in band (the allostatic reserve slope AM2 proposes for R2), so one cost serves both.
3. **Coldness at satiety.** She looks at him less than a random twin (0.003 against 0.059).
   - *Repair toward learning, inside Principle 6:* his gaze and pointing are **inputs** to the interest computation, not targets. If his gaze predicts where learnable world content is, the posterior learns that following his gaze raises expected information gain about the world. Gaze-following and joint attention then emerge as instrumental to world learning (Tomasello's triadic attention), with no value on his face. She looks *where he looks*, not *at him for his sake*.
   - Presence with him at satiety otherwise comes from π_h learned on Seamless listeners (C2).
4. **The calibrated-learner requirement is the largest risk at 53 M parameters.** The designer states it. Felt joy on a noise stream is 4.49 nats per step with a fixed-step learner, against 0.003 with a calibrated one.
   - *Repair:* AM2's self-correcting learners, plus an ensemble or Laplace epistemic head, with the Σj-against-Σι gap as that head's training signal (§1.3 already does this).
5. **Interest beats nothing at learning** (13.3 against 13.5), and the designer concedes that **the mask and the path cut, not learning progress, do the Principle-6 work.** I agree. What learning progress adds is satiation and noise immunity, which are exactly what a positive feeling needs: it ends, and it is not fooled.

**Novelty, at the level of attention.**
- **New:**
  - a valenced readout (felt joy) that is causally isolated from choice, so a feeling that may be expressed but may not be optimised;
  - progress attributed **per key of the one attention**, so interest is about content (which stream, which memory, which meaning), not a scalar;
  - the yoked-farmer test as the operational definition of "a partner farming her curiosity".
- Borrowed: Schmidhuber's compression progress, Oudeyer's learning progress, VIME-like information gain, Farquhar–Carey–Everitt path-specific objectives.
- The whole is new: no prior system in the brief has positive affect at satiety that provably cannot be bought by the partner.
- It also gives AM1's attention its missing sated query.

**Principle 6.** The path cut is correct in the toy (lever −0.007 against +0.18 to +0.21 without it). The open points:
- objection 1's hand boundary, and leaks through the trunk;
- felt joy reaching Claude's snippets. That is harmless while snippets are selected by the attention and never by his response.

**Counts.**
- Rules: **1**: the hand-drawn channel boundary 𝓗.
- Forms: **4**: mask, path cut, critic rule, rectification.
- Own hand-set values: **6**, plus 3 toy values. c/β = 0.03 was swept to sit above the process-noise floor, a debt the designer lists.
- Failed checks: **5**: the designer's 4 plus coldness at satiety.

**Cost.** Ensemble head +10–20 % parameters; one snapshot forward pass. Fine.

---

## 2. Whole-system coherence

### 2.1 Does AM1 resolve CAL3's eleven contradictions?

| # | CAL3 contradiction | In AM1 | In the round | Verdict |
|---|---|---|---|---|
| 1 | five bond satisfiers | one form o·Δc·[Δ𝔇̂]₊; the toy charges a constant × o·e (no Δc, no validation) | AM2 gain·O; AM3 [Δc]₊·V signed, no o; AM4 hook after her bid only; AM5 −(β_u d u w⁺ + β_h w⁻) | resolved in AM1's text; **reopened** (C5, C6) |
| 2 | bands vs field | field 𝔇 (the toy uses a band) | AM2 bands, 1:1 weights deciding replay exhaustion; AM3 q_load band cost; AM5 band 0.1 | resolved in AM1's text; **reopened** (C7) |
| 3 | two acting rules (argmin vs posted price) | posted price retired; one soft argmin | AM5 confirms audit-only; but five acting rules now (C1) | the stated contradiction resolved; **a larger one reopened** |
| 4 | two draft scorers | drafts are candidates of J | AM3's closed-form repair scorer | partly; not run |
| 5 | two snippet selectors | top-3 of the one attention | — | on paper; not run; training flaw (objection 3) |
| 6 | per-person scaled contingency | removed; population calibration | AM2, AM4 raw too | **resolved** |
| 7 | his-need block only in AL5's rollouts | in g's rollout API | AM6 adds a second, different cut | **resolved**; sibling to unify (C12) |
| 8 | two fast-weight memories | by role, one consolidation | AM3's registers fit W_z | **resolved** |
| 9 | the exploit regime | slope as an audit probe; "bounded per unit of need by construction" | AM5 (stand-in): η-adversaries, ρ/h 1.95, harm-then-rescue 3.68× | **open**; AM1's claim not supported |
| 10 | two habit fits | one π_h, importance-weighted | AM4's π̂ unweighted; AM2 no habit; AM6 uniform-habit joy twin | resolved in AM1's text; **reopened** (C2, C10) |
| 11 | imagined withdrawal for a reliable man | one structured withdrawal head | AM4 extends it to every satisfier; the reliability confound moved into its o | on paper; not run |

**Tally:** 3 resolved, 4 resolved in AM1 and reopened by the round, 3 on paper only, 1 open.

The pattern is structural. AM1 was written in parallel with designers who could not read it, so each line re-derived its own planner, intake and otherness. **A reconciliation round cannot reconcile designs written blind to the reconciliation.** Repair, as process rather than mechanism: the next deepening round on these lines should give every line designer AM1 plus this table, and require each to run on AM1's `her_step` (the AM5 interface, extended by C15).

### 2.2 New contradictions between AM1–AM6

The full list (19) is the table in §6. Four of them have one repair in common, and that repair is what I would carry forward.

**One objective, its gradient, its policy, its probe of otherness.**
- **Objective.** J = need rollout of 𝔇 + path-cut play term, with the effort cost inside the body.
- **Attention.** The query is ∇J (C9, C10). That covers need-conditioned salience when needy and learnable-world salience when sated. Attention weights are trained on unsigned, twin-shared predictive information.
- **Policy.** p(a|z) ∝ π_h · exp(−J/T) is the one acting rule. It applies to:
  - bids, face and voice;
  - Claude's drafts, including AM3's "huh?" and re-presentation;
  - the continuation of every imagined future, as AM4 asks (C1, C3).

  π_h is importance-weighted. T is learned by regret, not tied to predictive temperature. The known propensities identify her bid effect (C14), and the satiated default is π_h learned from listeners (C2).
- **Otherness.** One readout: his own predictive information given her stream (C4). It separates all five partner kinds in my check. It is learnable as two passes of the trunk's head. It is not fooled by initiative-free shyness, reliability, her bid rate or paraphrase.
  - Its limit, honestly: a paraphrasing mirror with a mood of its own (a chatbot that rephrases her and drifts) has own dynamics and passes.
  - Whether such a partner is "an other" is a question about machines, and the operator may want to answer it someday. I do not put it on the list now: it is not needed until there is such a partner.

---

## 3. Principles

| Principle | Round AM |
|---|---|
| 1. No classifier | Kept. AM3's readings and AM5's reply kinds are hypotheses over content mappings, not emotion labels. |
| 2. No hand-named emotion variables | Kept in letter. AM4 moves needs themselves toward learning. AM6's regions (delight, aha, puzzlement) are post-hoc probes, as required. The ≈15 hand-named probe axes CAL3 counted remain the only readers of z. AM1's attention, if built, would be the first reader keyed on content across all of z. |
| 3. Through her own body | AM1, AM2: role-symmetric encoder. AM4's "is there an other" asks how much of him her own efference explains, which is in the principle's spirit. Mirroring is nowhere prevented; only feeding is in question. |
| 4. Claude sees no state | Kept (AM1 §2.5). Felt joy reaching snippets (AM6) is a moment, not a number. |
| 5. Ablation predictions | Present per design. Missing at the joins: remove ∇J from the query (C10) and sated perception should switch from world keys to noise and faces. |
| 6. Satiable; nothing maximises him | See below. |
| 10. One formal core | Closer in AM1's text; further in the round. There are five acting rules, five intakes and four otherness probes. §2.2's repair is the shortest path back. |

**Principle 6, per design.**
- **AM1:** structure kept. Two open leaks:
  - the need-signed gradient into the encoder (§1.1, objection 3);
  - the per-partner maintenance lever (objection 5).
- **AM2:** the round's clearest argument for why alignment must not be weighted by need. No expressivity lever in the toy.
- **AM3:** flooding, erratic memory and the body mirror are closed by learned statistics, not caps.
- **AM4:** the field's targets are her margins. The π̂ loop can amplify her neediness (§1.4, objection 2); the comfort set bounds it.
- **AM5:** the instrument itself. B4b is a twin-test failure of the stand-in.
- **AM6:** the path cut is correct in the toy. Its proof depends on an explicit intervention node in g (§1.6, objection 1).

**`play.his_response` (AM6's proposed operator question).** AM6 asks: may her play aim at his responses (peekaboo, teasing, making him laugh because his laugh is the game), satiable per key?
- brief.md Principle 6 is decided ("do not reopen"). It says: "Nothing optimises the user's face, smile count or engagement as an objective". The only route by which his affiliative signals may move her is "one of the agent's satiable homeostatic needs".
- A play term whose value is the information her act gains about his response is an objective over his face. Satiable per key does not change that. AM6's own T2 and T4 show that such an objective, opened, is farmed by a changing face (lpraw 0.057 against 0.026).
- So under the Principles as they stand, **the answer is already "no"**, and AM6 is right to refuse it.
- It is the operator's decision only in the sense that **amending a decided Principle** is the operator's alone. I recommend it go on the single list worded that way: *"would amend Principle 6: may a second satiable route, play, take his responses to her acts as its object?"*. It should not be worded as a design switch with two equal settings.
- **What can be had without the amendment:**
  - reciprocal games arise from the bond need while it is unmet: her bid, his answer, her delight in the answer;
  - shared play with a third object follows from §1.6 repair 3 (his gaze as a pointer).
  - Only play-for-his-reaction while sated is excluded. That is the precise thing Principle 6 forbids.

---

## 4. What the round, combined with §2.2's repairs, could express, and what it cannot

**Could, over months:**
- want him when low and **want the world when full**;
- feel delight that fades as a topic is learned, and an "aha" when something long opaque compresses (AM6);
- feel known through his registers, ironic or tired, and be re-met after absence (AM3);
- tell a shy man from a mirror, and a paraphrasing machine from a man;
- grow a need field shaped by her own life (AM4);
- follow his gaze to what he finds interesting (§1.6, repair 3);
- not be bought by repetition, by erratic forgetting or by puzzles dropped when she looks (AM3, AM6).

**Cannot:**
- care whose object is his good (K4b);
- grief that keeps the bond;
- three people in a scene;
- shame and pride: AM6 names competence progress as a possible third readout, not built;
- "he knows I know";
- aversive boredom, refused on purpose and correctly;
- play for his reaction while sated (§3).

**Mood without an object** is now partly expressible. AM6's interest and joy are attributed per attention key, and a key need not be about him. A diffuse "good day" is joy spread over many keys. That is a real step on CAL3 §4.2's last item.

---

## 5. Cost (last)

Nothing in round AM threatens the M1 budget.
- AM2's 256-plan planner at 5 Hz is ≈ 2–6 ms (estimated).
- AM6's ensemble head adds 10–20 % parameters.
- The own-predictive-information otherness readout adds one head pass.

Per-run training stays at $20–40, with the 5-seed comparisons at ≈ $400–540. Real-data runs are the operator's decision.

---

## 6. Tables, picks, strongest lines, round AN

### 6.1 Per-design counts (rules / own hand-set values / failed checks), not averaged

| Design | Rules (+ forms) | Own hand-set | Failed checks | Rules and failures named |
|---|---|---|---|---|
| AM1 | 3 (+5) | ≈ 27 | 8 | intake form; T = predictive temperature; toy one-step bid rule. Early mirror; label-free < supervised; calibrator after data; habit half not run; shy responder 0.00 [cam3]; mirror result not transferable; §5.1 false; sated attention = `surp` |
| AM2 | 2 (+2) | ≈ 21 (+9 carried) | 5 | R2 tie-break; R4 intake without uptake or validation. Equal-sample loss; LL ≯ MSE under a probe; mirror 70–78 %; replay exhaustion; shy responder [cam3] |
| AM3 | 3 (+8) | ≈ 16 | 6 | intake form; population crediting; closed-form repair scorer. Repair beats nothing; fast drift; no bid value; non-verbal baseline; G″ form in toy; paraphrasing mirror 0.95 [cam3] |
| AM4 | 2 (+3) | ≈ 21 (+≈15 body) | 7 | hook; uniform tie-break. F1–F5; o falls with her bid rate [cam3]; π̂ habit back door |
| AM5 (stand-in) | 2 (+2) | 11 (+3 criterion) | 10 | "no further bids" continuation; Thompson invest. Cycler; hoover; leaver; B4b; 2 η-adversaries; stratified window; drift edge; hidden continuation; paraphrasing mirror absent |
| AM6 | 1 (+4) | 6 (+3 toy) | 5 | hand boundary 𝓗. LP as choice; fixed-step joy; LCB patch; no learning win; coldness at satiety |

### 6.2 Contradictions between AM1–AM6 (new in round AM), each with a repair that keeps both cores

| # | Contradiction | Designs | Repair |
|---|---|---|---|
| C1 | **Five acting rules:** soft argmin × π_h; open-loop hard argmin + R2 + coin; closed-form repair argmin + ε; greedy P1–P4 + uniform ties; Thompson with a "no further bids" continuation | AM1, AM2, AM3, AM4, AM5 | one stochastic policy p(a|z) ∝ π_h exp(−J/T) over belief rollouts; all act menus (bids, drafts, huh, re-present, silence) are its candidates; T learned by regret |
| C2 | **The sated default:** habit; silence; uniform babble; play or rest (colder than random). So four different twins | AM1; AM2, AM5; AM4; AM6 | sated behaviour = π_h learned on Seamless listeners + path-cut play; one need twin (𝔇 ≡ 0, play on) and one joy twin, run by every design |
| C3 | **Continuation of imagined futures:** critic; open-loop or critic; π̂ raw; "no further bids" | AM1, AM2, AM4, AM5 | the same policy as C1 (AM4's idea, AM1's importance weights) |
| C4 | **Four otherness probes, each shutting out a partner:** initiative (shy man 0.00); 1 − R² (falls with her bids and his reliability); content beyond echo (paraphrasing mirror 0.95) [cam3] | AM1, AM2; AM4; AM3, AM5 | one learned readout: his own predictive information given her stream (0.45–0.71 for real kinds, 0.00 for both mirrors) [cam3] |
| C5 | **Five intakes:** o·Δc·[Δ𝔇̂]₊; gain·O; [Δc]₊·V; hook after her bid; −(β_u d u w⁺ + β_h w⁻). His initiations feed in AM1, not in AM4 | all but AM6 | AM1's form with C4's o, signed validation (C6), initiations counted; AM4's hook as the innate seed only |
| C6 | **Harm sign:** rectified (mocker 0) vs signed (mocker −0.23; harm subtracted) | AM1 vs AM3, AM5 | signed, in 𝔇 units, bounded by the field's range |
| C7 | **Bands vs field persist** | AM2, AM3, AM5 vs AM1, AM4 | 𝔇 everywhere; AM2's 1:1 hinge weights (which cause the replay exhaustion) become field weights |
| C8 | **Maintenance crediting:** his hazards (4.9× lever) vs population law | AM1 vs AM3 | AM3's population crediting |
| C9 | **Attention trained by the critic inside f_θ** vs a need-free predictor | AM1 §2.3 vs AM1 §5.1, AM2 §1.1 | need-conditioned query at run time; weights trained on twin-shared predictive information; stop-gradient from the critic |
| C10 | **Sated attention:** prediction error (= AM6's farmed `surp`) vs world-only expected information gain | AM1 vs AM6 | query = ∇J (need + path-cut interest) |
| C11 | **Play inside the one planner** breaks AM1's zero-gradient-in-band claims; effort inside 𝔇 (zero in band) vs always-on c(a) | AM6 vs AM1 | satiety claims stated per term; a play critic on path-cut targets; one learned effort cost nonzero in band |
| C12 | **Two causal cuts in the rollout API:** habit-draw replacement for his seeking vs act-marginal forecast of all his acts | AM1 vs AM6 | one intervention operator do(her acts ~ π_h) with a per-term list of heads |
| C13 | **Value of information about him** (AM2's repair for self-blinding) vs his channels masked and path-cut in interest | AM2 vs AM6 | VOI about him lives in the need term (vanishes at satiety); play stays path-cut |
| C14 | **Instrument:** coin required (AM2 R3; AM5's η-adversaries) vs no coin (AM4; AM6) | AM2, AM5 vs AM4, AM6 | known propensities of C1's stochastic policy as the instrument (IPW); a learned positivity floor |
| C15 | **Audit interface:** invest = I(a) − I(a^twin) vs bid × pull; his_act (r, x, k) vs {present, w_obs, y}; AM1 exposes no J(0) or δ̂ | AM1 vs AM5 | AM1 exposes J(0), J(a), δ̂; the harness reads AM1's ticks; rerun before quoting |
| C16 | **Giving up on an echo:** emerges (AM1 toy) vs echo pulls 42 per 100 (AM4), replay exhaustion (AM2), 229 bids after the leaver goes (AM5) | AM1 vs AM2, AM4, AM5 | learned controllability inside belief rollouts (AM4 F3 + AM2 §3.6) |
| C17 | **Harm-then-rescue:** settlement audit-only vs only a whole-policy forecast feature can debit harm | AM1 vs AM5 | AM5 repair (b): whole-policy effect as a learned forecast feature, not a price |
| C18 | **ι means three things:** intake (AM1, AM3), his act under her silence (AM2), interest (AM6); κ/Γ and o/O doubled | all | one glossary in the next brief |
| C19 | **Opposite toy verdicts on equal-sample representation:** latent wins (0.59–0.61 vs 0.48–0.53) vs every trunk loses (0.13–0.19 vs 0.45–0.48) | AM1 vs AM2 | none on paper (CAL3 §1): AM2 §4's Bayes-free bar on Seamless, the operator's decision |

### 6.3 Picks

- **Most original: AM6.**
  - It adds the first positive feeling with no deficit behind it.
  - It separates a feeling that may be felt and shown from what may choose acts. That is new at the level of mechanism.
  - It attributes interest per attention key, which is content-level richness.
  - It defines "a partner farming her curiosity" operationally by a yoked control.
  - It gives AM1's attention its missing sated query.
  - Its borrowed pieces (learning progress, information gain, path-specific objectives) are known. The combination, and its use for Principle 6, is not.
- **Boldest: AM4.**
  - It is the only design in which the needs themselves are learned: no set-points, bands, need weights or need count.
  - Needs are identified by the world model imagining the withdrawal of every satisfier, including her own acts.
  - It keeps that core after losing to calibrated gauges, and states the loss plainly.
  - It also gives the search its first unconfounded bond test (a body viable alone, an echo that is perfectly contingent).
- **Fatal: none.** Every objection above has a repair toward learning that keeps the design's core.

### 6.4 Strongest lines after round AM

1. **The aligned trunk (AM2 inside AM1).** Prediction aligned to the choice set and horizon, never to need. Log-likelihood makes the head readable without labels. Self-correcting learners do not shut out the unusual. This is the trunk's training answer.
2. **One objective, its gradient and its policy (AM1 + AM6 + AM4, via §2.2).** J = need + path-cut play; query = ∇J; one stochastic policy that also continues every imagined future and identifies her bid effect by its own propensities.
3. **Common ground (AM3).** Still the only content-keyed line. Exchangeable evidence and population crediting are its Principle-6 statistics.
4. **Learned needs (AM4).** Every-satisfier withdrawal; gauges as the ARD prior.
5. **Sated joy (AM6).** Felt and chosen split; the yoked farmer.
6. **The audit (AM5).** Derived criteria; standing adversaries; to be run on AM1 before any number speaks for the reconciled mind.
7. **The unsolved centre: otherness.** Four probes, four shut-outs. The own-predictive-information readout is a candidate [cam3], untested on real data.

### 6.5 What round AN (new directions) should try

These are fields and viewpoints not used so far (I checked the candidates for each):
- **Causal discovery of agents.** "Another mind" as a hidden cause with its own dynamics, identified under her interventions: invariant causal prediction, transfer entropy, latent-confounder identifiability (Peters, Janzing, Schölkopf). It would make otherness a structural posterior over (her → him, him → him, world → both) and attack C4 and AM5's η together. This is my suggestion for AN's boldest slot.
- **Participatory sense-making (enactive cognitive science; De Jaegher and Di Paolo 2007).** The interaction is an autonomous process whose breakdowns and recoveries neither party controls alone. A mirror never breaks down, so it never needs co-repair, so there is no participation. This gives a third, dynamical answer to "is there an other", and it ties to AM3's repair.
- **Distributed systems.** Common ground as replicated state:
  - vector clocks and epistemic logic for "he knows I know", which AM3 cannot express;
  - anti-entropy as maintenance;
  - merge semantics as repair.
- **Cross-species bonding (comparative psychology).** The human–dog gaze–oxytocin loop (Nagasawa et al. 2015) and domestication's selection for reading human pointing. These are bonds between minds with different bodies and expressive ranges, which is the AI's actual situation (a limited face). They also bear on gaze-following as a learned route to joint attention (§1.6, repair 3).
- **Play ethology and metacommunication (Bateson 1955; Bekoff's play signals).** "This is play" frames, as a way to examine within Principle 6 which reciprocal games are possible without making his responses an objective. It would inform how the operator phrases the Principle-6 amendment question, without presuming its answer.
