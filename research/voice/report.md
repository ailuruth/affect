# Her voice: open TTS candidates measured on this Mac

Operator decision of 2026-12-01: find the most human, expressive open TTS that runs on this Mac, near ElevenLabs quality, with laughter, sighs, hesitations and emotion-dependent prosody the engine can drive. Kokoro (af_bella) stays live until the operator has listened.

Report of 2026-12-01. Apple M1 Pro, 16 GB, macOS 27.2. All numbers were measured here unless a source is linked.

## Recommendation

**Chosen by the operator on 2026-12-01: Ming-3.0 with the af_bella clone** (research/voice/decisions.md V1). The live path is in "The live path" below. The recommendation that follows is what was given before the choice.

**Listen first to Ming-3.0-tts-0.5B and Vui Nano.** They are the only candidates whose documentation covers all four non-verbal sounds: laughter, sigh, breath and hesitation.

- **Ming-3.0 is the one that fits the 12 GB cap today.**
  - The whole live stack totals 10.7 GB with it, measured.
  - UTMOS is 4.11 and WER 0 % on the Harvard set.
  - It is the fourth open model on Artificial Analysis (Elo 1179, Kokoro is 1061).
  - Its weights are MIT.
- **Vui Nano has the best quality of the two:** UTMOS 4.39, WER 1.5 %. It does not fit yet. Each line's first chunk spikes its memory by about 4 GB, so the stack reaches about 14.9 GB.
- **If laughter and sighs matter less than continuous control:** ZONOS3-Mini is the only candidate with continuous, signed emotion steering (`mood.valence`, `mood.arousal`). It is already faster than real time, and the stack fits at 11.9 GB. It documents no laughter, sigh or breath.

Kokoro stays live. Nothing was switched.

## Ranked table

The ranking follows the operator's decision of 2026-12-01:

1. Expressive features from the published spec come first, and non-verbal tags (laughter, sighs, breaths, hesitations) weigh most.
2. Quality (UTMOS, WER) comes second.

Speed is reported as information only, and the 12 GB cap applies to the final choice. The features and their sources are in [features.md](features.md).

| rank | candidate (build measured) | non-verbal tags documented (of laugh / sigh / breath / hesitation) | other expressive control | UTMOS | WER | first audio | RTF median / max | peak alone | whole stack + face page | fits 12 GB | weights licence | leaderboard standing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Vui Nano 1.1 (int8, `vui-tts` MLX) | 4 | conditions on the dialogue's own audio | **4.39** | 1.5 % | 1.62 s | 0.94 / 1.27 | 13.1 GB | 14.9 GB (cache capped) | no | Apache-2.0 | TTS Arena V2 #41 (1386, preliminary) |
| 2 | Ming-3.0-tts-0.5B (8-bit, mlx-audio, with the CAM++ fix) | 4 | emotion (7), speed / pitch / volume (3 levels each), instruction | 4.11 | 0.0 % | 1.53 s | 0.63 / 0.66 | 4.8 GB | **10.7 GB** (cache capped) | **yes** | MIT | AA #27 (1179), 4th open; HF Open TTS #3 |
| 3 | Maya1 (4-bit, mlx-audio llama port, prompt corrected) | 3 (no hesitation) | voice designed from a description; 20 tags | 3.88 | 99.2 % | 1.17 s | 1.36 / 4.21 | 4.0 GB | not measured | – | Apache-2.0 | AA #74 (1050) |
| 4 | Dia 1.6B (fp16, mlx-audio) | 3 (no hesitation) | none | 3.72 | 43.6 % | 14.4 s | 6.45 / 10.4 | 12.8 GB | not measured | – | Apache-2.0 | none |
| 5 | Breeze TTS 2 (4-bit, mlx-audio) | 2 (laugh, sigh) | instruction ("voice direction") | 4.35 | 0.0 % | 2.06 s | 1.35 / 1.47 | 6.7 GB | 12.4 GB (cache capped) | no (+0.4 GB) | research and non-commercial | AA #15 (1231), 3rd open |
| 6 | Higgs TTS 3 (q6, mlx-audio) | 2 (laugh, sigh) | 21 emotion tokens, speed / pitch / expressive levels, styles | 4.32 | 0.0 % | 4.19 s | 1.39 / 2.05 | 12.3 GB | 13.0 GB (cache capped) | no | research and non-commercial | AA #81 (1034); HF Open TTS #8 (cloning) |
| 7 | OmniVoice (bf16, mlx-audio) | 2 (laugh, sigh) | voice-design attributes | 4.26 | 4.5 % | 7.16 s | 1.89 / 3.22 | 11.3 GB | not measured | – | CC-BY-NC | HF Open TTS #4 (cloning) |
| 8 | Orpheus 3B 0.1 ft (4-bit, mlx-audio, preset voice tara) | 2 (laugh, sigh) | 8 preset voices | 4.03 | 1.2 % | 1.00 s | 1.22 / 1.24 | 3.1 GB | not measured | – | Apache-2.0 | none |
| 9 | Chatterbox Turbo 350M (8-bit, mlx-audio) | 1 (laugh) | none | 3.59 | 0.6 % | 0.39 s | 0.84 / 1.17 | 3.6 GB | not measured | – | MIT; retired Aug 2026 | not listed separately |
| 10 | ZONOS3-Mini (Zyphra MLX server) | 0 | **continuous** steering doses (valence, arousal and more), per character span | 4.35 | 8.2 % | **0.36 s** | **0.27** / 0.30 | 4.1 GB | 11.9 GB | yes | Apache-2.0 | HF Open TTS #23 / #12; streaming #1 |
| 11 | Qwen3-TTS 1.7B VoiceDesign (6-bit, mlx-audio) | 0 | instruction | 4.28 | 0.0 % | 0.36 s | 0.56 / 0.57 | 4.0 GB | not measured | – | Apache-2.0 | HF Open TTS #13 (CustomVoice) |
| 12 | Kokoro-82M af_bella (live, CPU) | 0 | `speed`; the engine re-renders pitch, loudness and rate through WORLD | 4.26 | 0.8 % | 0.46 s | 0.15 / 0.18 | 1.8 GB | 9.6 GB | yes | Apache-2.0 | AA #69 (1061); HF Open TTS #1 |
| 13 | Chatterbox 500M (fp16, mlx-audio) | 0 | continuous `exaggeration`, `cfg_weight` | 4.04 | 5.1 % | 3.96 s | 1.32 / 1.62 | 6.4 GB | not measured | – | MIT; retired Aug 2026 | AA #87 (1023) |

**Reading the columns:**
- **UTMOS** is the UTMOS22 strong predictor's mean on the 20 Harvard sentences.
- **WER** is Whisper large-v3-turbo's transcript of the same sentences, scored through Whisper's English normaliser.
- **First audio** is the median over 12 conversational and Harvard lines, after two warm-up lines.
- **RTF** is synthesis time over audio duration. Below 1 is faster than real time.
- **Peak alone** is the TTS process's physical footprint, as released.
- **Whole stack** is measured with the live stack running (see "Memory").
- Leaderboard sources and dates are in [survey.md](survey.md).
- Ming's reference implementation reaches the same quality (UTMOS 4.15, WER 0 %) at RTF 4.7 on MPS.

## Challengers measured after the choice (operator, 2026-12-01)

**Maya1** (3 of 4 sounds documented).
- **As released through mlx-audio's llama port it babbles:** Harvard WER 733 %, UTMOS 1.37.
- **The port is written for Orpheus.** It used Orpheus's tokenizer, put "tara: " before every prompt, and left out the two tokens that Maya1's own build_prompt appends.
- **Corrected** (research/voice/harness/adapters/maya1.py), plain lines speak, but:
  - 5 of the 20 Harvard lines read the voice description aloud;
  - both tagged lines turned to nonsense;
  - WER is 99.2 %.
- **A faithful run would need Maya1's own code in bf16.** Its weights alone are 6.6 GB, which would take the live stack past 12 GB.
- **Not viable here.**

**Orpheus 3B** (2 of 4: `<laugh>`, `<sigh>`; also `<chuckle>`, `<gasp>`, `<yawn>`, `<groan>`).
- Clean and stable: UTMOS 4.03, WER 1.2 %. Its laughing and sighing lines render with the laugh and sigh.
- It speaks in its preset voice "tara", not the af_bella clone; its port warns that cloning is unreliable.
- RTF 1.22 at 4-bit, peak 3.1 GB alone.
- It ranks below the other two-sound candidates on quality.

**CosyVoice 2 not measured: no room on disk, then skipped (operator, 2026-12-01).**
- It needs about 4.1 GB of weights and about 1.5 GB for its own PyTorch environment (no maintained Apple port; `mlx-audio-plus` lists none).
- During this work free disk stayed between 24 and 30 GiB, with other sessions writing. The room above the 26 GiB floor was under 2 GiB when its turn came.
- It would need about 6 GB freed elsewhere first. The operator chose to skip it.

**None of the three changes the choice.** None documents all four sounds, and Ming-3.0 still ranks first among those that fit.

## How each top candidate could reach real time

None of this was done. Each item is what it would take, with what was measured.

- **Ming-3.0 (port).**
  - The median RTF is already 0.63. First audio is 1.5 s because the port renders a whole fragment of about 24 words before returning any audio.
  - **Sentence-level streaming** (render the first sentence, play it, render the next) would bring first audio to the time of one short sentence. That is about 1 s or less at RTF 0.63, a guess from the measured RTF.
  - **Fewer flow steps** would cut compute further. The port exposes `ddpm_steps`, default 10, at an unmeasured cost to quality.
  - **Ming-3.0-tts-tiny** is the smaller sibling, with the same tags. Its card lists a paralinguistic task. It is not measured.
- **Vui Nano.**
  - It is already faster than real time when the reference is pre-encoded and MLX's cache is capped: first audio 0.66 s, RTF 0.65 (`vui_codes_cap`, measured).
  - **The blocker is memory.**
    - Prefill brings live MLX memory to 3.3 GB.
    - The first chunk of every line then peaks MLX's allocation at 7.46 GB, whatever the line length or `max_secs`. It falls back to 3.4 GB after the line.
    - Int4 weights do not change it (7.7 GB peak).
  - **To fit:** find that per-line allocation in Vui's MLX streaming start (likely the codec decoder's first decode, not confirmed). Or measure Vui's pure-C CPU engine (`cpu/` in its repository), which avoids MLX.
- **Breeze TTS 2.**
  - RTF is 1.35 at 4-bit, with 4.3 GB in the stack, 0.4 GB over the cap.
  - **A pruned community build** (mchen04/Vireo-TTS-3B-MLX-mixed4bit, 2.1 GB) reports 1.12–1.21× real time and a 3.0 GB peak on an M2 16 GB. That is the source's claim, not measured here.
  - **Using tags rather than directions** avoids classifier-free guidance, which runs the model twice. The four listening lines, three of them with a direction, measured a median RTF of 1.63, against 1.35 without.
- **Higgs TTS 3.**
  - RTF is 1.39 at q6, with a 5.6 GB peak in the stack.
  - **A 4-bit community build** (Reza2kn/Higgs-Audio-v3-TTS-4bit-MLX, 2.06 GB) would cut memory and probably time. That is a guess, not measured.
- **ZONOS3-Mini.** It is already faster than real time. Its open problem is quality: two of 20 sentences ran on past their end (WER 8.2 %). Its documented `laci` (alignment-guarded decoding) option targets this and is not measured.

## The live path (decision V1)

**The choice.** The operator chose Ming-3.0 with the af_bella clone on 2026-12-01 (research/voice/decisions.md V1). engine/voice/ holds the live path, and engine/voice/README.md is its interface for a window.

**How it is built:**
- A Ming worker process runs in the MLX environment.
- The engine-side client splits Claude's reply into sentences and keeps the next sentence synthesising while the current one plays.
- Mouth timing comes from Kokoro's own G2P, laid over each sentence's voiced time.
- Each sentence goes to the page as its own reply id.

**Where a sigh or breath tag goes, measured.** These are all probes of the 0.3 s stall pooled, 2–3 seeds per line, mlx-audio port, af_bella clone:

| placement | renders |
|---|---|
| opening the line (`[Sigh] It's been…`, `[Breathing] It's been…`) | 0 of 4 |
| after one short word (`It's [Sigh]`, `It's [Breathing]`, `I'm [Uhm]`, `That [Sigh]`) | 2 of 9 |
| after a first word ending in punctuation (`Well, [Sigh]`, `Okay. [Sigh] Let's go.`, `Yes, [Sigh]`, `Okay, [Breathing]`) | 6 of 10 |
| after two words (`It's been [Sigh]`, `Let me [Breathing]`, `I wasn't [Sigh]`) | 9 of 11 |
| after a whole first sentence (`…a long day. [Sigh] I think…`) | 6 of 6 |
| at the end of a short line (`Fine. [Sigh]`, `day [Sigh].`) | 0 of 5 |

**The operator's rule ("after the first word") is not enough on its own.** engine/voice/text.py therefore places these tags as follows:
- after the first word, only when that word ends in punctuation;
- otherwise after the second word;
- in a sentence of two words or fewer, which joins the next sentence.

The stall still depends on the sampling seed, so the worker guards it.

**The worker's two guards:**
- **Stall.** A tagged line that comes back at Ming's minimum output (under 0.36 s) is synthesised again with seeds 1–3, then once without its tags.
- **Runaway.** One line opening with `[Laughter]` laughed for 23.9 s until the port's 1000-step default. Each line is now capped at 1.5 s + 0.6 s per word + 2 s per tag (12.5 steps per second, measured).

**Measured on 12 Claude-style tagged replies** (tools/voice/live_check.py, research/voice/harness/texts.py `LIVE_REPLIES`):

| | value |
|---|---|
| first audio, median / max | 1.42 s / 3.48 s (the max is a line that stalled three times before rendering with its tag) |
| lines needing a retry / losing their tags | 1 of 23 / 0 |
| pauses between sentences | 3 replies, at most 0.97 s: a short first sentence followed by a long one |
| lines without mouth timing | 0 |
| whole live stack + face page, peak / median | **11.46 GB / 10.0 GB**, under the 12 GB cap (tools/voice/stack_mem.py, adapter `ming_live`) |

**Against a simulated page** (tools/voice/window_check.py, which behaves as web/speech.js):
- 5 sentences sent and ended, no overlaps;
- the mouth moves in 72 % of frames inside sentences;
- one OwnHeard per sentence;
- hush leaves nothing pending;
- with the worker unavailable, Kokoro speaks instead.

**Still open:**
- **Pauses between sentences.** Splitting long sentences at commas would shorten them, at the price of more seams.
- **The tightest margin to the cap is 0.5 GB at peak.** The stack's own peak varied between 5.8 and 6.4 GB across runs.

## Ming-3.0: why the first runs failed

The first Ming samples were 0.3 s long whenever a tag or caption was present. There were three causes:

1. **The MLX port.** mlx-audio's Ming port never computes the CAM++ speaker embedding that Ming's reference code uses for cloning (`use_spk_emb=True`). Without it, every cloned line with a tag stopped after 0.3 s, wherever the tag sat.
   - `tools/voice/ming_spkemb.py` computes the embedding once with Ming's own extractor and model (`campplus.onnx`).
   - With it, the same lines render in full.
2. **The call pattern.** The adapters had combined control captions with the cloned acoustic prompt. Upstream's recipes do not do that:
   - tags go in the plain TTS task with clip, transcript and embedding;
   - emotion captions clone through the embedding alone (the README "Emotion" example).
   - Both adapters now follow the recipes.
3. **The model.** A `[Sigh]` or `[Breathing]` tag at the very start of a cloned line stops generation after 0.3 s, with either seed. The reference implementation does the same, so this is the model, not the port. Mid-line, the same tags render, so the tired line carries them mid-line.
   - The reference implementation still stopped early on that line once, where the port rendered it. Ming's tag handling with a cloned voice is fragile and deserves a listen.

**Running the reference code here took one shim.** The released code relies on `torch.autocast(device_type="cuda")` to cast fp32 activations to its bf16 weights. On MPS and CPU the mixed operation fails. The adapter points that autocast at MPS and changes none of Ming's code (research/voice/harness/adapters/ming3_ref.py).

## Memory: the whole live stack

**Method** (tools/voice/stack_mem.py):
- The build's own load session runs without its voice: the engine core, both recognisers, the idle Claude pool of 3 and the MaAI timing model.
- The candidate renders lines continuously beside it.
- Both process trees are sampled together every 0.5 s.
- The face page's measured peak, 2.22 GB (research/build/timing-model.md, 2026-11-30), is added.
- **Check:** with Kokoro on CPU, the method gives 9.58 GB, against 8.90 GB measured by the build on 2026-11-30.

**The stack alone peaks at 5.8–6.3 GB, so a TTS has about 4 GB under the 12 GB cap.**

**MLX keeps freed buffers in a cache, and the footprint counts them.** As released this makes the MLX candidates look much larger than their working memory. Vui reached 12.2 GB inside the stack and Higgs 12.3 GB alone.
- `mx.set_cache_limit` caps that cache. It is one runtime call (`MLX_CACHE_LIMIT_GB` in research/voice/harness/adapters/_mlx.py).
- The stack figures for Ming, Breeze, Higgs and Vui use a cap of 0.5–1 GB.
- ZONOS3 runs in its own server, as released.

## Not measured, and why

| model | reason | source |
|---|---|---|
| Fish Audio S2 Pro | smallest maintained build is 8-bit, 6.7 GB of weights: over the stack's room under 12 GB | [survey](survey.md#fish-audio-s2-pro-openaudio-s1--s1-mini-fish-audio-drama-3) |
| Fish Audio Drama 3 (top open model on AA) | 35B MoE, at least 19.8 GB at 3-bit | same |
| Step-Audio-EditX | CUDA only, about 12 GB | [survey](survey.md#step-audio-editx-stepfun) |
| Resemble Dramabox | needs a 12B text encoder, over 20 GB | survey, "Other 2026 models" |
| ZONOS2, MOSS-TTS 8B | 15–17 GB | survey |
| OpenAudio S1-mini | gated: the operator would have to accept its terms on Hugging Face | [survey](survey.md#fish-audio-s2-pro-openaudio-s1--s1-mini-fish-audio-drama-3) |
| CosyVoice 2 / Fun-CosyVoice3 | no room on disk when its turn came, then skipped by the operator (see "Challengers"); no maintained Apple port | [survey](survey.md) |
| VibeVoice, Kyutai TTS / Pocket TTS, Phonon, Voxtral TTS, Zonos v0.1, IndexTTS2 | no non-verbal tags documented (IndexTTS2 also slower than real time on an M3 Max, and its licence forbids improving other models) | survey |
| Chatterbox 500M 8-bit, Qwen3 other variants | covered by the measured build of the same model | – |

## Fit with the engine's rules

**The label lint (spec §7.4, tools/lint_labels.py) forbids affect labels below Claude.** Every tag-driven candidate is steered by exactly such tokens: `[Laughter]`, `<|emotion:affection|>`, "高兴", "Speak warmly". So is ZONOS3's `mood.valence`.

**In a live integration the tags would have to come from Claude's own reply text,** where labels are allowed, not from rules in the engine. ZONOS3's doses are numbers, but their names (`mood.valence`, `mood.arousal`) are labels too. A learned map from the engine's state to those doses would have to keep the names outside the engine.

**The measurement harness lives in research/voice/harness/** (adapters, texts, runner), beside research/harness/, outside the lint's trees: it evaluates outside models and is not part of the engine (operator decision of 2026-12-01, research/voice/decisions.md).

## Her voice identity

- **Cloning.** Every candidate clones the af_bella reference, except Qwen3-TTS VoiceDesign. The reference is a 12 s Kokoro rendering of research/voice/harness/texts.py `REFERENCE` (~/affect-models/voice/ref/af_bella_ref.wav, Apache-2.0 weights).
- **Qwen3.** Its voice is designed from a description of her face's apparent age and manner (research/voice/harness/adapters/_mlx.py `DESC`). Its documentation also offers "Voice Design then Clone", which fixes the identity, but its Base model then takes no instruction.
- **No real person's voice was cloned.**

## Samples

Four lines per candidate are in research/voice/samples/: neutral, warm, laughing and tired. Open `samples/listen.html`. The WAVs stay on this Mac; [samples/README.md](samples/README.md) lists them.

## Method and reproduction

- **Runs.** Each candidate runs in its own environment under ~/affect-models/voice, through one adapter (research/voice/harness/adapters/<name>.py) and one runner (research/voice/harness/run.py).
- **One candidate end to end:** `python3 tools/voice/bench.py <adapter> --py <env python>`.
  - It renders samples, quality and speed. Speed runs under tools/voice/memwatch.py, only when no heavy job runs.
  - It then scores UTMOS and WER (tools/voice/metrics.py, in the metrics environment) and deletes the downloaded weights.
- **Tables and pages.**
  - The table above: `python3 tools/voice/table.py`.
  - The stack figure: `python3 tools/voice/stack_mem.py <adapter> --py <env python>`.
  - The listening page: `python3 tools/voice/listen_page.py`.
- **Inputs.** Texts are in research/voice/harness/texts.py: the 20 IEEE Harvard sentences of lists 1–2, six conversational lines and the four style lines.
- **Disk.** Weights live under ~/affect-models/voice only, never in git. Each candidate's weights were deleted after its run. After the stack runs, free disk was 24 GiB, below the 26 GB floor, while other work on this Mac was also writing. Freeing regenerable voice files (the uv cache, finished environments, the scoring ASR weights) brought it back to 29.9 GiB.
