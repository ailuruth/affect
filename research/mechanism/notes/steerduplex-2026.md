# Tyagi, Selvakumar et al. 2026: SteerDuplex, steerable duplex speech dialogue models

Tyagi, U., Selvakumar, R., Gosai, A., Kumar, S., Barhate, N., Sagar, I., Li, S., Bavare, M., Quigley, D., Tapia Carrillo, F., Patron E, J. M., Macías Gutiérrez, D., Song, P., Duraiswami, R., Manocha, D. & He, Y. (Scale AI; University of Maryland). "SteerDuplex: Steerable Duplex Speech Dialogue Models." arXiv:2609.12623v1 [cs.AI], 11 Sep 2026. 24 pages. https://arxiv.org/abs/2609.12623

**What I read (2026-11-30):**
- **The arXiv abs page.**
- **The v1 PDF, all 24 pages, as layout-preserving extracted text:** §1–9; Figures 1–7, from their extracted labels and values; Tables 1–15; Appendices A–H, including the prompts, judge templates and SteerBench construction.
- **The arXiv HTML (v1)**, used to cross-check the takeover-latency sentence.
- **Not read:** the GitHub repository (Utkarsh4430/SteerDuplex), any released checkpoint, and SteerBench audio. The paper says code, benchmark and checkpoints will be released "upon acceptance".
- **Cited works:** F-Actor (2601.11329), method and results read in part; PersonaPlex, already in notes/personaplex-2026.md. ASPIRin (2604.10065) and Ohashi et al. (2606.11167) are RL papers, not read. The Full-Duplex-Bench papers are already in notes/full-duplex-bench.md.

## The intervention (exact)

**SteerDuplex is not activation steering.** "Steerability" here means *instruction following*: "the reliable shift of such behavior in response to user instructions". The model is Moshi (7B) post-trained with full supervised fine-tuning and then RL. **Nothing is frozen.** In RL, "both RL stages leave model parameters trainable".

**What is steered.**
- **Content and delivery,** on request: tone, persona, style/accent, speed/length. The taxonomy (Fig. 1) also lists paralinguistic understanding, whisper matching, voice/style editing, dynamic mid-conversation steering and graceful refusal.
- **Duplex timing:** turn-taking, interruption yield, pause handling, backchannel continuation. Timing is *trained* by RL rewards, not steered by an instruction or signal.

**Where the conditioning enters.**
- A natural-language system prompt prefixes the assistant-text stream. Both audio streams are silent during the prefix, and a delimiter marks its end. Prompt tokens are masked from the loss.
- Per-scenario steering instructions arrive on the **user side** (spoken, or through the dialogue history).
- The inference system prompt says "Your voice and identity are fixed."
- So the steering signal is the user's words. Its time variation is turn-level: the taxonomy's "dynamic mid-conversation steering" applies "from the next turn onward". **SteerBench itself tests only single-turn requests** (App. H).

**SFT.**
- Data: 504,416 audio records and 65,675 text records, sampled at 0.88 / 0.12; 8,510.9 h of audio records, not unique.
- This includes 25,000 steering records from 5,000 sessions and 1,200 duplex records.
- Run: 80 H100s, 3,600 steps; the reported checkpoint is step 2,925.
- Loss weights:
  - first codebook 100, text pad 0.5;
  - turn onset 1.5, backchannel onset 3.0.
- Word alignment comes from Qwen3-ForcedAligner.

**Two-stage RL (GDPO: component-wise group-normalised advantages, Â_i = Σ_k w_k (R_i^(k) − mean R^(k)) / (std R^(k) + ε)).**
- Policy loss acts on **text-stream actions, including padding tokens**, "because they encode frames without a new text token, making their timing relevant to pauses and speech onset". Audio-codebook actions get no direct loss.
- An adaptive sampled-action KL is applied to the frozen SFT (or stage-1) reference. KL coefficient 0.05, target 0.01. lr 5×10⁻⁷.
- **Reward weights:**
  - interaction timing 1.0 (pause, turn, backchannel, noise / speech-mirror, interruption yield, recovery);
  - Gemini 3.6 Flash transcript-rubric judge 0.75;
  - response continuity 0.5, with a 4 s target;
  - a waveform-validity hard gate.
- **Stage 2** adds a continuation-duration bonus (weight 2.0, 4 s target) on noise and user-backchannel events, with dedicated user-backchannel sampling.
- **Emotion labels:** none are used to derive any vector. Tone targets are natural-language requests. Benchmark references are TTS clips synthesised from LLM-written "director's notes" and validated by humans. The audio-rubric references are not in the RL objective.

**Evaluation protocols.**
- **SteerBench** (new): 390 prompts — 100 tone, 136 persona, 104 style/accent, 50 speed/length.
  - 1,067 binary rubrics: 438 audio, 629 text.
  - Judged by Gemini 3.6 Flash with a fixed reference clip. The judge is told "Do NOT require identical speaker timbre or voice identity unless the rubric explicitly asks for it."
  - Metrics:
    - **Audio APR:** all audio rubrics pass.
    - **Sample APR:** all rubrics pass.
    - **Rubric pass rate.**
  - Agreement with humans on 200 labels: ~76% with the reference audio, ~62% without.
- **Audio MultiChallenge** (APR / ARS).
- **VoiceBench.**
- **Full-Duplex-Bench:**
  - FDB-v1, source-clean synthetic interruption, pause and backchannel tasks. The official CANDOR turn and pause items overlap SFT data ("100 of 216 CANDOR pause transcripts"), so the authors treat those as diagnostics only.
  - FDB-v1.5, the 498-example source-clean split: interruption, background speech, talking to another person, user backchannel.
  - FDB-v2 (slow examiner, 1–5).
- Three decoding runs. Note the authors' own caveat: "average the three highest-scoring runs from pools of unequal size, potentially inflating scores".

## Numbers

**SteerBench audio-steering APR (matched items, same judge):**

| Model | Audio APR |
|---|---|
| Moshi | 20.55% |
| PersonaPlex | 16.44% |
| SteerDuplex-SFT | 65.10 ± 1.13% (+44.5 pp) |

**SteerDuplex-SFT by axis (sample APR / rubric pass):**

| Axis | Sample APR | Rubric pass |
|---|---|---|
| tone | 49.67 | 71.51 |
| persona | 51.11 | 77.03 |
| style/accent | 48.40 | 69.83 |
| **speed/length** | **32** | 63.10 |

- **Speed/length is the weakest axis.**

**Task benchmarks (SFT against the best open baseline):**
- AudioMC APR 13.64% vs 6.64% (PersonaPlex). The voice-editing axis is 2.56% (0 for both baselines).
- FDB-v2 mean 4.17 vs Moshi 2.59 and PersonaPlex 2.65.
- VoiceBench 40.87 vs 38.55 (Moshi).

**RL against SFT (timing):**
- **FDB-v1.5 source-clean (498 examples):**
  - interruption response 72.5 → 82.5%;
  - user-backchannel continuation 71.4 → 80.6%;
  - background speech 60 → 59%;
  - talking to another person 42 → 48%.
- **Synthetic pause barge-in:** 26.5 → 9%.
- **Synthetic interruption:**
  - response rate 96 → 97.7%;
  - semantic score 3.94 → 3.88;
  - "mean takeover latency increases by 40 ms". The text cites Table 5 for this, but Table 5 lists no latency row.
- **Floor takeover during user backchannels:** 9.1% → 4.8%.

**RL against SFT (content kept):**
- SteerBench rubric pass 63.75 → 65.22.
- AudioMC APR 13.64 → 14.38.
- VoiceBench 40.87 → 41.38.
- FDB-v2 mean 4.17 → 4.17. Turn taking 4.18 → 4.19; instruction following 3.67 → 3.81.

**Costs and contradictions:**
- **Ending utterances while the examiner is still speaking (FDB-v2 daily):** 23.6% (SFT) → 32.3% (RL).
- **Re-scored common pool, RL minus SFT turn taking:** −0.074 (Gemini) and −0.059 (gpt-5.4-mini). In the broader comparison the same quantity is +0.018.
- **Stage-2 erosion over continued optimisation:**
  - interruption reward 0.450 → 0.793;
  - continuation after a user backchannel 3.20 → 2.00 s, below SFT's 2.60 s;
  - noise-robustness reward 1.96 → 0.77.

**Reward probes (96 held-out rollouts each):** "isolated rewards admit empty speech".

| Reward | Empty outputs (/96) | Duplex score | Notes |
|---|---|---|---|
| promptness only | 25 | 0.000 | scalar reward 0.670 |
| text-rubric only | 47 | 0.055 | |
| audio-rubric only | 41 | 0.000 | |
| audio-quality only | 41 | 0.000 | |
| joint composite | 4 | 0.371 | |

**Controls (deltas against SFT on FDB-v2 turn taking):**
- original timing recipe without continuity terms: −0.244 (continues only 1.10 s after a backchannel);
- single-stage: −0.050;
- seed replicate: +0.048.

## What could not be steered, and why

- **Full compliance.** Sample APR stays at 32–51%: "Reliably satisfying every constraint remains difficult." Speed/length is the hardest axis (32%).
- **Voice change.** The prompt fixes voice and identity, and the taxonomy's example is "Now speak as a man" → "Can't change my voice mid-conv." AudioMC voice editing is 2.56%.
- **Holding and yielding the floor together.** The paper's central negative result: "Explicit continuity rewards reduce the tendency to obtain timing credit through short or absent responses, but do not eliminate the conflict between yielding and continuing."
  - Optimising for interruption yield erodes continuation through listener feedback (3.20 → 2.00 s).
  - The authors' explanation: "any component that becomes constant within a rollout group supplies no gradient to resist other reward components" (GDPO normalisation). They say these measurements "suggest interference between interaction objectives without isolating its mechanism".
- **Backbone limits.** "SteerDuplex retains Moshi's 7B model, audio codec, and streaming architecture … These components constrain the reasoning, acoustic representation, and latency available to post-training."
- **No structural or geometric reason** is given for any attribute being unsteerable. The paper has no projection or subspace analysis.

## Relevance to the coupling problem

**Wrong regime, useful warnings.** SteerDuplex retrains the whole duplex model, and its control signal is the user's words, applied per turn. It gives no evidence on whether a frozen model can be driven by an external continuous state. It is not a competitor to the coupling mechanism; it is an upper-bound-style reference for trained conditioning on the same backbone family.

**Timing is trainable, but the objectives conflict.** The clearest transferable result: on a Moshi-family model, timing behaviours trade off against each other and against response completeness:
- yield more vs continue through backchannels;
- fewer pause barge-ins vs cutting the examiner off more often (23.6 → 32.3%).
- Any M5 readout that moves "speaking share" or "turn latency" must also read **completeness and continuation after backchannels**. Otherwise a coupling that only makes the model quieter will score as a timing gain. This is the same reward hacking SteerDuplex documents (25/96 empty outputs under promptness-only).

**Training on text-stream actions moves speech timing.**
- In a Moshi-style model, gradients on text-stream actions including **padding tokens** move speech onset and pauses, because the shared temporal transformer feeds both heads.
- MiniCPM-o's counterpart is the `<|listen|>`/`<|speak|>` decision tokens. This supports M5 question 1 (a logit bias on those tokens) as the direct timing lever. Steering the hidden state is the indirect one.

**Speed/length is the hardest attribute even with full training** (32% sample APR). That is weak evidence that speaking rate and turn length — M5's P3, "short/long turn form" — will be hard for additive steering too.

**Evaluation hygiene to copy:**
- FDB-v1 CANDOR turn and pause items overlap training corpora. Official pause clips end only 0.02–0.11 s after the user's last word, so "they cannot measure successful waiting followed by a response". Use the source-clean FDB-v1.5 split and synthetic pause probes.
- The SteerBench judge explicitly *ignores voice identity*, so SteerBench passes say nothing about voice cost. M5's speaker-embedding readout has no counterpart here.

**Cited work relevant to external conditioning of duplex timing:**
- **F-Actor** (2601.11329; partly read) conditions backchannel and interruption frequency through exact counts in a text instruction prefix, plus a speaker embedding, on a fine-tuned LLM with a frozen audio encoder (Behavior-SD synthetic data, 2,164 h). Instructed vs generated counts: Pearson r = 0.54 for backchannels and 0.25 for interruptions. The control is static per dialogue.
- **Chang et al. 2026** (2606.11386), cited by the Moshi-emotion paper rather than by SteerDuplex, is the in-domain case of training-free, time-varying activation steering of duplex listen/speak state. See moshi-emotion-steering-2026.md.

## Sources

- https://arxiv.org/abs/2609.12623 (abs page, read 2026-11-30)
- https://arxiv.org/pdf/2609.12623 (v1 PDF, all 24 pages)
- https://arxiv.org/html/2609.12623v1 (cross-check of the latency sentence)
- https://arxiv.org/abs/2601.11329 and the PDF: F-Actor, method and results in part.
- Local notes: notes/personaplex-2026.md, notes/full-duplex-bench.md, notes/moshi-emotion-steering-2026.md; measurements/coupling-pretest.md (M5).
