# Critique: face-led speech, novelty and reduction (independent critic, 2026-11-29)

Target: research/mechanism/candidates/face-led-speech.md (status "drafted"), with its two sources sketch-action-readiness.md and sketch-commitment.md. Rules applied: brief.md Principles and Long-term goal; the README capability test; Q9 ("whatever the key space, the time scales or the naming"; the reason to exist must be a failure measured on real data, "with numbers"); Report 3's readings A and B. The standard is the one used in the three earlier novelty critiques (dyadic map memory, character reading, concern attention). I did not write the design.

**What I read in the original.** Primary sources were fetched from arxiv.org (pdftotext) or PMC; the sections are named per row in §3.
- Fisac et al. 2016/2018 (t-predictability): §1–2 in full.
- Koh et al. 2020: §2–3 and §6, searched.
- Delfosse et al. 2024 (SCoBots): abstract and §1.
- Roger & Greenblatt 2023 (encoded reasoning): abstract, §1 and §3.
- Farquhar, Carey & Everitt 2022 (path-specific objectives): abstract and §1.
- Ekstedt & Skantze 2022 (VAP): §1–3, §5–6.
- Berner, Cavalcanti, Åström & Skantze 2026 (VAP with visual features on Seamless Interaction): §1–5.2.
- O'Connor Russell & Harte 2025 (MM-VAP): abstract and §1.
- GRETA platform 2025 (arXiv 2503.15504): §1–6.1 (SAIBA, FML/BML, the intent planner, the incremental realizer).
- Torshizi & Marsella 2026 (verbal–nonverbal mismatch): §1–2.1.
- Emo-H2A 2026 (arXiv 2611.23932): abstract, §I–III, §VI.
- ReACT-TTS 2026 (arXiv 2609.21683): abstract, §1–2.
- Colombo et al. 2019 (affect-driven dialog): abstract, §3.1, the re-ranking section.
- Social Agent 2025 (arXiv 2510.04637): abstract.
- PMC: Trujillo & Holler 2021 (kinematics of social action), the full text up to character 100,000; Holler 2022 (Phil. Trans. B, visual bodily signals), up to character 100,000.

Repository material read: brief.md; mechanism/README.md; report.md (Report 3); questions.md Q9 and Q22; known-failures.md (row 7 and the summary); character-reading.md (L9–L15); concern-attention.md (L16–L19); dyadic-map-memory.md (L1–L8); the concern-attention novelty critique; design-cayley-ledger.md (revision 9.1) §0 and §2.13; **design-cayley-ledger.r1.md §0 and §3.3 (Claim L)**; conjecture-five-passes.md §1–3 (Theorem 1); influence-bounds-synthesis.md; the notes kairouz-2015, mironov-2017, alvim-2011, beirami-2024, lew-2023 and nota-2021.

**Not reachable.** These hosts refused the connection: Springer for Kopp et al. 2006 (BML/SAIBA); alumni.media.mit.edu (the 2006 SAIBA workshop report); whiterose and pure.mpg.de (Kendrick & Holler 2017); cmu.edu (Dragan et al. 2013); cocosci.princeton.edu. Semantic Scholar returned 429. Not read for that reason:
- Cassell et al. 2001 (BEAT), Cassell, Stone & Yan 2000 (SPUD joint microplanning), Kopp, Bergmann & Wachsmuth 2008, Kita & Özyürek 2003;
- Andrist et al. 2014 and Takayama, Dooley & Ju 2011;
- Dwork & Roth 2014 and McSherry & Talwar 2007. These are cited only through the repository's Kairouz and Mironov notes.

SAIBA is described through the GRETA paper (read). Legibility is described through Fisac §2 (read). Kendrick & Holler is described through Holler 2022's statement of its finding (read). Anything beyond these is marked as general knowledge.

---

## 1. Summary verdict

- **Reading A: not new.** I agree with the author, and the reduction is tighter than the file says. Every part exists: the bottleneck's sufficiency (Koh §3; concept-bottleneck agents, SCoBots), a frozen receiver grounded in human data (Lyu; Lee, Cho & Kiela), the display as a model average (Da Costa eq. 12), and selection by an engine score (best-of-n, one-block SMC). P5 is a path-specific objective (Farquhar et al. 2022). P2 is post-processing, or the data-processing inequality. The capability itself, an observed first part of an act that has not been chosen and that fixes how the act is completed, read by a model of the human observer, is **t-predictability** (Fisac et al. §2).
- **Reading B: not new as stated, pending M at most.** In what I read I found no affective-agent or avatar method whose listening face previews its own forthcoming words and whose words are then selected to complete that face. The domain gap is real. But three things break the claim as written:
  1. The preview survives the design's own bypass, so row 7 is answered by the content-rich readiness display, not by the bottleneck.
  2. P2, named as "the design's own", is already Claim L of build core revision 1, with a stronger, quantitative bound. As stated it is also false.
  3. No bottleneck has been measured. M measures a precondition.

## 2. Per-claim findings

### §0, the bottleneck: row 7

- **What is true.** Row 7 is documented only qualitatively, and the file says so. The domain sources confirm the direction words → face:
  - Torshizi & Marsella 2026 §1: "current systems often only pass the utterance" to the behaviour generator.
  - GRETA §4–5, SAIBA: FML holds "an utterance the agent should say" together with intentions. The behaviour planner derives BML from it and synchronises it with speech; nothing flows back.
  - FurChat and AffAdapt, as the design quotes them.
- **What row 7 asks for.** The row's own remedy column says: "One state, upstream of both … A face event and the words that follow share a cause. Test: steering moves words and face together". That is a common cause, not a bottleneck.
  - The design's own ablation `faceled.bottleneck = off` (select by Ĵ directly) still renders y^T = Σ w_i m_φ(e_i, −δ). Its words are drawn by Ĵ, which also shapes w_i.
  - So the bypassed engine is a content-rich common-cause engine (a 128-d readiness, not 2–3 scalars). Its listening face already carries information about its own next words, and it already meets row 7's remedy.
  - What the bottleneck adds is only P1, a guarantee that nothing else reaches the words. Its reason to exist is lesson L11 (an invisible route inside this project's own core), not a failure of the field measured on data.
- **§4's argument against common-cause engines is about dimensionality, not structure.** It says "both come from a low-dimensional state and nothing makes the words complete the face". The bypass is a counterexample: a high-dimensional common cause whose words fit the face because both come from w.

### P1 (sufficiency)

- **Prior work.** P1 is the concept-bottleneck property. Koh §3 states it: "relies on the input x entirely through the bottleneck ĉ". Koh §2 adds that auxiliary-feature models "cannot intervene in isolation … because of the side channel from x → y".
  - Concept-bottleneck agents that act only through the bottleneck exist: SCoBots, Delfosse et al. 2024 §1, NeurIPS.
  - Faithful CoT (Lyu) is the text analogue.
  - The leakage test T1b, an independently fitted decoder, has an exact counterpart in Roger & Greenblatt 2023 §3. There, a paraphraser plays the part that R's low-pass and quantisation play here, and capacity is reported as recoverable bits ("not … more than 3 bits of information per KB").
- **Soundness.** P1 is written as a conditional independence. As a statistical statement it is false:
  - The onset reads his face directly (m_φ on his residualised face).
  - P also reads his face through appraisal (Q22).
  - So (b, z) and the onset share a parent outside (X, r), and conditioning on (X, r) does not separate them.
  - The selected draft depends on the onset too: the selection happens at the onset deadline, which fixes the window r_t and which drafts have arrived.
  - P1 holds only as a causal "no edge from P to A" statement, with the onset route excepted. The implementation check (clamp r, perturb P, fixed pool) tests that causal version, which is the right one. The statement should be restated as such.
- **Scope.** The bottleneck constrains the *engine's* influence on the words, not the words. Claude writes the content from X and the snippets, and the face selects among at most 5 drafts. So "the words may follow only what the face showed" overstates it: most of the information in the words is Claude's and was never on the face. The bound ≤ log K nats per turn is the best-of-n KL bound, log n − (n−1)/n (Beirami et al. 2024, repository note).

### P2 (the face's bound covers the words): the most damaging finding

**(a) It is not the design's own.**
- The structure is: only a sanitised release reaches downstream, so everything downstream inherits the release's guarantee. That is the post-processing theorem (Mironov, Table I; Kairouz Theorem 2.4, as the repository notes restate them), and for information it is the data-processing inequality.
- The softmax selection over scores of bounded sensitivity is the exponential mechanism. The repository's influence-bounds-synthesis.md (2026-11-26) lists it by that description: "a softmax over scores of bounded sensitivity".
- **The project already built this for the words route.** design-cayley-ledger.r1.md §0 and §3.3, Claim L:
  - "Every slow route (… Claude's draft choice and retrieval …) is post-processing of the release";
  - Claim L covers "draft choices, retrievals, snippets sent to Claude" at ε_L(2) = 0.116;
  - its route table rows R5 and R6 read "mind → draft choice → own text …: ledger (post-processing)" and "retrieval → snippets → Claude → text".
- So §4's sentence "No design in this project has had a bound on the words route" is false. Revision 1 had one, and it was quantitative.
- What face-led speech changes is the choice of release: the agent's own rendered, post-ledger, echo-subtracted face instead of a noisy level-private partner stream. That is a placement in a new key space, which Q9 says does not count.

**(b) As stated, the bound does not hold.**
1. **The ledger is not a norm bound.** design-cayley-ledger §2.13 and conjecture-five-passes §1.3: each constraint holds the partner-caused part's *in-phase toward slope* against *his own counterpart channel*, on windowed or block means, and only attenuates. It bounds copying, not the size of Δy.
   - A partner-caused display on channel k that does not co-vary with his channel k passes at any amplitude. Examples: the agent's brow lowering when he smiles, or a head-shake preview of "no" while his head is still.
   - Theorem 1(ii) bounds the gain an adversary can steer when he can choose his counterpart's levels. It does not bound ‖Δy‖ on a realised path.
   - Q22's appraisal route (P6) is exactly what produces partner-caused, non-copy displays. This core has removed the build core's counted appraisal display ("no gates"), so nothing limits their size except the copy ledger.
   - **Counter-case:** the agent's brow follows his smile cross-channel. The ledger is not triggered. F decodes the brow as "a disagreement follows", and selection moves fully to the disagreeing draft. His smile determines the words, and "bounded by the per-expression ceilings" says nothing about it.
2. **Slope bounds are not closed under post-processing.** Only divergence bounds (DP, KL) are. A per-channel toward slope has no meaning for a draft index: the words have no "counterpart channel". What transfers through post-processing is only the mediation statement "the partner-caused part of the words is a function of the partner-caused part of r".
3. **The inequality does not type-check past the first divergence.**
   - The log-odds between drafts j and k are exactly linear in r: γ(e_j − e_k)ᵀΣ(X)⁻¹M(X)Δr. So "L_F" depends on the draft pool and grows without bound as Σ(X) shrinks.
   - Snippets are a top-3 over a continuous key. A small Δr can swap them, which changes Claude's context and so the draft pool. No Lipschitz bound exists on that route.
   - R quantises per channel, so R(y − e) − R(y_sh − e_sh) ≠ R(Δy − Δe), the expression the design writes. This is minor.
   - After the first turn where the agent's own words differ, X, μ(X), M(X) and the drafts differ between the factual and shadow runs, so the log-odds are no longer over the same pool. Only a distribution-level bound could survive, and it would grow with the number of turns, as composition does. The design states no such growth.
4. **The cheap shadow is not exact.** Weak point 4 calls replaying the factual drafts under the shadow's weights "exact for selection among a fixed pool". That is true only while the shadow's snippets and transcript equal the factual ones.
   - On the subscription, Claude's sampling cannot be seeded or coupled (Q23). So even a full shadow puts Claude's sampling noise into Δ.
   - Whether the ledger counts that noise as partner-caused depends on its correlation with his counterpart. That is not shown.

**(c) What survives.** With a full shadow, the ledger now sees every partner-caused part of the *face*, including the loop through the agent's own words heard. That really does close L11 on the face side. It is the counterfactual replay the build core already uses, extended to the whole plan, and it costs a second set of Claude calls.

### P3 (the face leads the words)

- **Prior work.**
  - Fisac et al. §2: "for t-predictability, unlike for legibility, there is no a-priori set entity to be conveyed. The algorithm searches for both a beginning and a remainder of a plan such that, by observing the former, the observer can correctly guess the latter". The observer is a model of the human (Boltzmann, eq. 2).
  - Face-led speech is the online, greedy version of this: the face is the prefix, the words are the remainder, and F, fitted on humans, is the observer.
  - Da Costa eq. 12 gives the model-average display.
  - Ekman's temporal relations, which Torshizi & Marsella §2.1 cite, include the nonverbal act that "can anticipate" the words.
- **Soundness: "> 0 whenever more than one particle is live" is false.**
  - Suppose human previews are negligible. Then the fitted F has M(X) ≈ 0, selection ignores r, and I(y_pre; e(w*) | X) ≈ 0 whatever the readiness holds.
  - P3 needs M(X) ≠ 0 and aligned with m_φ. These are two separately fitted models, forward and inverse, of the same weak signal, and nothing forces them to agree.
  - DPI bounds P3 above by what F decodes, as the design says.
- **Counter-cases.**
  - **Mean collapse (row 2).** y^T = Σ w_i m_φ(e_i) averages the previews of 16–24 particles. When the weights are spread, the display falls back to the population's mean pre-onset face. The face is most informative only once the choice is already nearly made, and then the "preview" mostly duplicates the onset.
  - **Small human signal.** Frowns appear in 13 % of questions (Nota). On Seamless, adding all visual features to VAP raises Short/Long balanced accuracy from 84.11 to 85.26 and Hold/Shift from 76.41 to 78.31 (Berner et al. 2026, Table 3). Those gains are on timing and length, not content, use frames that include onset, and are measured on dyad-overlapping splits.

### P4 (show to speak): false for the merged object

- The argument comes from sketch-commitment. There, d = sat(G(u*) + N₀b + ρ_θ(z)), and U_θ and ρ_θ were trained only through the bottleneck, so a bypass starved them of gradient.
- In face-led speech §2 the display is y^T = Σ w_i m_φ(e_i, −δ):
  - m_φ is frozen, fitted offline;
  - w_i ∝ q_pop^α exp(βĴ_i(b, z));
  - nothing in the display is trained *only* through r.
- With the bypass, z and Ĵ still receive gradient through the direct selection path, and the display still shows the readiness mixture. So the face does not "fall back to the innate rows", and T2a's prediction is wrong as derived.
- Even in the sketch's form, P4 is the generic fact that a parameter acting on the loss through only one path gets gradient only through that path. It is the sender-learning setting of Lee, Cho & Kiela.
- **Merge leftovers.** P7 cites "the agent's own self-model adapter … with the commitment term removed from the targets", but §2 defines neither a q_θ adapter nor a commitment term C. Both come from sketch-action-readiness.

### P5 (Principle 6)

- **Prior work.** Holding his later words at their recorded values, so that no credit flows through them, is a path-specific objective. Farquhar, Carey & Everitt 2022 train agents "to maximize the causal effect of actions on the expected return which is not mediated by the delicate parts of state". The build core already does this.
- **Soundness: the merge breaks it.**
  - Sketch-commitment kept P blind to his face precisely so that the body and its forward model contained no reaction of his.
  - Face-led speech lets P read his face through appraisal (Q22). Ĵ is "the agent's own predicted body change if it says e_i", learned on realised body changes, so its target now contains his face's reaction to what the agent said.
  - Draft weights w_i, and through them the display and the selection, then favour utterances after which his face relieved the agent's body. That is the L4/L18 approval route, the same failure that dropped concern attention ("P5 false: v … read his face").
  - "Nothing in J reads his face" is true of J's formula, not of b, which J reads.

### P6 (Q22 kept)

- **Prior work.** Reading him through one's own model is Friston, Mattout & Kilner 2011 (the design says so) and Yoshida & Man (the brief).
- Nearest domain instance: ReACT-TTS 2026 uses the partner's 1-s pre-response face to plan the agent's next delivery. The text is given, so only emotion and prosody are planned.
- **Soundness.** P6 conflicts with P5 (above). Q22 forces his face into P, and P feeds Ĵ.
- The design shows nothing new here.

### P7 (time scales)

- These are standard multi-rate choices.
- The slowest level refers to objects that §2 does not define (see P4).

### §4, the capability

- **Under A.** The capability, "a display shown before the act is chosen, after which the act is selected as what an observer of the display would expect", exists in:
  - t-predictability (Fisac §2), which chooses the prefix and the remainder together under a model of the human;
  - any active-inference agent with proprioceptive outcomes (the author's own reduction).
- **Under B.** I found no domain method with the listening-phase, content-specific version:
  - SAIBA/GRETA fix the utterance first;
  - FurChat and AffAdapt tag after the text;
  - Emo-H2A (2026) drives the face from the LM's hidden states token by token. Its face "first moves in 0.96 s" while the reply is still being written, so it leads the audio of later tokens. But it is a low-dimensional VAD readout, it needs open weights, and it does not constrain the words;
  - ReACT-TTS and Visual-Aware TTS use the partner's face to plan delivery;
  - multimodal VAP (Ekstedt & Skantze 2022; O'Connor Russell & Harte 2025; Berner et al. 2026) uses faces to predict *when* and *how long*, not *what*;
  - Colombo et al. 2019 rerank drafts toward a target emotion E₀ that the user sets, a common cause through a label.

  So the conjunction is plausibly new in the domain. Its preview half, however, is delivered by the bypass, which is a common-cause engine. The half that only the bottleneck gives (P1, P2) is general and was already in the project (r1).
- **The human side of M is partly known.**
  - Holler 2022 states that "gaze aversion in conversation can mark dispreferred responses", and that this "may occur considerably earlier than the verbal response itself" (citing Kendrick & Holler 2017, not read).
  - Nota et al. 2021 report frown onsets before questions.
  - Trujillo & Holler 2021 find torso, head and hand kinematics in a window from −300 to +600 ms that differ between social-action categories. They did not test prediction, and they used no face features.

  M at the embedding level, person-disjoint and with partner residualisation (M3), would be a new measurement. It is a measurement, not a mechanism, and under B it shows that the channel carries something, not that existing methods fail.

## 3. Prior work found

| Work | What I read | What it has that the design claims |
|---|---|---|
| Fisac, Liu, Hamrick, Sastry, Hedrick, Griffiths & Dragan 2016/2018, "Generating plans that predict themselves" (arXiv 1802.05250) | §1–2 in full | P3/§4: a prefix chosen so that a human-observer model infers the remainder; "no a-priori set entity to be conveyed"; legibility and predictability contrasted |
| Koh et al. 2020 (2007.04612) | §2–3, §6 | P1: "entirely through the bottleneck"; test-time intervention |
| Delfosse et al. 2024, SCoBots (2401.05821) | abstract, §1 | P1 for acting agents: the policy acts only through the concept bottleneck |
| Roger & Greenblatt 2023 (2310.18512) | abstract, §1, §3 | T1b and R's quantisation: a steganography capacity test, with paraphrasing as the channel squeezer |
| Farquhar, Carey & Everitt 2022 (2204.10018) | abstract, §1 | P5: path-specific objectives remove incentives to control "delicate state" |
| design-cayley-ledger.r1.md (this project, 2026-11-26) | §0, §3.3 | P2: draft choice, retrieval and snippets as post-processing of a sanitised release, with a quantitative RDP bound |
| influence-bounds-synthesis.md; kairouz-2015 and mironov-2017 notes | in full | P2: post-processing closure; softmax over bounded-sensitivity scores; the "only the sanitiser touches partner data" taint check |
| conjecture-five-passes.md; design-cayley-ledger.md §2.13 | §1–3; §2.13 | the ledger bounds a per-channel toward slope, not a norm (refutes P2's inequality) |
| GRETA 2025 (2503.15504) | §1–6.1 | SAIBA: FML holds the utterance and intentions, BML is derived from it; feed-forward; incremental realiser by chunks; Kopp's "concerned listener" feedback |
| Torshizi & Marsella 2026 (2608.22731) | §1–2.1 | generators take the utterance as input; Ekman's "anticipate" relation |
| Emo-H2A 2026 (2611.23932) | abstract, §I–III, §VI | the face from LM hidden states before the reply is finished (common cause, VAD, open weights) |
| ReACT-TTS 2026 (2609.21683) | abstract, §1–2 | the partner's pre-response face plans the next delivery (text fixed) |
| Ekstedt & Skantze 2022 (2205.09812); O'Connor Russell & Harte 2025 (2505.21043); Berner et al. 2026 (2609.14666) | VAP §1–3, §5–6; MM-VAP abstract, §1; Berner §1–5.2 | the face predicts turn timing and short/long on Seamless; small gains; not content |
| Colombo et al. 2019 (1904.02793) | abstract, §3.1, re-ranking | drafts reranked to match an affect target (common cause through a label) |
| Trujillo & Holler 2021 (PMC8393665); Holler 2022 (PMC9310176) | full text to character 100k | the human side of M: pre-onset signals differ by social action; gaze aversion before dispreferred responses |
| Beirami et al. 2024 (repository note) | the note | the ≤ log K channel bound |
| Not reached | — | Kopp et al. 2006 (BML); Cassell et al. 2001 (BEAT); Cassell, Stone & Yan 2000 (SPUD); Kopp, Bergmann & Wachsmuth 2008; Kita & Özyürek 2003; Kendrick & Holler 2017; Dragan et al. 2013; Andrist et al. 2014; Dwork & Roth 2014 |

**From general knowledge, unverified.** Cassell, Stone & Yan's SPUD microplanner chooses speech and gesture in one plan, and Kopp, Bergmann & Wachsmuth 2008 couple speech and gesture formulators so that each can shape the other. If that is right, "one plan, the nonverbal channel constraining the verbal" exists in ECAs at the level of content, though concurrent rather than listening-phase and with grammar-generated text. A critic who can reach these papers should check it. It would weaken the B-gap further.

## 4. What, if anything, is new

1. **The listening-phase, content-specific readiness display with a frozen, black-box LM.** The readiness display is y^T = Σ w_i m_φ(e_i), where m_φ is human pre-onset faces fitted per act embedding and the drafts are proposed by Claude. I found no domain method with it.
   - It belongs to sketch-action-readiness, not to the bottleneck, and it works in the bypass.
   - Under B it is the part that could count, if M shows the human signal and the agent's face then forecasts its own words above the controls (T3).
   - Under A it is t-predictability or active inference in a new key space.
2. **The bottleneck placed after the ledger and without the echo.** This is a placement choice, a new key space (Q9). Its claimed consequence, P2, reduces to post-processing, the project had it already (r1, Claim L), and as stated it does not hold, because the ledger bounds copy slopes, not magnitudes.
3. **The full-plan shadow.** It makes the ledger see the face-side loop through the agent's own words (L11, face side). This is useful engineering, and it costs a second set of Claude calls on the subscription. It is not a mechanism.
4. **M itself** (M1–M3, with partner residualisation and the listed controls) is a new and cheap measurement, worth running whatever happens to this candidate. It tells whether *any* face-to-words design, including the common-cause bypass, has signal on Seamless.

**Recommended revisions before any hand-off:**
- restate P1 as a causal statement with the onset route excepted;
- withdraw P2's quantitative bound, or replace it with a real divergence bound (which needs noise, as in r1), and correct "no design in this project has had a bound on the words route";
- re-derive or drop P4 for the merged object;
- fix P5: with Q22, Ĵ's target must exclude the appraisal of his face, as sketch-commitment had it;
- remove P7's references to q_θ and C;
- add the bypass (`faceled.bottleneck = off`) as a control in M's follow-up T3, since it is the common-cause method that the bottleneck has to beat.
