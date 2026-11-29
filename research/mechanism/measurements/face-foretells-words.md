# Measurement spec: does a person's face before speaking foretell what they then say? (version 2)

Status: **version 2, prepared, not handed off** (2026-11-29).
- Version 1 was critiqued in [critique-face-foretells-words.md](critique-face-foretells-words.md) (verdict: ready after 12 fixes). This version applies all twelve; each section names the critique's finding it answers.
- Held until the operator answers report 4 (C1: only surviving candidates go to the Mac; C2: measurement hand-offs allowed). It is not in to-test/.

**Origin.**
- Candidate 4's measurement M (candidates/face-led-speech.md §6), with the corrections of its failures critique (candidates/critique-face-led-speech-failures.md §4.4).
- Nothing on Seamless has measured this for content. Berner et al. 2026 measured timing and utterance length only.

## 1. Why it matters, and what it can and cannot show

**Why.** Any core in which the agent's face and its own words come from one state (known-failures row 7) presupposes that, in people, the face before speaking carries information about what will be said beyond the conversation so far. Constraints.md open item 4 (the readiness preview) rests on this.

**What a pass shows.** That the pre-speech face carries information beyond the transcript. It is an **upper bound** on a plan preview: the listener's face also reacts to the partner's voice and face, which are not in the transcript (Finding 4).

**What it cannot show.** It cannot separate "one plan" from common cause. It does not rank cores, and is not a Q15 face-matching criterion. The fitted scorer is never loaded by the engine and never becomes the agent's display (Findings 20, F12).

## 2. Units and definitions (all fixed before sealing; Findings 6, 8, 9, 10, 18)

**Utterance.** The first transcript segment of a turn, truncated to its first 12 words.

**Type** (mechanical, from timing and a fixed lexicon; no classifier):
- *backchannel:* at most 2 tokens from the fixed lexicon, with the partner continuing within 1 s;
- *continuation:* the same speaker within the 1-s turn gap (`voice_features.turn_gap_s`);
- *turn-taking reply:* everything else.

Only turn-taking replies are units.

**Opening class.** The first word: yes / no / backchannel / laugh / other, from a fixed lexicon.

**Polarity lexicon** (for the S2 subset): words 1–3 drawn from a fixed list, covering yes, no, yeah, nope, not really, exactly, I don't think so, sure, right, mm-hm and similar. The list is sealed with the predictions.

**Silence.** At least 3.3 s of the person's own silence before onset: no VAD speech *and* no transcribed words. This needs the VAD files transferred (about 23 MB for all 22,624 files; a voice-timing number, covered by D95).

**Window.** [−3.0, −0.3) s before onset. The guard rule G (§5) may move its end to −0.5 s.

**Timing check, per interaction.** Take the median, over all of the person's onsets in that interaction, of the lag between word start and JawDrop's 30-Hz rise past a fixed threshold. Drop the whole interaction if |median| > 0.3 s. The check is never applied per onset.

**Face.** The person's 17 AUs (column 19 dropped), head pose and gaze, each on the person's own session scale, at 10 Hz. A window is kept only if at least 80 % of its blocks are valid.
- **Runtime version:** the same window, passed through a *causal* 1-Hz low-pass computed only from frames before the window end, sampled at 1 Hz. It is labelled "information available at 1 Hz in people", not the agent's r.
- **Articulator set** (for the articulators-dropped sensitivity): JO, PUK, FUN, LS, LPR, LRO, CHR, from AU_MAP.

**Strata.** Naturalistic and improvised are reported separately. **Naturalistic carries the decision** (the agent's partner is an ordinary person); improvised is a replication.

**Expected eligible onsets** (estimates; Finding 8): about 5 per person per conversation, about 4,000–4,700 on the test side, and about 2,300–3,000 in the polarity-removed subset. The Mac counts these on **train people first**. K and the candidate rule are sealed from those counts.

## 3. What to build (offline only; no engine switch)

1. **Local text model** (Finding 3).
   - A pinned open-weights *base* model of 3–4 B parameters at 4-bit through MLX, about 2–2.5 GB, added to models.lock (A17). The one download is allowed by D97 item 4.
   - It runs offline after that, with prefix caching (one pass per conversation, branching at each onset).
   - Claude is excluded: the transcripts would leave the Mac, and it gives no log-probabilities.
2. **Candidates** (Finding 5).
   - **Primary:** the true utterance plus 7 continuations sampled from the local model given the transcript so far. They are rejection-sampled to the same opening class and to ±30 % in words, and deduplicated (normalised string, and MiniLM cosine > 0.95 against the true utterance and among candidates).
   - **Sensitivity arm:** 7 real utterances by the same person from *other* conversations, with a different prompt hash, matched on type, length, opening class and relative position in the conversation (±10 %).
   - No candidate may appear verbatim in the transcript so far (Finding 9).
3. **Context representation** (Finding 1). X = the local model's final hidden state at the onset, PCA to 64 dimensions, fitted on train people.
4. **Scorer** (Findings 2, 5). A softmax over candidates of

   τ · log q(e | X) + s₀(e, X) + s_θ(f, e, X), with s_θ = g(f)ᵀ W h(e, X) of low rank,

   trained on train people with the same candidate construction.
   - The **face-free arm** is τ₀ · log q + s₀′(e, X), trained the same way. It absorbs any "human versus model text" shortcut.
   - Temperatures (τ₀, τ) and length normalisation are fitted on validation people for both arms.
   - "Calibrated" means held-out log-loss in bits for both arms.
5. **Secondary, set-free cross-check.** The held-out Gaussian predictive gain on the content embedding, I(F; φ(U) | X): fit φ(U) ≈ μ(X) + B g(f) against φ(U) ≈ μ(X) on train people and report bits on test. It needs no candidates and uses every eligible onset.
6. **Text-model ladder** (diagnostic; Finding 1). The gain over q_pop (the KN trigram), over a small local model and over the chosen model.
7. **Partner-face control** (Finding 4). The own-face gain over (text + the partner's face in the same window).

## 4. Statistics

- All statistics are on test people, each person weighted equally, with a 95 % percentile bootstrap over people (2,000 resamples, seed 0). A bootstrap over connected components of the partner graph is reported as a sensitivity.
- **Gain** = held-out log-loss of the face arm minus the face-free arm, in bits per onset.
- **Net gain** = gain minus the same-set gain with a *near-in-time face swap*: a silent listening window of the same person within ±30 s, with the same length and silence rule, not overlapping. Its coverage is reported.
- **Identity sensitivity.** Drop test people whose per-person mean face-and-head vector lies closer to a train person than the 1st percentile of between-person distances (Seamless IDs are sometimes split or merged).
- **Prompt sensitivity.** Drop train conversations whose prompt hash occurs in test.

## 5. Sealed predictions

Registered in eval/registry.py under `M.face_words.<id>.v1` before any test file is opened. A change to K or to the candidate rule is a new id. Positive controls are scored before the S tests.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | gain, window [0, 1.0) s after onset | lower bound > 0 | the pipeline is broken; nothing below is scored | – |
| **P1** (sensitivity) | head-only gain, opening class unmatched; no-type AUC from pre-onset yaw 1–4 Hz power | lower bound > 0 (gain) and > 0.5 (AUC) | an S1 null is read as "below head-cue sensitivity" | – |
| **G** (guard rule) | net gain with the window ending at −0.5 s against −0.3 s | within 1 SE: −0.3 s is used | otherwise S1 and S2 use −0.5 s | – |
| **S1** | net gain, primary analysis | lower bound > 0 | upper bound < 0.02 bits: no preview | inconclusive |
| **S2** | net gain on the polarity-removed subset | lower bound ≥ 0.10 bits | upper bound < 0.10: rejected | inconclusive (true gain about 0.08–0.12) |
| **S2r** (if S2 passes) | S2's point estimate in the naturalistic stratum, in the prompt-disjoint split and with articulators dropped | all ≥ 0.10 | "S2 pass, not robust" | – |
| **S3** (if S1 passes) | net gain at 1 Hz (causal) / net gain at 10 Hz | ratio lower bound ≥ 0.5 | ratio upper bound < 0.5 | inconclusive |
| **S4a** (if S1 passes) | gain from adding the echo-intensity term (partner smile × listener smile at lags 0–3 s, on the D129 smile pairs) | upper bound < 0.01 bits: the echo does not commit | lower bound > 0: mimicry commits | inconclusive |
| **S4b** (report) | net gain on the raw face minus net gain on the face residualised on the partner's face, with the fraction of face variance removed | – | – | uninformative if < 5 % of the variance is removed |
| **C1** (report) | own-face net gain over text + the partner's face; the text-model ladder | – | – | a fall of more than 50 % along the ladder means the face partly proxies context |

The **primary analysis** is:
- K = 8 local-model drafts;
- window [−3.0, −0.3) s;
- at least 3.3 s of silence by VAD and words;
- all 22 channels at 10 Hz;
- naturalistic and improvised pooled, with the naturalistic stratum deciding where they disagree.

Per channel group (brow, eyes, mouth, head, gaze) and per opening class are reported for S1 and S2.

**Author's predicted values**, separate from the thresholds:
- S1, about 0.02–0.08 bits;
- S2, about 0.01–0.05 bits.

So the author expects S2 to be rejected. The Mac may refine these from a 5-fold person-disjoint cross-fit on train people before sealing; test then confirms.

**Power** (estimates; Finding 12). Person-level SE is about 0.009 bits (S1) and about 0.010 (S2). A true S2 of about 0.03 is decisively rejected; 80 % power to pass needs about 0.125.

## 6. Outcomes and what each decides

| Outcome | Meaning | Design consequence |
|---|---|---|
| P0 fails | The instrument is broken | Fix it and issue a new test id; nothing is concluded |
| S1 null, P0 and P1 pass | No population-decodable preview of content beyond the transcript in these recordings | A face–words link in a core is common cause or face-follows-words only; the readiness preview has no human basis and is dropped |
| S1 null, P1 fails | Below the instrument's sensitivity | No design consequence; a finer instrument is needed |
| S1 passes, S2 rejected | Information beyond text exists, but below the 0.10 bits per onset a core would need | No core is built around a face-previews-words bottleneck; the preview may stay as a minor display component, sized by S2 |
| S2 passes and S2r holds | People's pre-speech faces carry ≥ 0.10 bits about their next utterance among drafts, beyond text and polarity (an upper bound on a plan preview) | The precondition of a face-previews-words core holds; such a design is still tested on internal state (E1–E3), not on this number |
| S2 or S3 inconclusive | Too close to the threshold | No decision; a replication (more people, or V02) is needed |
| S3 fails | The information lives in sub-second movement | Any face–words channel must read the face at 10 Hz |
| S4a: mimicry commits | Part of what people commit to runs through their echo of the partner | The safety design must decide whether to exclude the echo (the operator's call) |
| C1: steep fall along the ladder, or the partner's face explains the gain | The gain is partly context read through the listener's face | S2 is read as an upper reference only |

## 7. Rules

- **Labels.** The A13 loader and denylist are in force; `emotion_*` is never opened. No sentiment or emotion model runs on the text. Type, opening class and polarity come only from fixed lexicons and timing.
- **Data stays on the Mac.** The text model is local and offline after its one download; Claude is excluded. Only summary numbers and registry entries go to git: no transcripts, utterances or per-onset rows (Seamless is CC BY-NC, and the repository is pushed).
- **Split discipline.** Every choice (filters, guard, K, scorer, text model) is made on train or validation people. Test people are read once, after sealing. 41 test people is below the 50 that D124 asks for, and the shortfall is stated.
- **Q15.** This is a measurement of people, not a criterion for ranking cores. The fitted scorer is not loaded by the engine.
- **Operator gating.** The one model download and the VAD transfer are named here for the operator. The hand-off waits for the C1/C2 answer.

## 8. Budget (research/machine.md)

- **Peak memory** ≤ 6 GB: about 2.5 GB for the 4-bit model, plus the scorer and data.
- **Disk:** model 2–2.5 GB, VAD 23 MB, features under 1 GB; within the 22.4 GB of room (D116) minus about 3.8 GB of reduced Seamless.
- **Run time** (estimates, with prefix caching): about 3 h for model features on a train subsample, about 2–3 h for validation and test scoring, under 1 h of draft sampling, and under 1 h of scorer fits. About 8 h in all; to be measured first on 20 train conversations.
