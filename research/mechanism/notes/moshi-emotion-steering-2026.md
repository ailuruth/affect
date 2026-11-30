# Kuli 2026: emotion steering in full-duplex Moshi ("Steering Follows Geometry, Not Labels")

Kuli, P. (independent researcher). "Steering Follows Geometry, Not Labels: Emotion Directions in a Full-Duplex Speech Model." arXiv:2610.08887v1 [cs.CL], 6 Oct 2026. Accepted at the NeurIPS 2026 Workshop on Real-Time Conversational Agents (RTCA), Sydney (per the arXiv comments field). https://arxiv.org/abs/2610.08887

**What I read (2026-11-30):**
- **The arXiv abs page** (metadata, abstract, comments).
- **The v1 PDF, all 13 pages, as layout-preserving extracted text:** §1–7, Tables 1–11, Figures 1–2 (Figure 2's cosine values were read from the extracted text), Appendices A–D, including the code listings D.1–D.4.
- **The arXiv HTML (v1)** was downloaded but used only as a cross-check.
- **Not read:** the OpenReview page, and any audio or code release (none is linked in the paper).
- **Cited works:** I read the full text of Chang et al. 2026 (arXiv:2606.11386), which is summarised in the relevance section. For F-Actor (2601.11329) I read only the method, the instruction-following results and Table 2. For EmoSteer-TTS (2508.03543), Du et al. (2606.01479), Wang et al. (2607.00946) and JoyAI-Talker (2608.01119) I read only the abstracts.

## The intervention (exact)

**What is steered:** emotion in delivery, meaning the emotion2vec label of the output speech, for four ESD emotions: angry, happy, sad and surprise. Timing, turn-taking and backchannels are not targets. Content is held fixed in one mode and left free in the other (see below).

**Model:** Moshi, `kyutai/moshika-pytorch-q8` (the int8 release). It is frozen, uses the Mimi codec at 12.5 Hz, and has a 32-layer temporal transformer with d = 4096.

**Deriving the vectors (§3.1, D.2). Emotion labels are used.**
- Real ESD recordings (800 clips per emotion, 10 speakers, English half) are written into Moshi's own output codebooks, replacing what the depformer would emit. The transcript is forced through the inner-monologue text stream.
- The residual stream is read over "the last few frames before the override ends" and averaged over frames and clips.
- Direction per layer: v_l = mean(h_l | e) − mean(h_l | neutral), then unit-normalised. This is a plain mean difference against the *labelled* neutral class.

**Injection (§3.2, D.1).**
- At every frame from speech onset, a vector is added to the output of temporal-transformer layers **0, 8 and 24**: α · w(l) · r_l · v̂_l.
  - r_l is the layer's median residual norm, so α is relative to the activations.
  - w(l) = 1 − l/31, so deeper layers get less.
  - α = 0.30 throughout.
- Implementation: a forward hook adds a per-layer [batch, 4096] tensor, `out + deltas[l][:, None, :]`.
- The depformer, the codec and the other 29 layers are untouched.
- The choice was made in preliminary work: strength peaks at α = 0.30 and "falls away past it as intelligibility degrades faster than the emotion improves". Spreading the vector across layers 0, 8 and 24 beat concentrating it at single layers.

**Can the signal vary over time?**
- In the experiments the vector is constant: a fixed α from speech onset for the whole clip.
- The hook takes a per-frame tensor (`deltas`), so the mechanism *permits* frame-by-frame variation, but no time-varying schedule is tested.
- The paper does not test switching emotion mid-conversation.

**Generation modes (§4).**
- **Forced text:** all 720 Harvard sentences are forced through the inner monologue, so only delivery varies.
- **Free duplex:** Moshi hears an emotional ESD utterance and answers in its own words, 50 clips × 5 input emotions.

**Shared-component removal (§5.5, D.4).**
- s_l is the first right singular vector of the four unit-normalised directions stacked as a 4 × 4096 matrix.
- The ablated direction is v_{e,l}(β) = v_{e,l} − (1 − β)(v_{e,l}ᵀ s_l) s_l, with β ∈ {1, 0.5, 0.25, 0}. It is re-normalised before injection.

**Evaluation protocol.**
- emotion2vec+ large gives emotion probabilities and embeddings. Scoring uses only clips with ≥ 1.5 s of voiced audio, because emotion2vec reads silence as sad.
- Whisper large-v3 gives WER: against the forced sentence in forced-text mode, and against the model's own inner monologue in duplex mode.
- The "ceiling" is the classifier's mean score on real ESD speech of that emotion.
- Similarity is a mean-centred cosine to real-speech centroids.
- Controls: four random directions at the same norm.
- **Not used:** Full-Duplex-Bench, any turn-taking or latency metric, a speaker-similarity or voice metric, and any human listening test.

## Numbers

**Probe (Table 1).** Emotion is linearly decodable from the residual stream (5-fold, speaker-disjoint, PCA-30 logistic regression).
- All five classes: 0.603 at L8 (chance 0.20).
- Angry / happy / surprise: 0.661 at L8 and 0.678 at L24 (chance 0.333).
- Sad vs neutral: 0.758 at L8.
- L0 is weakest throughout.

**Steering, forced text (Table 2; 720 sentences).** Columns: P(target), share of the real-speech ceiling, arg-max share, strongest rival, WER (unsteered WER = 24.3%).

| Emotion | P(target) | % of ceiling | arg-max share | Strongest rival | WER |
|---|---|---|---|---|---|
| angry | 0.177 | 25% | 18.3% | happy 0.328 | 32.2% |
| happy | 0.481 | 76% | 49.3% | surprise 0.276 | 61.8% |
| sad | 0.650 | 145% (overshoot; real sad scores 0.448) | 68.6% | — | 51.4% |
| surprise | 0.136 | 30% | 13.6% | happy 0.463 | 71.5% |

**Steering, free duplex (Table 2).** Unsteered WER against the model's own text = 10.7%.

| Emotion | P(target) | % of ceiling | WER |
|---|---|---|---|
| angry | 0.189 | 26% | 13.5% |
| happy | 0.331 | 52% | 20.2% |
| sad | 0.313 | 70% | 23.5% |
| surprise | 0.143 | 31% | 35.6% |

- In both modes, angry and surprise are pulled toward *happy*.
- The two modes agree closely: angry reaches 25% vs 26% of ceiling, surprise 30% vs 31%.

**Random-vector control (Table 3; 240 sentences; same norm and hooks).**
- Random vectors: P(neutral) 0.526–0.601 against 0.599 unsteered, and WER 21.3–28.7% against 24.7% unsteered.
- The emotion vectors drive P(neutral) to 0.013–0.134.
- **So the WER cost is specific to the direction, not to the norm.**

**Side effect on timing and length (Table 3, App. B).**
- Steering *lengthens* the utterance. Voiced duration is 1.98 s unsteered against:
  - 2.32 s (angry);
  - 3.04 s (happy);
  - 3.59 s (sad);
  - 2.47 s (surprise).
- App. B gives the range as 1.91 → 2.30–3.58 s. The fuller-length steered clips are also why the voiced filter drops 8.1% of unsteered but only 0.3–1.4% of steered clips.
- In duplex mode the filter drops 58–71% of clips in every condition, because "the model often says little".

**Not an end-of-clip artefact (Table 5).** In the first 1.2 s alone:
- angry 0.122 against a happy rival of 0.241;
- surprise 0.125 against a happy rival of 0.376.

**Direction geometry (Fig. 2, layer 24).**
- Directions built from all 10 speakers: angry–happy 0.69, angry–surprise 0.78, happy–surprise 0.80; sad against the others 0.10–0.19.
- Directions built from disjoint speaker halves:
  - self-consistency: angry 0.65, happy 0.60, sad 0.73, surprise 0.81;
  - cross terms: angry–surprise 0.60, happy–surprise 0.59;
  - **self-vs-nearest-other margin:** angry +0.05, happy +0.01, surprise +0.24, sad +0.58.
- About a third of the apparent cross-emotion similarity is shared speaker identity.
- The shared component carries 61–64% of the squared singular value at layers 0, 8 and 24. |cos| to it is 0.89–0.94 for angry, happy and surprise, and 0.245 for sad.

**Shared-direction removal (Table 7 / Table 11; 240 sentences; unsteered WER 24.7%).**

| Emotion | β = 1 | β = 0.5 | β = 0.25 | β = 0 |
|---|---|---|---|---|
| angry: P(angry), rival happy | 0.184, 0.334; WER 32.2% | **0.288 (40% of ceiling)**, 0.162; WER **22.6%** | 0.119, 0.081; WER 15.3% | **0.016**, 0.040; WER 23.0% |
| happy: P(happy) | 0.503; WER 62.4% | 0.510 | 0.534 | 0.205; WER 73.5% |
| sad: P(sad) | 0.647; WER 46.9% | 0.644 | 0.658 | 0.701; WER 54.8% |
| surprise: P(surprise) | 0.139 | 0.044 | 0.043 | 0.031 |

- Angry: β = 0.5 is the best case, the only one where angry beats its rival and WER falls below baseline. At β = 0, angry falls below its unsteered rate.
- Happy: never beats its rival cleanly at β = 0, where the rival becomes sad.
- Sad: the control. It barely changes across β.
- Surprise: never beats its rival, and WER is 77.6–84.1% across the sweep.

**Codec bound (Tables 8–9).**
- Re-rendering a real recording through Moshi's output path (prime) keeps 40% of the recording's angry score, 85% of happy, 65% of sad and 77% of surprise. The lost probability goes mostly to *neutral*.
- Measured against that bound, steering reaches angry 56%, happy 85%, sad 138% and surprise 30%. "About half of angry's shortfall is the codec rather than the direction."
- In free continuation after release, 84–86% of clips fall below the voiced threshold.

## What could not be steered, and why

**Which emotions fail, and where the information sits.**
- Angry and surprise cannot be steered to their own labels. Happy is steered with heavy WER cost.
- The probe shows the information is present in the residual stream: 0.66–0.68 three-way accuracy against 0.333 chance. So the authors locate the failure "in the steering vectors instead of the representation".

**The explanation is geometric.**
- The mean-difference vectors of the three high-arousal emotions share one dominant component.
- A different emotion's direction agrees with a given emotion's direction almost as well as that emotion agrees with itself across speakers (margins +0.01 to +0.05).
- "Steering follows that geometry rather than the requested label." Only sad, whose direction stands apart (margin +0.58), is controlled as labelled.

**"The shared component across the three emotions cannot simply be projected away from all the emotions equally" (abstract, §5.5).**
- Removing it entirely "leaves nothing to steer with": angry drops to 0.016. So the shared component "carries the direction that makes angry sound angry"; it is "necessary rather than incidental".
- Keeping half of it rescues angry only. Surprise gets worse with every amount of removal.
- No mechanism is offered for surprise: it "remains unexplained".

**Part of the gap is the output path, not the direction.** The Mimi codec and re-render path discards prosodic extremes, especially anger (40% retained), moving probability to neutral. The authors say the codec "may be discarding the prosodic extremes to keep what it needs for intelligible reconstruction" (a hypothesis, not tested).

**Stated limitations:**
- one model (int8; bf16 untested), one corpus, one extraction point, one injection schedule;
- no human listening test;
- emotion2vec is used for both readouts, so they are not independent;
- SAE, LoRA and fine-tuning are unexplored;
- "we offer a diagnosis rather than a comprehensive method of delivery control."

## Relevance to the coupling problem

**This is the closest in-domain precedent for M5 question 2(ii)** (additive per-layer steering of a frozen duplex model's own prosody and emotion). It points toward M5's **"steering costs content"** branch:
- At the authors' best dose, every emotion except the one geometrically isolated direction is either off-target or costs 8–47 pp of WER on forced text.
- Random vectors at the same norm cost nothing. **So the cost comes from moving along a behaviourally meaningful direction, not from the perturbation's size.** M5 needs exactly that kind of matched-norm random control.

**Prosody steering leaks into timing and length.** Steered utterances are 17–81% longer in voiced duration. An additive "affect" write will not stay in its channel. M5 should read speaking share and turn length under the prosody vectors, not only under the timing vectors.

**Label-derived vectors are the wrong instrument for a continuous learned state.**
- Vectors built from categorical labels against neutral collapse onto a shared arousal-like axis.
- The paper's "generation-free check" can be run on MiniCPM-o before any audio is generated: build each direction from disjoint speaker halves, compare self-consistency against the cosine to the nearest other direction, and read the margin.
- For our state, the analogue is to derive directions from contrasts along the state's own axes (e.g. arousal high vs low) and check that the margins between axes are large.
- The large sad margin (+0.58) and the shared high-arousal component suggest Moshi's residual stream carries roughly an arousal axis plus a weaker valence-like distinction. That is general reasoning from their numbers, not a claim the paper makes.

**Output-path ceiling.**
- Moshi's codec bottleneck has a counterpart in MiniCPM-o: backbone hidden state → MLP → a ~0.3B speech-token decoder → flow-matching vocoder conditioned on a reference voice (minicpm-o-4-5-2026-report.md).
- M5 should measure the same "prime/re-render" bound for MiniCPM-o's speech path before scoring steering against real speech.
- Wang et al. 2026 (2607.00946, abstract only) report that in hybrid TTS the speech-LM module offers a cleaner, speaker-disentangled emotion subspace than the flow-matching module. That favours writing at the backbone or speech-decoder input rather than at the vocoder.

**Voice cost is unmeasured here.** About a third of the cross-emotion cosine is speaker identity, so label-mean vectors carry speaker information. The voice-drift risk is real but unquantified, and M5's speaker-embedding cosine readout is needed.

**Time variation is untested.** The only in-domain evidence for time-varying additive steering in a duplex model is Chang et al. 2026 (below).

**Cited work that steers duplex timing from an external signal: Chang, Chang, Liu & Glass 2026** ("Overcoming State Inertia in Full-Duplex Spoken Language Models via Activation Steering", arXiv:2606.11386; full text read).
- **The vector:** a "perception vector" μ_{g→p}, the difference between mean hidden states at perception-dominant and generation-dominant timesteps. Timesteps are classified by logit-lens affinities averaged over layers 12–24 and thresholded. *No labels*; it is a mean difference between internally defined states.
- **The injection:** added at **one layer** (23 for PersonaPlex and Moshi, 26 for Raon) with α = 5.5 (1.2 for Raon). It starts at an energy-detected interruption onset and **decays linearly to zero over ΔT = 3 frames (~240 ms)**. This is a time-varying, event-triggered external signal.
- **Results on their Zero-Buffer Benchmark** (correctness / initial-word occurrence rate):

  | Model | No interruption | Interruption | Interruption + steering |
  |---|---|---|---|
  | PersonaPlex | — | 0.28 / 0.40 | 0.45 / 0.72 |
  | Moshi | 0.43 / 0.67 | 0.22 / 0.29 | 0.34 / 0.64 |

- **Full-Duplex-Bench v1 user-interruption score (1–5), with vs without steering, all within SE:**
  - PersonaPlex 3.34 → 3.41;
  - Moshi 3.45 → 3.36;
  - Raon 2.41 → 2.41.
- **Longer spans reduce performance.** Random false triggers degrade response quality "gradually" as they become more frequent.
- **Limits:** it steers listening state and comprehension, not turn latency or speaking share, and no speaking-rate or latency change is reported. So it shows that a brief, event-locked push along an internal listen/speak axis is cheap. It does not show that a sustained offset can move timing.

**Other cited work, read in part:**
- **F-Actor** (2601.11329; method and Table 2 read) controls backchannel and interruption *counts* through a text instruction prefix on a fine-tuned LLM. The instructed-vs-generated correlation is r = 0.54 for backchannels and 0.25 for interruptions. That is trained conditioning, not steering of a frozen model.
- **JoyAI-Talker** (abstract only) controls delivery through natural-language instructions to a trained Talker, and uses a separate gating engine for turns.

## Sources

- https://arxiv.org/abs/2610.08887 (abs page, read 2026-11-30)
- https://arxiv.org/pdf/2610.08887 (v1 PDF, read in full)
- https://arxiv.org/html/2610.08887v1 (cross-check)
- https://arxiv.org/abs/2606.11386 and https://arxiv.org/pdf/2606.11386: Chang et al. 2026, read in full, including Appendices F, H and I.
- https://arxiv.org/abs/2601.11329 and the PDF: F-Actor, §4–7.2 and Table 2 read.
- https://arxiv.org/abs/2607.00946, https://arxiv.org/abs/2606.01479, https://arxiv.org/abs/2508.03543, https://arxiv.org/abs/2608.01119: abstracts only.
- Local: research/mechanism/notes/minicpm-o-4-5-2026-report.md (MiniCPM-o speech path); research/mechanism/measurements/coupling-pretest.md (M5).
