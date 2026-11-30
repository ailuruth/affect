# Critique of cascade round 1 (2026-12-01)

An independent critic (a subagent that did not write the design) reviewed cascade-round-1.md and searched arXiv and the web. This file records the critique faithfully, condensed.

## Verdicts

- **A: a recombination as written.** It counts as "new pending measurement" only after the changes below:
  - s_k is one additive log-hazard shift per channel, which is a logit bias;
  - the move classes are hand-picked;
  - the form step is a softmax classifier with the state concatenated into the query, which is the excluded "single linear injection".
- **B: a recombination.** It is Ortega-style speaker and listener slots made sequential, on a swap-equivariant VAP. It carries copy risk.
- **C: a component.** It is the Forgetting Transformer's decay with a new driver.
- **The style-vector tone route should be withdrawn.**

## Prior work not cited

- RTNet (Roddy & Harte, ACL 2020): response-conditioned per-frame hazards.
- Masuda et al. (1205.5109): person-specific Hawkes processes in conversation.
- Ortega 2023: bilinear and NTN listener×speaker codes.
- RESPOND (2603.21682): designer dials for backchannel intensity and turn claim.
- SEMAINE/SAL (Bevacqua et al., JMUI 2012): an agent's mental state plus personality select backchannel frequency and type, hand-mapped.
- Chowdhury (SIGDIAL 2026): an LGSSM latent conversational state.
- DIM (2403.09069) and L2L: VQ listener-motion banks.
- Ohnaka (2611.09057): response-bank retrieval.

**The empty cell still holds:** no learned, time-varying, label-free agent state sets hazards and form.

## What would make A count

- **Make the uptake content-dependent attention.** Each projected opportunity becomes a token carrying its content: his utterance end with its words, his laugh, his question. The agent's partner-free needs query those tokens. Intensities are normalised across opportunities and moves as competing risks. The result is a marked point process whose intensity is attention-weighted.
- **Then, under reading B, all four of these:**
  - (i) a measured residual that is time-varying, within-person and content-dependent;
  - (ii) the **engine's** partner-free state predicts that residual on held-out people;
  - (iii) A beats each of these on held-out people, with VAP-protocol and FDB scores holding:
    - the population model with long own-channel context;
    - a FiLM code;
    - a per-session code;
    - an RTNet-style hazard;
    - **its own scalar-per-channel ablation**;
  - (iv) lesion and steering tests on the state move uptake and form as predicted.

## Soundness

1. **Identifiability.**
   - The per-person latents absorb exactly the variance claimed for the state, and they are absent at runtime. If the engine state explains little (D134 R² 0.0017), W ≈ 0.
   - §5 Q2 tests a behaviour-inferred latent, not the engine's state.
   - λ^pop already sees her own channel over a 20-s context, so the decomposition is unidentified without centring s per person and a stated horizon.
   - "Learning by living from own acts" breaks K4, because the acts are H-influenced. Use shadow acts or B_T, single-step. The shadow is valid only until its timing diverges (K3).
2. **Hazards are undefined.**
   - VAP gives a 256-way joint projection; MaAI's heads give window probabilities. Firing on them every frame overcounts.
   - The fix: per-frame onset heads trained by discrete-time survival likelihood, with at-risk masking, learned refractory history and learned competing-risk arbitration.
   - The §14 backchannel definition looks into the future, so it is a data definition, not a runtime class.
   - D127 face-derived laugh onsets are a weak target, and the data has no audio.
   - Facial-reaction opportunities would need face input to the turn model, which is an R-route.
3. **Form.**
   - A convex combination of texts is undefined, and averaged faces blur.
   - Verbatim faces are the data-driven avatar the brief rejects: values must be in the agent's own body coordinates.
   - A bank of short replies lets the engine write content. Restrict it to non-propositional vocalisations; Claude writes the words.
   - Route H through temperature amplifies copy-ward modes.
   - **Kokoro's style vector was already rejected** (li-2023-styletts-2.md design (c)). The build renders per-channel prosody targets through WORLD or Kokoro's internal F0, energy and durations; keep that, with the ledger on targets. A second synthesis is not cheap: Kokoro's real-time factor is about 0.6, about 2.5 s per sentence.
4. **His raw prosody in the turn model is a copy route.** His rate and pauses set λ^pop, which sets the agent's latency and rate. The build core's S50 guarded against this, and the cascade removes the guard.
   - Measure the route's toward-copy slope per timing channel offline, give it a c_k, and count it in K1.
   - For rare event channels use a divergence bound. The point-process KL ∫λ(h·e^h − e^h + 1)dt is exact.
   - Count the K8 loops, and bound H's effect on words through timing.
5. **Rules.**
   - Proportional hazards and opportunities are general learning biases. Fixed taxonomy boundaries, hand arbitration and refractory constants would be rules.
   - No online adaptation from his reactions.
   - D127 and GLARE detectors score only, never train.
6. **B and C.**
   - B's cross term learns similarity (copy), and suffers a train–runtime shift.
   - C's slope is a state-set gain on route R, to be counted under K1, and checked against K5.
7. **§5 must add:**
   - (a) a long-own-context baseline;
   - (b) a split into a partner-driven (entrainment) part and a partner-free part, of which only the latter is A's target;
   - (c) **Q3: does the engine's partner-free state, run on her inputs, predict the partner-free residual?**
   - (d) a turn model that never saw Seamless test people;
   - (e) power;
   - (f) distributional form metrics;
   - (g) a sealed protocol;
   - (h) the operator's ruling on raw audio for the cloud.

## The 13 fixes (as listed by the critic)

1. Uptake as content-dependent attention over opportunity tokens, with a scalar-per-channel ablation as a required baseline.
2. Survival-likelihood onset hazards with learned competing risks.
3. §5's additions, with Q3 decisive.
4. Centring and a stated horizon.
5. Relationship code and online terms learned from shadow acts or B_T, single-step.
6. Measure the R-route timing slope, assign c_k, and use divergence bounds for event channels.
7. A per-channel, sign-flippable h_k; drop the temperature route.
8. Form in the agent's own body coordinates; vocalisations only.
9. Withdraw the style-vector tone; use per-channel targets.
10. No laugh hazard trained on D127.
11. Drop B, or test its cross term with a slope bound.
12. C counted as an R-route gain.
13. Cite the prior work above.
