# Critique of the measurement spec "does conversation history beyond the last utterance predict a listener's response?" (version 1, draft)

I am an independent critic and did not write the spec. Read in full:
- the spec: measurements/history-bottleneck.md;
- the standard: critique-face-foretells-words.md, critique-partner-specificity-source.md, critique-2-partner-specificity-source.md, and partner-specificity-source.md version 3 (its face unit, its 6 channel groups and its train cross-fit);
- why it exists: candidates/concern-attention.md (including the recorded answer and L16–L20), critique-concern-attention-novelty.md (§0 findings and "What, if anything, is new"), critique-concern-attention-failures.md (findings 12 and 16);
- the core's readers: foundations/design-cayley-ledger.md §2.1 and §2.8; design-cayley-ledger.r7.md (every "Λ" line and every "population word reader" line);
- data and rules: DECISIONS.md D95, D117, D118, D124, D126, D127, D129, D134, D135; notes/mac-m3-measured-dyad-facts.md (with its correction); research/seamless-interaction.md (splits, durations, prompt hashes, session order); research/harness/HARNESS.md (splits_v2 counts); research/build/spec.md row A13; research/machine.md; mechanism/constraints.md (K5, open item 3); foundations/known-failures.md row 5; ng-2023-lm-listener.md; questions.md Q15.

Numbers marked (est.) are my estimates from the stated rates, not measurements. The Mac can replace each one with an outcome-blind count on the train side in minutes.

## Summary

**Verdict: ready after the listed fixes. It is not ready as written.** The question is the right one: L19 asks for exactly this measurement before any history mechanism is designed. The structure is also right: nested readers on one unit set, controls for phase, tempo and style, sealed predictions with inconclusive zones, and an outcome table. None of the fixes changes the question. A spot-check of the revision against the checklist in §7 is enough; a second full critique is not needed. But the counts of Fix 1 must be made on the Mac before sealing, because they set the deciding sample and the minimal effect.

As written, the most likely result is **a spurious pass or an undecidable result**, for four reasons:

1. **Overlapping baselines produce a history gain mechanically (decisive; Finding 3).**
   - Each target is the listener's response minus her face in the 5 s before the utterance began.
   - Segments are about 3.4 s long, so that baseline is mostly her response window to the speaker's previous one or two segments.
   - A reader that sees those segments can predict the baseline, and therefore part of the target, with no conversational memory involved. The gain is of the order of R0's own R² times the overlap, about 0.0005–0.0009 (est.). That is at or above every threshold in §5.
   - The artefact lives in this conversation's content and in the most recent utterances. So it passes H1, passes H2 (C1 and C3 lack it), and can pass H3 (attention isolates the previous segment better than a 30-s trace). It can therefore reach the row "a content-history mechanism has a measured bottleneck" by construction.
2. **R0 is not the build core (serious; Findings 1, 2).**
   - The core's gate reads Λ on *both* his last utterance and the agent's own last utterance (rule 12).
   - q̂ reads his last two turns. L_d reads the time since turn events. The hurt latch carries word-driven V for 10 min.
   - R0 is his last segment only. So the history readers get credit for things the core already reads, above all **the listener's own words**.
   - Those words predict the listener's own state ("haha, that's so true" before she falls silent). That is self-consistency, not a reading of his words. The spec does not separate speaker history from listener history.
3. **The test side cannot decide H1–H3, and P0 is uninformative there (decisive; Findings 9, 14).**
   - The silent-listener rule leaves about 4,500–10,500 test units (est.), and 1,700–4,000 naturalistic ones.
   - The SE of a ΔR² near 0.0005 is then about 0.0007–0.0011 on the whole test side and 0.0011–0.0019 on the naturalistic stratum (est.).
   - So "upper bound < 0.0005" is unreachable on test, and a pass needs a true gain of about 0.002–0.005, which is at or above R0's own R².
   - R0's own 0.0017 is not even distinguishable from 0 on the naturalistic test stratum, so P0 ("within D134's CI", which D134 never gave) passes for almost any pipeline.
   - A sealed 5-fold person-disjoint cross-fit on the 731 train people can decide: SE about 0.0002–0.0004 naturalistic (est.). Partner-specificity version 3 already uses that design.
4. **Two controls do not stand for what they claim (serious; Findings 5, 6).**
   - **C2 is identical to R2.** R2 as specified (keys and values e64, a learned query, one layer) has no recency or position term, so it is permutation-invariant, and shuffling its history changes nothing. If "shuffled within the interaction" draws from the whole interaction, future utterances enter the history instead.
   - **C1 is mislabelled.** A same-listener donor history controls person and session *style*, not "in-context smoothing". Whether the donor shares the partner, the session or the prompt is unstated. 1,206 of 1,292 prompt hashes recur across sessions, so an unconstrained donor can carry the same topic.

Further serious problems:
- the speaker's next segment falls inside most silent-listener windows (Finding 4);
- prompt and scenario memorisation (Finding 7);
- "conversation history" here is at most one interaction of about 208 s (naturalistic), because interaction order within a session is not released. The 10-min trace and R3's "≥ 3 min earlier" are therefore nearly empty (Finding 8);
- effective degrees of freedom, not parameter counts, decide H3 (Finding 11);
- the gates test nothing, and the thresholds lack a "real but negligible" zone (Finding 15);
- the design rows overclaim, and "slow traces suffice" names an accumulator that K5 forbids in T (Finding 16).

**Rules** (Finding 17). Nothing is broken as written. Add:
- D95 as the basis for the VAD transfer, and the exact A13 changes (one amendment for all three specs);
- per-unit files kept outside git, and no text sent to the Claude route;
- the overlap with F16 and the other M3 tests on the same 41 test people;
- a seal refusal in the runner;
- a "what to build, in what order" section in the hand-off format.

## 1. Estimand: does R1/R2/R3 − R0 isolate the value of history? (question 1)

**Finding 1. R0 omits inputs the build core already reads, so "history" is partly the core's own inputs (serious).**
What the core reads about words at an utterance end (design-cayley-ledger.md §2.1, §2.8; r7 §2.1 table and rule 12):

| Core reader | Its word inputs | In R0? |
|---|---|---|
| gate g | Λ_V(his last utterance, as delivered so far); Λ_V(**own** last utterance); 𝒟_p(N_L) | his only |
| L_d | the population reader's (V, A, T) of his last utterance; Λ(his words); time since "his utterance ended" and "session started" (0–20 s, 2-s bins) | his only, no timers |
| q̂ | **his last two turns** and the agent's last turn, through Λ's encoder; turn order; surprise | no |
| hurt latch | h ← max(h, v_w), τ 10 min: a word-driven V latch over earlier utterances | no |
| 𝓜 (planned, not built) | every utterance's embedding, LRU moduli 1 s – 2 min | no (and feeds draft scoring, not the face) |

So §1's first bullet repeats the overstatement the novelty critique corrected ("everything … is a function of a few numbers about his latest sentence"). It is true of Λ and L_d alone, not of the core.

**Fix.**
- Define **R0_core** = ridge on [e(his last utterance), e(listener's own last utterance)] plus L_d's turn-event timers. This is the core's last-utterance reading.
- Define **R0_D134** = his last utterance only. It is kept for comparison with D134.
- Add **R0_latch** = R0_core plus the hurt-latch form, max over his earlier utterances of Λ_V(u_i)·e^(−Δt/10 min). That is what the core already carries forward from words.
- Every history gain is measured over R0_latch. Gains over R0_D134 are reported.
- Correct §1: Λ, L_d and the population reader read the last utterance; the gate also reads the agent's own; q̂ reads two turns; the hurt latch carries word V for 10 min; 𝓜 (unbuilt) has about 2 min of history.

**Finding 2. The listener's own words must be separated from his (serious; question 2).**
- R1 states "the speaker's and the listener's earlier utterances". R2's "all earlier utterances" includes both.
- The listener's own words are the best text predictor of her own face: her last remark, her laughter words, her backchannels during his segment (they end before his segment does, so they are "earlier"), her stance on the topic.
- For the question the spec asks, whether the core's reading of **his** words is a bottleneck, that is self-prediction. In the agent, the listener's own words are Claude's text. They already reach the face through rule 12 (Λ_V(own words) in g and g_o), which is a different route with different typing.
- History through her words also reveals her identity and style. C1 removes that only if the donor is the same listener (Finding 6).

**Fix.** Three history sets, with the same architecture each:
- **S** (his earlier utterances only): the primary for every H;
- **O** (her own earlier utterances only): reported as "the own-words route";
- **B** (both): reported as the total.

R0_core already contains her last utterance, so O measures her history *beyond* it. The decision rows of §6 read S only. Report O's gain next to S's: if O ≫ S, most of what "history" carries is the listener's own state.

**Finding 3. Window–baseline overlap creates a mechanical history gain (decisive).**

**The geometry.**
- Units sit at every segment end. A segment is about 3.4 s (61 segments in about 208 s), and silent-listener units are mostly *continuations* (Finding 4), so the gaps are under 1 s.
- Unit n's baseline is [start(u_n) − 5 s, start(u_n)). Unit n−2's response window is [end(u_{n−2}) + 0.5 s, end(u_{n−2}) + 5 s), and end(u_{n−2}) ≈ start(u_n) − 3.4 s − 2·gap.
- So the baseline of unit n is mostly the response window of u_{n−2}, together with her listening during u_{n−1}. By listening-only selection, it is exactly the kind of frames that are targets elsewhere.

**Why the gain is mechanical.** target_n = W_n − B_n, and E[B_n | u_{n−2}] carries Λ(u_{n−2})'s effect. A reader that sees u_{n−1} or u_{n−2} therefore predicts −B_n.
- **Size (est.):** R²(Λ) × var(B)/var(target) × overlap², about 0.0017 × 0.5 × 0.6–1, so about 0.0005–0.0009. That is at or above H1–H3's threshold of 0.0005.
- **It passes the controls.** C1 (another interaction) and C3 (no content) lack it, so H2 passes. Attention with any recency term singles out u_{n−2}, while a 30-s exponential trace averages it with about 8 other segments, so H3 can pass.
- **D134's 0.0017 has the same geometry.** Λ's R² is partly the reverse of this effect, the baseline's own dependence on earlier words, so P0's reference number is affected too.

**Fix.**
- **Recent-window control R_rec** = R0_latch plus Λ-projected and e64 inputs of every earlier utterance whose response window overlaps unit n's baseline. In practice that is the segments ending within the 10 s before start(u_n), plus the rest of the current turn (Finding 4).
- **"History" is then defined as beyond R_rec.** H1–H3 are measured as gains over R_rec. The gain of R_rec over R0_latch is reported as "recent context", with its own design reading: a two- or three-utterance reader is a trivial extension of the core, not history machinery.
- **Sensitivity: a non-overlapping baseline.** The listener's listening-only median over the interaction so far, excluding the 10 s before the utterance. If H1's sign or pass status differs between the two baselines, H1 is reported as "baseline-sensitive".
- **Order of the history cut.** History contains only utterances (S or O) whose last word ends before end(u_n).

**Finding 4. The speaker's next segment sits inside most windows, and the "utterance" is a segment, not the core's utterance (serious).**
- **Which units survive.** After a turn-taking end, the listener usually speaks within a second, so a [0.5, 5.0) window of listener silence plus a 0.5-s margin keeps mainly segment ends after which *he goes on talking*. Turn-taking units survive only before mutual silences of 5 s or more (E-silence: about 6–7 per conversation, D127).
- **What that does to the window.** For most units the window holds his next segment u_{n+1}. History predicts u_{n+1}'s content (topic persistence), so history gains partly by proxying the words she is hearing *during* the window.
- **Why the core would not count this as history.** At runtime the core reads his words "as delivered so far" (gate inputs, §2.1). So during the window, its last utterance *is* u_{n+1}.
- **The segment problem.** R0 is one transcript segment. If the core's "last utterance" is the incremental recogniser's utterance or the turn so far, the earlier segments of the same turn are the core's input, not history.

**Fix.**
- Add to every reader (R0 included) the e64 of his words delivered within the window, causally. The primary form is the words ended by 2.5 s after end(u_n), entered as a separate e64 slot; a per-frame form is the sensitivity.
- State which segmentation the core's Λ is applied to at runtime. If it is the turn so far, R0 reads the turn so far.
- Report unit yield by type (continuation, turn-taking, pre-silence), and H1 by type.

**Finding 5. C2 is identical to R2 as specified, and R2 cannot detect a return (serious).**
- A one-layer attention whose keys and values are the raw e64 vectors has no term that depends on order. Shuffling the order of the earlier utterances leaves R2's output unchanged: R2 − C2 ≡ 0.
- If the shuffle draws from all utterances of the interaction, future ones enter the history. That is a leak in the opposite direction.
- "A small learned query" is ambiguous. If the query is a fixed vector, the attention weights do not depend on the current utterance. R2 is then a learned pooling, and R3/H4 ("return to distant content") cannot be detected at all. A return needs a query computed from u_n.

**Fix.**
- R2's query is q = W_q e(u_n) (low rank, Finding 11). The attention logits add a learned recency slope on log(Δt), plus a speaker bit (S, O).
- C2 permutes the **timestamps** (and hence the recency slope) among the earlier utterances of the same set. It keeps the set, the content and the count.
- Initialise W_q at 0 (uniform attention), so that R2 nests the bag-of-history mean. Report that bag reader, **R_bag**, as its own row: the failures critique asked for it.

**Finding 6. C1 and C3 need definitions to stand for what they claim (serious).**
- **C1, what it removes.** "Another interaction of the same listener" removes this conversation's content and keeps her identity and verbal style. That is a control for *person style*, not for "in-context smoothing". Rename it.
- **C1, the donor.** Which donor is unstated:
  - one from the **same session** keeps the partner's style, her day state and the session's artefacts. This is the strict control;
  - one from **another session** removes the partner but keeps more of her.
  - Either can share the prompt, since prompt hashes recur across sessions.
- **C1, position.** "Matched on position" must say elapsed time *and* number of utterances, and what happens when the donor is shorter. Interaction order within a session is not released, so the donor may come later in the session. It is then "her later state", which is symmetric but should be said.
- **C3.** Elapsed time and turn counts leave out what the failures critique listed for a timing-only history: segment lengths, gaps, the speaker sequence and overlaps. C3 is also built on R1's ridge while H2 compares it with R2's attention, so R2 − C3 mixes content with model class.

**Fix.**
- **C1s (primary):** a same-session donor with a different prompt hash, the same listener and the same partner. History length (utterances) and elapsed time are matched by truncation. Units whose donor is too short take the longest available prefix, and the count is reported.
- **C1p (sensitivity):** a donor from another session, with another partner.
- **C3 in both forms:** ridge on rate-free timing features (as R1), and R2's architecture with keys and values replaced by timing vectors (speaker, length, gap, time since, overlap). H2 uses the better of the two on validation, chosen before sealing.
- **Null calibration C0:** history from an unrelated interaction (another listener, partner and prompt), at matched length. Its held-out "gain" estimates each reader class's overfitting bias, and it must have an interval containing 0 (gate G0, §5).

**Finding 7. The prompt and the improvised scenario are learnable from history (serious).**
- One prompt holds per interaction, and 1,206 of 1,292 prompt hashes recur in more than one session. A history reader trained on train people learns "this prompt → listeners' faces shift this way", and applies it to held-out people on the same prompts.
- That is real information, but it belongs to a closed prompt set. The agent's open conversations have none. It inflates what a content-history mechanism would gain in use.
- In the improvised stratum, scenarios set a partner's attitude per interaction (critique 2, Finding 12). History then reveals the script.

**Fix.**
- Add **C_prompt** = R_rec plus a prompt embedding: the mean e64 of the prompt's interactions in the train fold, other people only. It is reported as "prompt-identifiable gain".
- Primary H1–H3 are scored on held-out units whose prompt hash does **not** occur in the training fold (prompt-disjoint). The prompt-shared units are a sensitivity. Count both first.
- Count prompt recurrence within sessions; if a prompt recurs within a session, those donors leave C1s.
- **Naturalistic decides; improvised is a replication.** This is the same rule as the other two specs.

**Finding 8. "Conversation history" is at most one interaction, about 3.5–4.7 min (serious; it bounds every conclusion).**
- Interaction order within a session is not released (seamless-interaction.md), so history cannot run across the 9 interactions of a session.
- Mean interaction length is 208 s naturalistic and 281 s improvised. Consequences:
  - a 10-min trace is, within an interaction, the cumulative mean, and 2 min and 10 min are nearly collinear;
  - "≥ 3 min earlier" exists only for units after 180 s, about 10–15 % of naturalistic units (est.) and mostly improvised ones. A return there is about 1–3 utterances per conversation (failures critique, finding 16).
- The agent's sessions with the operator are long, and repeat over days. A null here says nothing about history beyond about 4 min.

**Fix.**
- Time constants: {20 s, 1 min, 3 min}, plus the interaction-to-date mean.
- State the horizon in §1 and in every outcome row: "within one interaction of about 3.5–4.7 min".
- Primary H1–H3 on units with **≥ 60 s of interaction elapsed** (sealed; it removes units with no history to use), with all units as a sensitivity.
- H4 is a report (Finding 13).

## 2. Units and target (question 3)

**Finding 9. The unit rule, the baseline and the target must be fixed, and P0 compares unlike sets (serious).**
- **Unit rule.** "Only listener-silent frames are used" can mean frame masking (D134 keeps windows with half their frames valid) or unit exclusion (silent throughout). These keep different units, with yields of about 30–40 % against about 12–20 % (est.). Choose one; unit exclusion is recommended, with the partner spec's exact interval: no listener VAD speech and no listener word on [end(u_n), end(u_n) + 5.5 s), and the listener not speaking at end(u_n).
- **Baseline.** "Listening-only baseline over the 5 s" needs a minimum (at least 2 s of listening frames, or the unit is dropped). D134's baseline was *not* listening-only, so the target differs from D134's. Before a turn-taking unit, her listening frames come right after her own speech. Post-speech relaxation of the mouth then enters the baseline.
- **P0 compares unlike sets.** D134's 0.0017 is on a different unit set and baseline, on 60 held-aside *train* listeners, from a partial train side (Λ is refitted on the full train side). So "reproduces D134 within its CI" compares unlike things, and D134 reports no CI. On the new set R0's R² may legitimately be higher (articulation noise removed) or lower.
- **Selection.** The unit selects on the listener staying silent, which depends on her response, and history predicts turn structure. Both arms see the same units, so this is not a leak in the comparison. But the estimand is "a *silent-listening* response". Name it in §1 and §6.
- **VAD crosstalk** (critique 2, Finding 10). If her VAD picks up his voice, the yield collapses to mutual pauses. Count it before sealing.

**Fix.** Fix the unit rule and the baseline minimum. Replace P0 with P0′ (§5). Refit R0 in fold on the new set: the same target and procedure as every other reader. Report the frozen D134 Λ's score as a reference only. Name the conditional estimand. Count yields and crosstalk on train first.

**Finding 10. Floors, and whether masked (V, A, T) is the right target (moderate).**
- **The primary is right for this question.** "Is the core's word reading a bottleneck" is asked of Λ, and Λ's target is masked (V, A, T) through Π̃₀. Keep it primary.
- **But it is a narrow instrument.**
  - It is fitted for the agent's innate display, on the agent's scale (D127).
  - It **masks LP, CR and BU**, which are the smile and laugh channels and the only group with measured face-to-face coupling (D129).
  - Most frames rest at 0 (D124), so the change target is a spike at 0 with heavy tails, and R² is carried by rare large responses such as winces.
  - A history gain concentrated in rare events can be real and still unstable in R².
- **The secondary target is badly chosen.** The partner spec's six groups include head pitch and yaw *means*, which measure posture drift and miss nods and shakes, and a gaze mean of axes D117 left open (critique 2, Finding 6). The core's own display target is L_d's channels: BI, BO, LD, LP, CR.

**Fix.**
- Primary: the masked V, as Λ_V feeds the gate. A and T are reports.
- Secondary (report): L_d's channels BI, BO, LD, LP, CR, one ridge per channel, together with the smile group LP+CR.
- Report the share of exactly-zero targets and the kurtosis.
- A rank-normal target sensitivity, with average ranks for ties. A gain that holds in R² but not in rank form is reported as "carried by rare large responses".
- Drop the 6 groups, or keep them as a report with the critique-2 fixes (head as 1–4 Hz log power, gaze as the norm of the deviation).
- Gaussian log-likelihood is redundant with R² under a homoscedastic model. Either specify a variance head (history may predict *how reactive* she is now, which is a distinct and interesting gain) or drop it.

## 3. Readers and fairness (question 5)

**Finding 11. Effective degrees of freedom, not parameter counts, decide H3; reading history at full e64 width risks bias toward the null (serious).**
- **Overfitting cost.** A held-out gain is about δ − v, where v is the variance of the fitted increment's estimation noise. For a ridge with p_eff effective parameters on N training units, v ≈ p_eff/N in units of var(y).
- **R1 as written** has about 384 extra features (3 τ × 2 speakers × 64). On about 40,000–110,000 silent units (naturalistic train) that is v ≈ 0.0005–0.003 before shrinkage (est.), comparable to or larger than the whole effect sought. Tuned ridge shrinks it, but the outcome then depends on tuning.
- **R2 is non-convex.** It has no closed-form shrinkage. With a signal of R² of order 10⁻³, its gradient is mostly noise, and the learned query may never leave its initial point. Its failure would then be an optimisation result, not an information result.
- **Why matching counts does not help.** "Parameter count matched across R1–R3, C1–C3" is not meaningful between a ridge and an attention model. C1, C2 and C3 share R2's architecture and are matched trivially.
- **Tuning on val.** Val has 60 people. Tuning on it at SE about 0.0006 picks noise (est.).
- **Is attention over about 60 utterances likely to overfit relative to traces?** Not in parameters, if kept low rank (about 1 k parameters against about 10⁵ units). In practice it is likelier to *under-fit*, through optimisation. Either way the comparison is decided by regularisation unless the history is read through a narrow projection.

**Fix.**
- **Primary history input: Λ's own 3-d readout** of each earlier utterance (and the 3-d population-reader output), not e64.
  - R1 then has 3 τ × 3 × |S| = 9 features, plus the interaction-to-date mean.
  - R2's values are 3-d. The keys stay e64, through a rank-4 query, so that a return is still content-addressed.
  - This is also the question the core poses: whether the *few numbers* it already computes, carried over time, are enough.
- **e64-width history** (values e64, projected to rank 8 before the output) is the secondary, and answers "does history carry content beyond Λ's projection".
- **Tuning** is by inner person-disjoint folds on train, with an equal number of trials per reader. Val is a check.
- **Attention fitting**: 5 seeds, early stopping on the inner fold, the zero-query start (nests R_bag), and the median seed reported.
- **H3 on nested models:** R2′ = R1 + attention against R1. Otherwise a pass can mean "attention does the traces' job differently".
- **Report v** from C0 (Finding 6) for each reader class.

**Finding 12. R0+ has no readout, and R2 is a weak stand-in for existing history encoders (moderate).**
- R0+ (his face during the segment, and turn timing) appears in no H and in no outcome row.
- "Listener models with a short window" (known-failures row 5) is also a mislabel. LM-Listener conditions on up to 480 tokens of the speaker's transcript *and* on the listener's own past motion. It is a text-history model with a short motion window.
- One-layer attention over e64 is far weaker than LM-Listener or ECHO. A null from it bounds this reader class only.
- **The core's own planned history** is 𝓜, an LRU with moduli from 1 s to 2 min. That is the natural stand-in for "what the core would have".

**Fix.**
- Drop R0+, or give it a report row. If kept, it is F-typed (his face), so it can never support a T-only design consequence.
- Add **R_lru**, a small LRU over (Λ-projected or e64, speaker, timing) with moduli 1 s – 2 min. It is reported as "the 𝓜 stand-in" and is not part of the decision.
- State in §6 that a null bounds one-layer, population-level, e64 readers. It does not bound an LM-scale history encoder.

**Finding 13. R3 and H4 are underpowered, unmatched and partly form matches (moderate).**
- "Cosine ≥ 0.6 in e64" picks up form matches ("yeah, totally" returning to "yeah"). The PCA-64 keeps the directions of largest variance, which are likely dialogue form (failures critique, finding 12).
- R3 − R0 on return units confounds return with generic topic. Any history at least 3 min old reveals the topic.
- **Count (est.).** Return units are about 1–3 per conversation, times a silent-unit yield of about 0.12–0.2, times the share of units after 180 s. That gives about 0–60 on test and about 1,500–5,000 on train.

**Fix.**
- Keep only utterances with at least 4 content words. Exclude greetings and closings, by a fixed lexicon. Fix the threshold on train counts, outcome-blind.
- Define H4 as a difference-in-differences: (R3 − R_rec) on return units minus (R3 − R_rec) on matched units. Matched units have an equally close partner utterance *under* 3 min back, and the same elapsed time.
- Make H4 a train-side report with a stated MDE80, not a test.

## 4. Power (question 4)

**Finding 14. With D134's baseline and the person counts, the test side cannot decide H1–H3 (decisive).**

**Model (est.).** About 35 utterance units per listener-file (D134: 561,014 utterances from about 16,000 files). The silent-unit yield f is 0.12–0.35 (Finding 9). The SE of a held-out ΔR² is about 2√(δ + v)/√N, times a person-clustering factor of about 1.3. This reproduces D134: 2√0.0017/√56,000 ≈ 0.00035, consistent with "r ≈ 0.04, about 10 SE".

| Sample (splits_v2) | Files | Units (f 0.12–0.35, est.) | SE of ΔR² at δ = 0.0005 (est.) | Null "upper bound < 0.0005" reachable? | 80 % power to pass needs δ ≳ (est.) | SE of R0's own R² (0.0017) |
|---|---|---|---|---|---|---|
| Test, naturalistic | 340 | 1,400–4,200 | 0.0011–0.0019 | no | 0.003–0.005 | 0.0017–0.003 |
| Test, all | 874 | 3,700–10,700 | 0.0007–0.0011 | no | 0.002–0.003 | 0.001–0.0018 |
| Train cross-fit, naturalistic | 9,328 | 39,000–114,000 | 0.0002–0.0004 | marginal to yes | 0.0006–0.0011 | 0.0003–0.0005 |
| Train cross-fit, all | 20,356 | 85,000–250,000 | 0.00015–0.00025 | yes | 0.0004–0.0007 | 0.0002–0.0004 |

**What follows:**
- On test, a pass needs a history gain about as large as everything R0 explains. The null is out of reach.
- P0's "within D134's CI" passes for almost any pipeline: R0's own R² is not distinguishable from 0 on the naturalistic test stratum.
- H2 and H3 are differences between two fitted readers, so their SEs are larger again, by up to about √2 for non-nested pairs.
- In-context gains are concentrated late in an interaction, so units in the first 60 s dilute them (Finding 8).
- Improvised test is mostly 5 actor pairs, so its person bootstrap has about 10 effective people.

**Fix.**
- **Decide on a sealed 5-fold person-disjoint cross-fit on the 731 train people**, naturalistic stratum. This is partner-specificity version 3's design. Each fold's readers are fitted on the other four, and the held-out squared errors are pooled.
- **The test side is read once, as a replication**, with its expected inconclusiveness written into the sealed entry. The departure from "test decides" is the operator's to overrule; say so.
- **Set the minimal effect m relative to R0 on the same set, before any history reader is fitted.** m = 0.3 × R²(R_rec, train cross-fit), with R_rec's interval lower bound > 0 as gate P0′. The spec's "0.0005 = a third of D134" has the right idea but the wrong reference.
- **Seal an MDE80 per stratum** from a planted-history simulation (§5, gate P1). A null is reported only where MDE80 ≤ m; otherwise "inconclusive by design", stated in advance.
- **Bootstrap.** Persons appear as listener and as speaker in the same conversations, so use the pigeonhole bootstrap over people, as critique 2 recommended, or resample conversations with both sides jointly. Components are degenerate on this graph.
- **Compute.** Use per-person sufficient statistics of the held-out squared errors, so each bootstrap replicate is a reweighting, not a refit.

## 5. Sealed predictions and the outcome table (question 6)

**Finding 15. The gates do not test the instrument, and the thresholds lack a "real but negligible" zone (serious).**
- P0 is uninformative (Findings 9, 14). There is no positive control that the readers *can* find a history effect of size m.
- There is no null calibration that the readers' held-out gain is 0 when history is irrelevant.
- H1 "pass = lower bound > 0" passes on a gain of 0.0001, which is real and useless. "Lower bound > 0 and upper bound < m" has no row.
- H2 and H3 are not conditioned on H1. H3 "traces suffice" (upper bound < 0.0005) passes trivially when *neither* reader gains anything.
- The target and stratum of H2 and H3 are unstated. §4 lists "per target, per stratum" with no primary.
- The author's predicted values are not intervals. "≤ 0.002" includes the null.

**Fix: corrected gates and predictions.**
- Every prediction is registered in eval/registry.py under `M.history.<id>.v1` before any history reader is fitted.
- **Primary analysis:** naturalistic train cross-fit; target masked V; history set S; Λ-projected history; units with at least 60 s elapsed; prompt-disjoint held-out units; unit-exclusion silence by VAD and words.
- **Intervals:** 95 % percentile pigeonhole bootstrap over people, 2,000 resamples, seed 0.
- **Thresholds:** m as defined in Finding 14.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0′** (gate) | R_rec's R² over a constant (and R0_core's) | lower bound > 0 | instrument cannot see words; nothing below is scored | – |
| **G0** (gate) | C0's held-out gain over R_rec, per reader class | interval contains 0 and \|point\| < 1 SE | overfitting bias; refit with stronger shrinkage; new id | – |
| **P1** (gate, calibration) | planted history effects (an S-history Λ_V term at lag 30–120 s; a return term) at 0, m/2, m, 2m, through the full procedure | bias within ±20 % at m; coverage ≥ 90 % at 0 and m; MDE80 written | the reader class is uncalibrated; its H rows are not scored | – |
| **H0** (report) | R_rec − R0_core; R0_latch − R0_core | – | – | "recent context" and "latch" gains, reported with intervals |
| **H1** | best of R1, R2 − R_rec (S history) | lower bound > m/2 and point ≥ m | upper bound < m (negligible) | inconclusive; "real but small" if lower bound > 0 and upper bound < m |
| **H2** (if H1 is not null) | R2 − C1s and R2 − C3 (the better form) | both lower bounds > 0 | either upper bound < m | inconclusive |
| **H2p** (report) | R2 − C_prompt; prompt-shared units against prompt-disjoint units | – | – | "prompt-identifiable" if more than half of H1's point lies in C_prompt |
| **H3** (if H1 passes) | R2′ (R1 + attention) − R1 | lower bound > 0 | upper bound < m: traces suffice | inconclusive |
| **H3o** (report) | R2 − C2 (timestamps permuted) | – | – | order and recency |
| **H4** (report, train) | the difference-in-differences of Finding 13 | – | – | reported with its MDE80; no decision |
| **OWN** (report) | gains of history sets O and B over R_rec | – | – | the own-words route; compared with S |
| **R** (robustness, if H1 or H3 passes) | the point estimate under the non-overlapping baseline; the e64-width history; all units; prompt-shared units; improvised; rank-normal target | all ≥ m | "pass, not robust", naming which | – |
| **T** (test replication, once) | H1–H3 on the 41 test people | – | – | expected inconclusive, with its SE sealed |

**Predicted values**, separate from the thresholds. The author should seal intervals, ideally after the counts. My expectation: H0 recent context positive and about the size of R0's own R²; H1 over R_rec in [−0.0002, 0.0006] (est.); H2 driven by prompt and style; H3 null or inconclusive.

**Finding 16. The outcome table overclaims and lacks rows (serious).**
- **"H1 null → no core needs history machinery for the face."** A null bounds only a narrow case:
  - within-interaction history of about 4 min;
  - population-level, one-layer readers;
  - Λ-projected or e64 text;
  - silent-listening units;
  - one masked-V instrument.

  Write "no population-decodable gain from his earlier words within one recorded interaction, at this grain".
- **"Slow traces of time and turn structure suffice"** and **"the slow-trace style, extended to content, is enough"** name exponential traces summed over utterances. That is an accumulator whose size grows with his utterance rate. K5 forbids counting events or integrating rates in T, and requires max-of-decaying-latch forms for refresh. So a passing R1 does not license a T-compliant design by itself.
  - Add **R1_latch**: per Λ output, the max over earlier utterances of Λ(u_i)·e^(−Δt/τ). It is K5's form and the hurt latch's form.
  - Add **R1_mean**: the time-weighted mean, Σ w_i Λ(u_i) / Σ w_i, whose magnitude is rate-free.
  - The design rows read the K5-compliant form. If only the summed trace helps, the reading is "history helps through a rate code that T forbids".
- **"H3 passes → … reading B's condition 1".** This holds only if H3 passes over R_rec, on prompt-disjoint units, in the naturalistic stratum, robust to the baseline. Otherwise the artefacts of Findings 3 and 7 suffice.
- **Missing rows:**
  - a gate fails;
  - recent context (H0) carries the gain, with history null;
  - real but small;
  - prompt-identifiable;
  - own-words route ≫ his words;
  - baseline-sensitive;
  - not robust;
  - improvised contradicts naturalistic;
  - the test replication contradicts train, or is inconclusive (expected).

**Corrected outcome table.**

| Outcome | Meaning | Design consequence |
|---|---|---|
| P0′, G0 or P1 fails | The instrument cannot see words, is biased, or is uncalibrated | Fix it; new id; nothing concluded |
| H0 positive, H1 null (upper bound < m) | What carries over is the last few segments (the turn so far, and the baseline window) | A two- or three-utterance reader extends Λ. No history machinery within an interaction |
| H1 null, at MDE80 ≤ m | His earlier words in one interaction add nothing measurable to a silent listener's masked V beyond recent context | The last-utterance readers are not a bottleneck at this grain and horizon (about 4 min). Longer horizons are unmeasured |
| H1 real but small | Measurable, below what changes a design | As null, with the size recorded |
| H1 passes, H2 fails | History helps through phase, tempo or style | Timing and person structure, in K5-compliant form, suffice. T1's tempo limits apply |
| H1 passes, H2p: prompt-identifiable | History helps by identifying a recurring prompt | No consequence for open conversation; re-test prompt-disjoint |
| H2 passes, H3 null | This conversation's content helps, and latch or mean traces of Λ's few numbers capture it | Λ-output latches over earlier utterances (the hurt latch's form, extended to A and T) are enough |
| H3 passes, robust | Content-addressed attention over his earlier words adds beyond traces, over recent context, prompt-disjoint, in naturalistic pairs | A content-history mechanism has a measured bottleneck (reading B's condition 1), within about 4 min |
| e64-width gain ≫ Λ-projected gain | History carries content that Λ's three numbers discard | The bottleneck is the projection, not the horizon |
| OWN ≫ S | Her own words predict her state more than his history does | Concerns rule 12's own-words route, not the reading of his words |
| Improvised contradicts naturalistic | The scenario drives it | Naturalistic stands |
| Test replication inconclusive (expected) or contradicting | – | Recorded; the train decision stands unless the operator overrules |

## 6. Rules (question 7)

**Finding 17. No rule is broken as written; add these.**
- **Labels (D70, A13).** These are correct: no `emotion_*`, no sentiment or emotion model, and only e64 (D126) and MiniLM (A17). Add:
  - check whether the released transcripts carry non-speech tokens such as laughter marks; strip them or count them, because a laughter token in her own history is a face label by another name;
  - lexicons (greetings, closings, content words) are fixed lists, never a classifier.
- **VAD and A13.**
  - A13 says "VAD … never opened", so it must be amended. The data-use basis is D95 (voice timing numbers), so the change is to the engineering guard, not to the operator's approval.
  - The changes are the A13 row in research/build/spec.md, `ALLOW_FIELDS` in engine/dyads/loader.py, and A13's test.
  - One amendment serves all three measurement specs; put it to the operator once, with C1/C2.
- **Data stays on the Mac.**
  - Aggregate output is correct. Add: per-unit e64, histories and predictions live under ~/affect-models or the ignored research/data/, never in git.
  - The runner prints only aggregates. No transcript text goes to the Claude route.
  - Fitted readers stay local and are never committed (as D134).
- **Q15.**
  - Correct: this measures people, not cores, and no reader is loaded by the engine.
  - Add that a history reader fitted to listeners' faces is a listener-face predictor (the pattern the brief rejects as a display generator). Its result is a precondition for a design class, never a criterion for ranking cores.
  - **Literature first:** say what LM-Listener (text history up to 480 tokens) and ECHO report about history length, as read or not read.
- **Split discipline.**
  - Seal before any history reader is fitted on any side, and use the train cross-fit as the decider (Finding 14).
  - The test people are the same 41 that F16 (D135) and the M3 test fits (F6(a), F15, F23, F24) read. No choice here may depend on those results. State whether F16 has run when this is sealed.
  - The runner refuses each stage before the previous one is written: counts, seal, gates, train readouts, test. D135 already refuses this way.
  - The 41 < 50 shortfall is stated. Add the two test IDs with a twin in train under splits_v2 (P0844, P1024A), dropped in R.
- **Budget.**
  - "Under 2 GB and 2 h" does not survive the design. Materialising 60 × 64 histories per unit is about 15 kB × 10⁵ units, so about 1.5–4 GB. Compute attention per interaction with a causal mask instead.
  - About 15 readers × 5 folds × 5 seeds × the tuning trials is hundreds to thousands of fits. Restate the time after a timing run on 20 train interactions. Memory stays within machine.md's 6 GB.
- **Hand-off format.** The README requires "what to build, test, sealed prediction, failure". Add a build section:
  - (A) A13 amendment, VAD transfer, and the counts (yields by unit type, crosstalk, prompt-disjoint shares, units after 60 s and after 180 s, return-unit counts);
  - (B) seal, from the counts;
  - (C) gates P0′, G0, P1;
  - (D) train cross-fit readouts;
  - (E) test, once.

## 7. Fixes required before hand-off (checklist)

1. **Counts first, on train, outcome-blind.** Yields by unit type, crosstalk, prompt-disjoint share, units after 60 s and after 180 s, return-unit counts, units per person; then seal (Findings 8, 9, 13, 17).
2. **R0_core, R0_D134 and R0_latch.** Measure history over the core's actual last-utterance reading: his last utterance, the listener's own last utterance, the turn-event timers and the hurt-latch form. Correct §1's description of the core (Finding 1).
3. **Separate the history sets.** S (his) is primary; O (her own) and B (both) are reports; §6 reads S (Finding 2).
4. **The recent-window control R_rec**, covering the overlapping baseline window and the turn so far. History is defined as beyond it. Add the non-overlapping-baseline sensitivity and the strict causal cut (Finding 3).
5. **His in-window words** go into every reader. State the core's runtime segmentation. Report by unit type (Finding 4).
6. **R2 with a query from u_n and a recency slope; C2 as a timestamp permutation; R_bag nested** (Finding 5).
7. **Define C1s (same session, other prompt) and C1p; give C3 both forms with full timing features; add the null-calibration C0** (Finding 6).
8. **C_prompt and prompt-disjoint scoring; naturalistic decides** (Finding 7).
9. **State the horizon (one interaction, about 4 min); τ ∈ {20 s, 1 min, 3 min} plus the mean to date; primary units after 60 s** (Finding 8).
10. **Fix the unit rule, the baseline minimum and the conditional estimand. Refit R0 in fold, and drop "reproduce D134"** (Finding 9).
11. **Target.** Masked V primary; L_d's channels and smile as secondary; zero share and rank-normal sensitivity; drop or fix the 6 groups; specify or drop the log-likelihood (Finding 10).
12. **Λ-projected history as primary, e64 width as secondary.** Low-rank attention, inner-fold tuning, 5 seeds, nested H3, v reported (Finding 11).
13. **Drop or report R0+; add R_lru as the 𝓜 stand-in; bound what a null means** (Finding 12).
14. **H4 as a matched difference-in-differences report, with content-word filters** (Finding 13).
15. **Decide on the sealed train cross-fit.** m = 0.3 × R²(R_rec); per-stratum MDE80 from P1; pigeonhole bootstrap; test as a replication with its SE sealed (Finding 14).
16. **The predictions of §5:** gates P0′, G0, P1; H1 with a negligible zone; H2 and H3 conditioned; target and stratum named; predicted values as intervals (Finding 15).
17. **The outcome table of §5,** with K5-compliant R1_latch and R1_mean, the horizon stated and the missing rows added (Finding 16).
18. **Rules additions.** Non-speech tokens; D95 and the exact A13 changes; per-unit files outside git, nothing to the Claude route; the overlap with F16 on the same test people stated; runner refusals; literature first; the budget restated after a timing run; a build section (Finding 17).
