# Candidate 4: face-led speech (one plan; the face shows it first, and the words may follow only what the face showed)

Status: **drafted** (2026-11-29). Not yet critiqued. A first measurement, not a build, is proposed as the hand-off (lesson L19).

Built from two independent sketches written under sketch-brief-v2.md without seeing each other: [sketch-action-readiness.md](sketch-action-readiness.md) and [sketch-commitment.md](sketch-commitment.md). Both converged on the same principle (face and words as one act, the face leading) and proposed the same first measurement. Where this file differs from them, this file holds. Full derivations stay in the sketches.

Read for it (by the sketch authors, in the original):
- Koh et al. 2020, concept bottleneck models (arXiv 2007.04612, §2–3, §6);
- Mahinpei et al. 2021 (arXiv 2106.13314, §3, leakage);
- Lyu et al. 2023, faithful chain of thought (arXiv 2301.13379);
- Lee, Cho & Kiela 2019, language drift (arXiv 1909.04499);
- Cao et al. 2018 (arXiv 1804.03980, §2.2);
- Da Costa et al. 2020, active inference (arXiv 2001.07203, §6.1–6.2);
- Friston, Mattout & Kilner 2011 (PMC3491875);
- FurChat (arXiv 2308.15214, §3.3–3.4);
- AffAdapt (arXiv 2608.22702, §2–3);
- Seamless Interaction (arXiv 2506.22554, §4.5).

From repository notes: nota-2021 (53 % of question frowns start before the question, median −267 ms), levinson-torreira-2015 (replies planned during the other's turn), lew-2023 (SMC steering without logits), mac-m3-measured-dyad-facts (nods ×1.97 around own yes-words, shakes ×4.15 around no-words; articulation dominates the speaking face).

Not reached: SAIBA/BML (Kopp et al. 2006), Dragan et al. 2013 (legibility), Frank 1988.

---

## 0. The bottleneck it answers

known-failures.md row 7: **no causal link between language and face.** In every listener or dyadic face model the words come from a separate, frozen speech model that never sees the face. In LLM-tagged avatars the face is triggered after the reply exists (FurChat §3.4: "after receiving the response"; AffAdapt §2: affect "sent just before the reply audio", with admitted "occasional mismatches"). In the build core, Claude's words are chosen from private state and reach the face only through Λ_V(own) in the gates.

Row 7 is documented only qualitatively. **The first hand-off is the measurement that would establish it** (§6, M). Nothing below is claimed before that measurement.

## 1. Plain-language intuition

People show what they are about to do before they do it. The brow lowers before a question, the head starts to shake before a "no", the face settles before a reply that agrees. Between that movement and the words there is one plan.

In this core:
1. The agent's state is a **readiness**: a weighted set of things it might say next.
2. Its face shows the beginning of what it is ready to say: a mixture of how people's faces move just before saying such things, learned from recorded conversations.
3. When it speaks, the words are chosen among Claude's drafts by **how well they complete the face it has been showing**, read the way people read faces.
4. Its inner state may reach its words **only through its own visible face**.

Three things follow:
- **Honest face.** Any change of feeling that changes what it will say shows on its face first. What it then says keeps to what the face showed.
- **The face's safety bound covers the words.** Anything his face does to the agent's words must first appear on the agent's own face, where the per-expression limits and the ledger already hold. The words route, which no earlier design could count (L11), inherits the face's bound.
- **The same state drives face, voice and what Claude says,** without Claude ever being told the state: Claude's words are selected to match the agent's own face.

## 2. The object

**Clocks.** Sensors at 10 Hz; the plan at 2 Hz and on each ASR partial; the face at 30 Hz (interpolated).

**Spaces.**
- **Own motor space Y** = 17 AUs, head pitch, yaw and roll, gaze (2), laugh, breath, and phrase prosody (F0 level, energy, rate). Head and gaze are present only while D95 allows them; prosody goes through innate synergy rows until voice features exist offline.
- **Act space E** = ℝ^128: the frozen sentence-encoder embedding of an utterance's opening words and of the whole utterance (a sensor, as in the build core's boundary).

**Typing (ground up; L20).** Kept from the build core: the sensors, the outputs, the fast echo gear e (the given capped partial mimicry), the per-expression ceilings c_k and the shadow ledger. Nothing else: no 𝓜, no care, no Π̃, no gates.

| Sector | Holds | May read | May not read |
|---|---|---|---|
| **P, private** | body b (innate, satiable: energy, arousal load, aversive load, contact, information, pending tension); a small latent z (GRU, 64-d) | his words with their times (ASR, normalised, no laugh or face markers); the agent's own words heard; elapsed time; **and his read face, through the agent's own appraisal (Q22)** | — |
| **R, readiness** | particles {(e_i, w_i)}, i = 0…N; i = 0 is "keep listening" | P; drafts' embeddings | his face directly |
| **D, display** | the plan display y^T | R only | everything else |
| **A, acts** | the frozen decoders and the draft selector | **only the public reading r of the agent's own rendered, non-echo face**, and the shared transcript X | P, R, his face |

The decisive row is A. The agent's words and its speaking onset are chosen from r and X only.

**Pre-act motor model** m_φ(e, τ) ∈ Y, with variance s_φ, for τ ∈ [−3, +1.5] s. It is fitted offline on Seamless (person-disjoint, no labels): for each utterance u by person p with onset t_u, the target is p's face at t_u + τ minus p's own 20-s baseline. Jaw and lip channels at τ > 0 are left to visemes. During listening (τ < 0 while the partner speaks), the target uses p's **partner-residualised** face y_⊥: p's face minus its linear prediction from the partner's face at lags 0–3 s (fitted on train). So mimicry is not counted as a preview of one's own words.

**Readiness.** Particles e_i: 16 samples from a population next-utterance model q_pop(e | X) (fitted on Seamless transcripts), plus Claude drafts as they arrive (forks on his partial turn, at most 2 per turn, and 3 at the predicted turn end). Weights:

  w_i ∝ q_pop(e_i | X)^α · exp(β Ĵ_i(b, z)),

- Ĵ_i is the agent's own predicted body change if it says e_i: a forward model learned on the agent's own body only (L5);
- the null weight w_0 comes from an onset hazard on X (silence, syntactic completion; T only).

**Plan display.** Before onset, y^T(t) = Σ_{i≥1} w_i m_φ(e_i, −δ_t), with δ_t the planned onset lead. From onset, m_φ(e*, t − t_on) for the executed act, plus visemes. Rendered face:

  y = Ledger(sat(y^T + y_reflex + e)),

where y_reflex holds the innate newborn rows of the body and e is the given echo gear.

**Public reading.** r_t = R(y_{t−W:t} − e_{t−W:t}), W = 10 s: the rendered face *after* the ledger, minus the echo's contribution, low-passed at 1 Hz, sampled at 1 Hz and quantised per channel at a visibility step. It is what a person could see of the agent's non-echo face.

**Act decoder** F(e | X, r): Gaussian in E with mean μ(X) + M(X) r, fitted offline on Seamless. It encodes how a person's own residualised face before speaking foretells that person's own next utterance. It is frozen.

**Words and onset.**
- The draft is chosen as w* ~ softmax_j(γ log F(e(d_j) | X, r_t)).
- Snippets: the 3 past spans of the agent's own utterances whose embeddings best match M(X) r_t.
- The onset is drawn from the hazard, shifted by at most ±0.6 s by the agent's reading of whether his face previews more speech (m_φ run on his residualised face). This is the one F input to timing, and it is counted.

Claude sees the approved constant instruction, the transcript and the snippets: never a state value.

**Objective.** J = E Σ_t 𝒟(b_t), the agent's own satiable body cost. Credit flows along the path P → R → y → r → (draft, onset) → own words heard → b, with his later words held at their recorded values (do-intervention). Nothing in J reads his face, smiles, attention or time.

## 3. Properties, each with an argument

**P1 (sufficiency: the face is the only channel to the words).** (b, z, R) ⊥ (w*, onset, snippets) | (X, r, Claude's noise).
- *Argument:* the act sector A reads only X and r (the read table). ∎
- *Implementation check:* clamp r and perturb P; the selected draft from a fixed draft pool must not change (T1a).

**P2 (the face's bound covers the words).** Let Δ denote the partner-caused part: factual minus the shadow run with his face neutral.
- The partner-caused part of the agent's draft selection and snippet choice is a function of Δr only.
- Δr = R(Δy − Δe) is the ledger-bounded, partner-caused part of the rendered non-echo face.
- So, with L_F the Lipschitz constant of log F in r, the partner-caused shift in selection log-odds is bounded by γ L_F ‖R(Δy − Δe)‖, which is bounded by the per-expression ceilings that bound Δy.
- *Argument:* P1 plus the shadow construction. The shadow computes its own y and r from its own (neutral-partner) inputs, and X is identical in both runs only up to the agent's own words. Those words are themselves selected from r, so the difference propagates only through Δr. ∎ (by induction over turns)
- **This closes L11 for this core:** the route his face → private state → words → his replies → … is no longer invisible. Every step from his face to the agent's words passes through the agent's own face, where the ledger already sees it.
- *Remaining:* the onset shift (≤ 0.6 s) and his replies to the agent's words, which are his and out of scope (as in the build core).

**P3 (the face leads the words, at human lead times).**
- I(y_{[t_on−2 s, t_on)} ; e(w*) | X) > 0 whenever the readiness has more than one live particle.
- Its size is bounded above by what F can decode, which is what human faces foretell (M).
- *Argument:* y^T is a mixture over particles, and the selection weights favour drafts near the high-w particles' m_φ.

**P4 (show to speak; why the face becomes expressive).** Remove the bottleneck (select drafts from Ĵ directly). Then the learned part of the display gets no gradient from J, and the face falls back to the innate rows.
- With the bottleneck, displaying is the agent's only way to reach its words, so learning shapes the face.
- **Derived ablation prediction:** the bottleneck is what makes the face expressive beyond reflexes (T2a).

**P5 (Principle 6).** No term of J or of any weight reads his face, smiles, attention or time. His words enter credit only as recorded disturbances (do-intervention), so there is no gradient toward eliciting them.

**P6 (Q22 kept).** His face reaches the private state through the agent's own appraisal, so strong expressions come from both words and face. It reaches the words only by first showing on the agent's own face (P2). Reading him through its own body: m_φ run on his residualised face gives what a body like the agent's, showing this, is about to say. That reading enters P as knowing, and the onset shift as the one counted timing route.

**P7 (time scales).**
- 0.1–3 s: preview and the fast echo.
- A turn: readiness.
- Minutes to hours: the body and the GRU latent.
- Days: the agent's own self-model adapter (its character), fitted nightly on its own acts, with the commitment term removed from the targets.

## 4. Novelty

**Reading A: not new.** Each part exists elsewhere:
- *P1:* the concept-bottleneck pattern (Koh §3: "relies on the input entirely through the bottleneck"), with a frozen receiver as in faithful chain of thought and in language-drift countermeasures.
- *The display:* an active-inference model average over policies (Da Costa eq. 12).
- *Reading him:* action understanding through one's own model (Friston 2011).
- *Draft selection:* one-block SMC (Lew 2023).

**Reading B: new pending M.** No method used for this problem has the agent's face, while it listens, carry information about its own words before they are written, or makes those words follow the face. The structural reasons:
- in listener models the LM never sees the face;
- in tagged avatars the face follows the text;
- in common-cause emotion engines both come from a low-dimensional state and nothing makes the words complete the face.

No design in this project has had a bound on the words route; P2 gives one by construction. B's second condition, a measured bottleneck, is M.

**What is the design's own, beyond the sketches:** P2, the transfer of the face's safety bound to the words. It holds because r reads the rendered face *after* the ledger and *without* the echo.

## 5. How it fits

- **Replaces:** the build core's draft choice R18′ and snippet key (both read private state), and its turn hazard's F inputs.
- **Keeps:** the sensors, the echo gear, the ceilings, the ledger, Claude's three forks and the approved text.
- **The body** is its own small satiable body, not the build core's care and drives. A later merge with the build core's body must re-check L16.
- **Switches:** `faceled.enabled`, `faceled.bottleneck ∈ {on, off}` (off: select by Ĵ directly), `faceled.residualise ∈ {on, off}`, `faceled.echo_in_r ∈ {off, on}`, `faceled.partial_forks ∈ {0, 2}`.
- **Budget.**
  - m_φ: an MLP of about 0.3 M parameters.
  - F: two small heads.
  - 16 particles × 35 time steps of m_φ per 0.5 s: under 2 ms.
  - At most 5 Claude calls per turn (2 partial and 3 final), against 3 in the build core.

## 6. The first measurement (M), and the tests after it

**M, does a person's own face foretell their own next words?** Held-out Seamless, person-disjoint; this is the hand-off.
- **M1, speaker preview.** At each utterance onset, choose the true utterance among 8 by the same speaker in the same conversation. Score by m_φ's likelihood of the face in [−1.5, 0) s plus q_pop; report the gain in bits per utterance over q_pop alone.
- **M2, listener preview.** The same, with the window [−3, −0.5] s before the listener's own onset while the partner still speaks, using only frames where the listener is silent, on the residualised face y_⊥.
- **M3, mimicry is not commitment.** In M2, the gain from y_⊥ against the gain from the mimicking part y_∥.
- **Controls standing for existing methods:**
  - context only (listener models, common-cause engines);
  - the face window [0, 1.5] s after onset (talking heads);
  - the same person's face from another onset in the same conversation (style and session mood);
  - the speaker's face instead of the listener's (shared context);
  - mouth channels dropped (articulatory preparation);
  - the scripted-scenario prompt as a covariate (improvised sessions).
- **Predictions:**
  - M1 > M2 > 0, with confidence intervals over people that exclude the other-onset surrogate;
  - in M2, the largest gains on head pitch and yaw and the brow;
  - M3: gain(y_⊥) ≥ 2 × gain(y_∥).
- **Failure:**
  - if M2's interval includes the surrogate, there is no listener-phase claim;
  - if M1's does too, the candidate has no reason to exist on these data and is dropped;
  - if M3 fails, residualising contradicts human data, and the echo exclusion from r is re-examined.

**After M, if it passes (not part of the first hand-off):**
- T1, steering and leakage: (a) P1 by clamping; (b) an independently fitted decoder recovers at least 0.8 of F's gain on the agent's own faces, else steganography.
- T2, lesions: (a) bypass the bottleneck, and the learned display variance falls to the innate level (P4); (b) partner swap leaves words unchanged except through Δr (P2).
- T3, coupling: the agent's face foretells its own words at least as well as people's faces foretell theirs.
- T4, Claude swap.

## 7. Weak points (author's, before critique)

1. **Narrow channel.** At most log K nats per turn from selection, and only as much as human faces foretell. The design trades influence for honesty.
2. **Leakage** (Mahinpei §3): the agent may learn face micro-patterns only its own frozen F reads. T1b tests it.
3. **The echo is visible but uncommitted.** The user sees y including e and cannot tell which parts bind. M3 asks whether humans have the same split.
4. **P2 assumes the shadow runs the whole plan**, particles and drafts included. Otherwise Δr is not computed: two plan pipelines, and a second set of Claude forks for the shadow, or replay of the factual drafts under the shadow's weights (cheaper, and exact for selection among a fixed pool). This needs checking.
5. **Tempo.** The plan updates on ASR partials, so his speaking rate changes how often y^T moves. That is a tempo route into y (and so into r); it is counted by the ledger only as far as it moves level slopes.
6. **Seamless has no audio features**, so prosodic previews cannot be fitted offline.
7. **Rumination through hearing its own words:** P reads own words heard; the fixed points of P → R → y → r → w* → P should be measured.
8. **Forks on partial turns** cost calls, and need a fixed text the operator approves (Q36).

---

## Critiques and answer (recorded 2026-11-29T21:31:18Z)

Two independent critics who did not write the design:
- [critique-face-led-speech-novelty.md](critique-face-led-speech-novelty.md) (novelty, under readings A and B);
- [critique-face-led-speech-failures.md](critique-face-led-speech-failures.md) (concrete failures; its numbers come from a scratch numpy check that runs the repository's ledger function unchanged on synthetic streams: algebra, not evidence).

**Findings accepted.**

1. **P2 is false as a bound, and not new.**
   - The ledger limits only the toward-copy slope of each channel against his same channel. It is one-sided, attenuate-only and skipped below its floor. It does not limit the size of the partner-caused change, so it gives nothing that survives post-processing.
   - Counter-cases:
     - a display moving away from him passes untouched (slope −0.58, 0 frames changed);
     - a route from his smile to the agent's inner brow keeps 82 % of its size;
     - F reads the brow and switches the words completely.
   - Quantisation in r is a step function.
   - After the first divergent draft the factual and shadow transcripts differ, and the induction shows dependence, not a bound.
   - The onset reads his face directly.
   - Revision 1 of the build core already treated draft choice and snippets as post-processing of a sanitised release, with a privacy-style bound (Claim L, ε_L(2) = 0.116). So "no design has had a bound on the words route" was wrong.
2. **The shadow P2 needs cannot be run.** After the first divergence its transcript pairs words never spoken with his real replies, so the ledger would police a fictional difference.
3. **Principle 6 broken (P5 false).**
   - His face writes the body (Q22), and Ĵ is fitted on that body with his reactions in its target. Readiness therefore favours acts his smiles reward: L18.
   - The merge also dropped the sketch's cap on relief from hearing its own warm words.
4. **An uncapped whole-display route** runs from his face through appraisal → the GRU latent → the weights → the plan display, at minutes to hours, beyond the 300-s scan.
   - Weight concentration acts as a ×3.5 amplitude dial (L13).
   - β is one scalar for every channel (Q18).
5. **r carries the echo with its sign flipped** at the AU floor and under attenuation: slope −0.28, and −0.56 at the floor.
6. **Mimicry carried by content in m_φ.** Residualisation is only linear at 0–3 s, so a route from his words to the agent's face exists with no cap like L_d's 0.45.
7. **The capability does not need the bottleneck.** With the bypass, the face still previews and the words still follow Ĵ, which also shapes the weights: a content-rich common-cause engine, which already answers row 7.
   - P4 and T2a were derived for a learned display that the merge removed.
   - P7 names objects §2 does not define.
8. **The selection principle exists.** Words chosen as an observer model's expected completion of the shown face is Fisac et al.'s t-predictability (2016/2018 §2). The leakage test mirrors Roger & Greenblatt 2023.
9. **Q29.** The ±0.6 s onset shift, with its direction, is a hand-written turn-taking rule.
10. **Not at the centre.** No place where emotion forms, the voice is innate rows, and living never changes the expressions. It is an interface layer between Claude and the face.
11. **M is not ready.**
    - Its scoring counts context twice.
    - M1's window is mostly articulation.
    - Distractors leak type, length and phase.
    - Yes/no nods and shakes alone give 0.02–0.09 bits.
    - The 1-Hz runtime reading cannot use the 10-Hz cues M scores.
    - M3 is degenerate.
    - It has no minimum effect size.
    - A pass shows a human regularity, none of P1–P7.
    - The required changes are listed in the failures critique §4.4.

**Answer: dropped.**
- The design's own contribution (P2) is false and not new.
- The preview capability survives without the bottleneck, so the bottleneck has no reason to exist beyond the project's own lesson L11.
- It reopens Principle 6.

**What survives.**
- The readiness display: the face previewing candidate acts (from the action-readiness sketch), a component for a future core.
- M, corrected as the failures critique §4.4 says. Do a person's own face movements before speaking foretell what they say, beyond a strong text model, polarity cues and matched distractors? It is an open human question any face–words core depends on. It is not handed off now, because it belongs to no surviving candidate (see report 4).

**Lessons (L21–L24).**
- **L21.** The ledger is a one-sided copy-slope bound, not a bound on the size of the partner-caused part. No route bound can be inherited from it by post-processing. A bound on a non-face route needs a divergence-type (privacy-style) bound, as revision 1's Claim L had.
- **L22.** The shadow run cannot be extended past the point where the agent's own words diverge: the counterfactual conversation is fictional. Any property that needs the shadow beyond that point is unsound.
- **L23.** Any scorer fitted on a body that his face writes (Q22) carries his approval into selection. Scorers must be fitted on the shadow's body, or on a body sector his face cannot write.
- **L24.** "Act so that an observer can predict the rest" is Fisac's t-predictability. Legibility-style selection is not a new principle.
