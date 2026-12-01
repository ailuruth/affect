# Expressive TTS for the agent's voice: non-verbal tags, quality, Mac path, timings

> **Status (12:47Z): for the voice choice, read research/voice/report.md first.** The voice session measured 11 candidates on the operator's M1 Pro (UTMOS, WER, first audio, RTF, whole-stack memory against the 12 GB cap) and ranks Ming-3.0-tts-0.5B first. That agrees with this file's pick, now with Mac numbers. This file stays as the source survey; the report's measurements supersede its unmeasured claims. Its container-only findings remain useful: the aligners (MFA over Qwen3-ForcedAligner) and the audio-driven mouth for tags (README.md, "Notes for the other sessions").

> **Update 09:43Z (container tests, checks.md):**
> - **Aligners:** on Kokoro audio (3 sentences, 47 words), MFA was most accurate as is: word starts +23 ms mean, 74 % within one 30 Hz frame. Its english_us_arpa model is on Hugging Face under CC-BY-4.0; `mfa model download` fails without GitHub access.
> - wav2vec2-espeak CTC and MMS_FA start every word ~58–60 ms late. Corrected, they match MFA (15–16 ms).
> - Qwen3-ForcedAligner emits times on an 80 ms grid and stays least precise (27.5 ms after correction). **For mouth timing, prefer MFA or wav2vec2 with an offset over Qwen3-ForcedAligner**, which revises the recommendation below.
> - **Ming-3.0-tts-0.5B:**
>   - It runs on CPU only with a workaround for its hard-coded CUDA autocast.
>   - `[Laughter]`, `[Sigh]` and `[Breathing]` each produced a measurable event where placed.
>   - Cloning the project's af_bella clip failed 11 of 16 times (0.3 s of silence). The built-in voice never failed. Cloning should be retested on the Mac's MLX port.

Written 2026-12-01 (timestamps from `date -u`, 08:59 to 09:11 UTC). Speed is deliberately NOT a filter here. Ranking order: non-verbal control, then quality evidence, then whether it can run on the M1 Pro 16 GB at all, then licence. Facts come only from the READMEs, model cards, papers and leaderboards listed under Sources. Anything not confirmed is marked **(unverified)**. Lines marked **(inference)** are my reasoning, not a source claim.

**Summary.**
- **Best overall pick: Ming-3.0-tts-0.5B (inclusionAI, MIT, released 2026-10).** It has 14 inline non-verbal tags (`[Laughter]`, `[Sigh]`, `[Breathing]`, `[Cough]`, `[Uhm]` ...) plus emotion, speed, pitch and volume controls and free-form instructions. On the Artificial Analysis arena it is the highest-ranked model with a permissive licence (Elo 1179; 4th of the open-weights models listed). On NVBench it has the lowest tag-error rates in its own comparison table. mlx-audio runs it on Apple silicon: the 8-bit build is stated at RTF 0.39 and 2.2 GB peak on an M4 Pro.
- **Higher quality, but non-commercial only:** Breeze TTS 2 (Elo 1231, `(laugh)` `(sigh)` `(cough)` `(clears throat)`, plus "voice direction") and Fish Audio S2 Pro (Elo 1105, free-form `[laughing]` `[sigh]` `[inhale]` `[whisper]`, 15,000+ tags, 4B). Both have mlx-audio ports, but no Mac speed figures are published. Fish Drama 3 tops the arena (1280) but is 35B-A3B; even the int4 build is 22 GB, so it cannot run on this Mac.
- **Richest tag vocabulary:** Higgs Audio v3 4B. It has `<|emotion:…|>` (21 values), `<|style:whispering|>`, nine `<|sfx:…|>` events including laughter, crying and sigh, and prosody tokens that are calibrated in the card (pitch about +2.5/−3 semitones, speed 0.65–1.4×). But it ranks lower on the arena (Elo 1034) and is research/non-commercial only.
- **Independent non-verbal evidence (NVBench, 2026-04):** among open models, Orpheus has the best English tag F1 (0.728) and the best naturalness (4.01). ElevenLabs leads overall (naturalness 4.60, F1 0.720). Orpheus is dormant (last commit 2025-12) and 3B.
- **Timings:** none of the tag-capable models returns phoneme timings. Dia2 returns word timestamps, but documents no non-verbal tags. Word timings can be recovered with **Qwen3-ForcedAligner-0.6B** (Apache-2.0, MLX 8-bit port; the card gives 37.5 ms mean error for English against WhisperX 92.1 ms and NeMo NFA 107.5 ms). For phone level, use **Montreal Forced Aligner** (MIT) or an Apache wav2vec2 **espeak phoneme CTC** model with `torchaudio.functional.forced_align`.
- **Measured here:** I synthesised a sentence with Kokoro and aligned it with MMS_FA (torchaudio, CPU). The aligner's word starts were consistently **later** than Kokoro's own timings, by 38–137 ms (mean 68 ms). Kokoro's first word starts at the energy onset. So a CTC aligner needs offset calibration before its timings drive the mouth.
- **Main gaps:** no tag model gives timings or event boundaries for the non-verbal segments; NVV-Locator (2026-09) addresses this, but I found no public code. No M1 Pro speed figures exist for any tag model. Non-verbal segments and codec output are untested under WORLD re-rendering (see the WORLD notes).
- **Project-rule flag:** emotion/style tags (`[happy]`, `<|emotion:anger|>`, `emo_vector`) are label-driven controls. Existing notes (`chatterbox.md`, `cosyvoice2-2024.md`) judged this kind of control inadmissible for the affect pathway. Event tags (laugh, breath, sigh) are a different kind of input: discrete vocal events, not emotion labels. The voice session should decide which, if any, the engine may emit.

---

## 0. Ranked shortlist for the voice session

Ranked by non-verbal control and quality first, then local feasibility and licence.

1. **Ming-3.0-tts-0.5B**: 14 event tags plus emotion, speed, pitch and volume controls and free-form instructions; arena Elo 1179; MIT; MLX port with stated RTF 0.39 (8-bit, M4 Pro). No timings, so it needs an aligner. **Try first.**
2. **Breeze TTS 2**: arena Elo 1231, the best of the models that fit on the Mac. Event tags `(laugh)` `(sigh)` `(cough)` `(clears throat)` and voice direction. Weights are **research/non-commercial**. Ports: mlx-community/Breeze-TTS-2-mlx, and a GGUF q4 build of 2.4 GB. No Mac speed stated.
3. **Fish Audio S2 Pro**: free-form `[tag]` control with 15,000+ tags; Elo 1105; EmergentTTS win rate 81.88% (self-reported). 4B; Fish Audio Research Licence (**non-commercial**); mlx-community/fish-audio-s2-pro. Its memory use on 16 GB is untested.
4. **Higgs Audio v3 4B**: the broadest tag set (emotion × 21, style × 3, sfx × 9, calibrated prosody). Elo 1034; **research/non-commercial**; listed in mlx-audio.
5. **Chatterbox-Turbo (350M) / Nano (110M)**: 19 bracket tokens, including `[laugh]` `[sigh]` `[crying]` `[whispering]` `[gasp]`. MIT, small, has an MPS/CPU path and an mlx-audio port. But it was **retired in August 2026**.
6. **Orpheus 3B (finetune-prod)**: 8 tags (`<laugh>` `<chuckle>` `<sigh>` …); best open model on NVBench. 3B, Llama-derived, dormant; runs through mlx-audio's `llama` model.
7. **Step-Audio-EditX 3B**: *edits* existing audio by inserting paralinguistic events (`[Laughter]`, `[Breathing]`, `[Sigh]`, `[Uhm]` …); arena Elo 1101. CUDA only (12–16 GB GPU stated). Weights licence not stated.
8. **Maya1 3.3B**: description-based voice design plus `<laugh>` `<sigh>` `<whisper>` `<cry>` …; Elo 1050; Apache in metadata; 16 GB CUDA VRAM recommended. No Mac path documented.
9. **Dia 1.6B / Dia2**: Dia has 21 parenthesised non-verbals and NVBench F1 0.632, but it is dormant. Dia2 streams and **returns word timestamps**, but documents no non-verbal tags and requires CUDA.
10. **Fun-CosyVoice3-0.5B**: tokenizer has `[breath]` `[laughter]` `<laughter>…</laughter>` `[sigh]` `[cough]` `[quick_breath]` `[lipsmack]` `<strong>…</strong>`. Apache. NVBench (CosyVoice 2): naturalness 3.65, F1 0.463. No MLX port; Mac path **(unverified)**.

Also relevant, but not ranked above:
- OmniVoice: 13 tags; MPS documented; CC-BY-NC weights.
- IndexTTS-2/2.5: continuous 8-float emotion vector, no event tags; bilibili licence; CUDA.
- ZONOS3-Mini: continuous word-level steering such as `happy+3.5` and `whisper+4`; no laugh/sigh events; Apache; MLX.
- ChatTTS: `[laugh]` `[uv_break]`; CC BY-NC weights.
- Bark: dormant.
- Kokoro: no tags, but Elo 1061 and native phoneme timings. It remains the timing-safe baseline.

## 1. Comparison table

Licence column: "W" = weights, "C" = code. Status column: latest commit or model update, from a shallow git clone or the HF API.

| Model | Tags / controls (exact syntax) | Quality evidence (as stated by source) | Local / Mac path | Timings | Licence | Status |
|---|---|---|---|---|---|---|
| **Ming-3.0-tts-0.5B** (inclusionAI) | Inline, case-sensitive: `[Breathing]` `[Cough]` `[Sigh]` `[Laughter]` `[Uhm]` `[Surprise-ah]` `[Surprise-oh]` `[Dissatisfaction-hnn]` `[Confirmation-en]` `[Question-ei]` `[Question-ah]` `[Question-en]` `[Question-oh]` `[Question-huh]`. Controls: `emotion` 高兴/悲伤/愤怒/恐惧/厌恶/惊讶/中性 (happy, sad, angry, fear, disgust, surprise, neutral); `speed`, `pitch` and `volume` low/mid/high; free-form `instruction` | AA arena Elo 1179 ±12 (open list #4). NVBench PCER (EN, single tag) 37.0, against CosyVoice3 62.75 and Orpheus 71.92 (own table). Seed-TTS en WER 0.80% (own card) | mlx-audio ≥0.6.1. bf16: 3.0 GB, RTF ~1.0, peak 4.4 GB; 8-bit: 1.5 GB, RTF 0.39, peak 2.2 GB (both M4 Pro, mlx-community card). Reference code is CUDA | none | C MIT; W MIT | released 2026-10; repo 2026-11-19; active |
| **Breeze TTS 2** (BreezeBlue) | EN `(laugh)` `(cough)` `(clears throat)` `(sigh)`; ZH `[笑]` `[咳嗽]` `[清嗓子]` `[叹气]`. Voice direction (tone, emotion, pace); voice design from a description | AA Elo 1231 ±12 (highest open model that fits the Mac) | Official: CUDA, ~7.7 GiB eager. Ports: mlx-community/Breeze-TTS-2-mlx; GGUF via ggml/Vulkan (q4_k 2.4 GB; Metal **unverified**) | none | C Apache-2.0; **W research and non-commercial** | released 2026-08-25; active |
| **Fish Audio S2 Pro** | Free-form `[tag]`, "15,000+ unique tags": `[laughing]` `[chuckle]` `[sigh]` `[inhale]` `[exhale]` `[panting]` `[whisper]` `[low voice]` `[pause]` `[short pause]` `[emphasis]` `[sad]` `[angry]` `[excited]` `[clearing throat]` `[tsk]` …; `<\|speaker:N\|>` | AA Elo 1105. Self-reported: EmergentTTS 81.88% win rate; Seed-TTS en WER 0.99%; Audio Turing Test 0.515. NVBench's "Fish-Speech" (an older release) had low non-verbal scores: F1 0.432, NVV PE 1.01 | 4B. mlx-community/fish-audio-s2-pro (mlx-audio `fish_qwen3_omni`). Mac speed not stated | none | **W Fish Audio Research Licence (non-commercial)**; code Fish Audio Community Licence | weights 2026-03-11; repo 2026-10-30; active |
| Fish Audio **Drama 3** | Point tags such as `[sighs]` and `[laughs]`; multi-turn "director" revision; 16 speakers | AA Elo 1280 (#1) | 35B-A3B; int4 is 22.1 GB, so it **does not fit 16 GB**. An mlx-community 4-bit conversion exists | none | W research licence (int4 repo: community licence) | 2026-10; active |
| **Higgs Audio v3 4B** (Boson) | `<\|emotion:X\|>` with 21 values (elation, amusement, … sadness, shame, helplessness); `<\|style:singing\|>` `<\|style:shouting\|>` `<\|style:whispering\|>`; `<\|sfx:cough\|>` `<\|sfx:laughter\|>` `<\|sfx:crying\|>` `<\|sfx:screaming\|>` `<\|sfx:burping\|>` `<\|sfx:humming\|>` `<\|sfx:sigh\|>` `<\|sfx:sniff\|>` `<\|sfx:sneeze\|>`, each followed by an onomatopoeia ("Haha"); `<\|prosody:pitch_low\|>` (≈−3 st), `pitch_high` (≈+2.5 st), `speed_very_slow` … `speed_very_fast` (0.65–1.4×), `pause` (400–700 ms), `long_pause`, `expressive_high` / `expressive_low` | AA Elo 1034. Own card: judge win rate vs its baseline row, overall 53.65%, paralinguistics 68.57% (no tags used in that run). Seed-TTS WER 1.11 | mlx-audio `higgs_audio_v3` (bf16 upstream weights). Official path is SGLang-Omni on GPU | none | **W Boson Higgs TTS 3 Research and Non-Commercial License** | 2026-09-04; active |
| Higgs Audio v2 / v2.5 | Scene description in the system prompt; non-verbals emerge without tags **(unverified for tags)** | EmergentTTS (v2): overall 38.90%, paralinguistics 45.53% | mlx-audio `higgs_audio` (q8 build). README: GPU with 24 GB+ | none | W Boson Higgs Audio 2 Community Licence (Llama-3-based; 100k-user cap) | repo 2026-06 (archived docs) |
| **Chatterbox-Turbo / Nano** (Resemble) | Tokenizer added tokens: `[laugh]` `[chuckle]` `[sigh]` `[gasp]` `[cough]` `[clear throat]` `[sniff]` `[groan]` `[shush]` `[crying]` `[whispering]` `[angry]` `[fear]` `[surprised]` `[happy]` `[sarcastic]` `[dramatic]` `[narration]` `[advertisement]`. The README names only `[cough]` `[laugh]` `[chuckle]` "and more" | AA Elo 1023 (original Chatterbox, not Turbo). EmergentTTS (original): overall 24.49%, paralinguistics 17.32%. Podonos reports against ElevenLabs Turbo v2.5 and others (not read) | `device="mps"` or `"cpu"`; Nano runs "3x faster than realtime on 8 CPU cores"; mlx-audio `chatterbox_turbo` | none | C MIT; W MIT; Perth watermark on output | **retired August 2026**; last commit 2026-11-04 |
| **Orpheus 3B 0.1** (Canopy) | `tara: text`, with `<laugh>` `<chuckle>` `<sigh>` `<cough>` `<sniffle>` `<groan>` `<yawn>` `<gasp>` | NVBench EN: F1 0.728 (best open), naturalness 4.01, quality 4.11, NVV PE 3.31. EmergentTTS overall 29.44%, paralinguistics 48.57% | mlx-audio `llama` model (default `mlx-community/orpheus-3b-0.1-ft-bf16`). README: llama.cpp no-GPU path | none | W Apache-2.0 (HF metadata); Llama-3.2 base terms may apply **(unverified)** | 2025-12-05; dormant |
| **Step-Audio-EditX 3B** (StepFun) | Edits an *existing* clip: `--edit-type paralinguistic` with the target text, e.g. `…可行的，[Uhm]不过…`. Tags: `[sigh]` `[inhale]` `[laugh]` `[chuckle]` `[exhale]` `[clears throat]` `[snort]` `[giggle]` `[cough]` `[breath]` `[uhm]` `[Surprise-oh/ah/wa/yo]` `[Confirmation-en]` `[Dissatisfaction-hnn]` `[Question-ei/ah/en]`. Emotion edit (angry, happy, sad, …); style edit (whisper, serious, exaggerated, …); speed edit | AA Elo 1101 (Mar 2026 build) | "NVIDIA GPU with CUDA … required"; 12 GB minimum, 16 GB safer; AWQ 4-bit ~6–8 GB. No Mac path | none | C Apache-2.0; **W licence not stated on card (unverified)** | repo 2026-04-09; slow |
| **Maya1** (Maya Research) | `<description="…">` voice design, plus inline `<laugh>` `<laugh_harder>` `<chuckle>` `<giggle>` `<sigh>` `<exhale>` `<gasp>` `<gulp>` `<snort>` `<cry>` `<scream>` `<sing>` `<whisper>` `<angry>` `<excited>` `<sarcastic>` `<curious>` `<disappointed>` `<appalled>` `<mischievous>` (all seen in card examples; the card says "more than 20 emotions and vocal styles") | AA Elo 1050 | 3.3B Llama + SNAC. Card: "16 GB or more of VRAM on a CUDA-capable GPU". No MLX port in mlx-audio (only Maya2, which is Indic) | none | W Apache-2.0 (metadata; the card also points to separate component-licence notes) | card updated 2026-10-13 |
| **Dia 1.6B** (Nari) | `[S1]` / `[S2]`, plus `(laughs)` `(clears throat)` `(sighs)` `(gasps)` `(coughs)` `(singing)` `(sings)` `(mumbles)` `(beep)` `(groans)` `(sniffs)` `(claps)` `(screams)` `(inhales)` `(exhales)` `(applause)` `(burps)` `(humming)` `(sneezes)` `(chuckle)` `(whistles)`. README: use sparingly; unlisted tags may cause artefacts | NVBench EN: F1 0.632, naturalness 3.12, NVV PE 2.45 | README: "tested on only GPUs"; mlx-community/Dia-1.6B-fp16 | none | Apache-2.0 | 2025-11-19; dormant |
| **Dia2 1B/2B** | `[S1]` / `[S2]`; prefix-audio conditioning; non-verbal tags **not documented** | none stated | CUDA 12.8+ (CPU fallback); no MLX | **word timestamps** (Mimi ~12.5 Hz frames) | Apache-2.0 | 2025-11-29; dormant |
| **Fun-CosyVoice3-0.5B-2512** | `You are a helpful assistant.<\|endofprompt\|>` instruction prefix; tokens `[breath]` `[quick_breath]` `[laughter]` `<laughter>…</laughter>` `[sigh]` `[cough]` `[noise]` `[hissing]` `[vocalized-noise]` `[lipsmack]` `[mn]` `[clucking]` `[accent]` `<strong>…</strong>`; also ARPAbet `[AA1]` and pinyin pronunciation tokens | README Seed test-en WER 2.24 / SS 71.8. NVBench (CosyVoice 2): F1 0.463, naturalness 3.65. Ming table: CosyVoice3 PCER 62.75 (EN single) | PyTorch / vLLM / TRT-LLM; no MLX port; Mac **(unverified)** | none | Apache-2.0 (code and weights) | 2026-05-26; slow |
| **OmniVoice** (k2-fsa) | `[laughter]` `[sigh]` `[confirmation-en]` `[question-en]` `[question-ah]` `[question-oh]` `[question-ei]` `[question-yi]` `[surprise-ah]` `[surprise-oh]` `[surprise-wa]` `[surprise-yo]` `[dissatisfaction-hnn]`; voice-design attributes (gender, age, pitch, accent, whisper); CMU `[B EY1 S]` | Ming card: SeedTTS WER 1.21. Not on the AA list I read | README: `device_map="mps"`; mlx-community/OmniVoice-bf16 | none | C Apache-2.0; **W CC-BY-NC** (Emilia data) | 2026-11-20; active |
| **IndexTTS-2 / 2.5** (bilibili) | No event tags. `emo_vector=[happy, angry, sad, afraid, disgusted, melancholic, surprised, calm]` (8 floats); `emo_alpha`; `emo_audio_prompt`; `use_emo_text` / `emo_text`; `duration_factor` 0.5–2.0 (2.5) | Higgs v3 card: overall 31.12%, paralinguistics 42.50% | CUDA-oriented README. mlx-audio has an `indextts` port (version **unverified**; no emotion API seen) | none | bilibili Model Use Licence (custom; 100M-MAU clause; must not be used to improve other models except non-commercial ones) | 2.5 released 2026-08-10; repo 2026-09-30 |
| **ZONOS3-Mini** (Zyphra) | Continuous activation steering at word level: `happy+3.5`, `angry+3.5`, `scared+8`, `arousal+1`, `pace−2/+2`, `whisper+4`. "No dedicated breathiness control"; no laugh/sigh events mentioned | Blog: #1 open on Zyphra's own "Capability Index" (no numbers) | MLX (mlx-community/ZONOS3-Mini); "<150 ms" first audio on M3 MacBook Air (blog) | not stated | W Apache-2.0; C MIT | 2026-11-17; active |
| ChatTTS (2noise) | `[uv_break]` `[laugh]` `[lbreak]`; `prompt='[oral_0-9][laugh_0-2][break_0-7]'` | NVBench EN: F1 0.664 but coverage 0.02; naturalness 3.30 | PyTorch; Mac **(unverified)** | none | C AGPLv3+; **W CC BY-NC 4.0** | 2026-04-11; slow |
| Bark (Suno) | `[laughter]` `[laughs]` `[sighs]` `[music]` `[gasps]` `[clears throat]`, `—`/`...` hesitations | NVBench EN: naturalness 2.75; EmergentTTS 9.02% | mlx-audio `bark` | none | MIT | 2024-04-05; dormant |
| Qwen3-TTS 1.7B VoiceDesign / CustomVoice | Natural-language `instruct` only (e.g. "Very happy."); no event tokens documented | NVBench (prompt-based): best intelligibility among prompt models (paper text) | mlx-audio (bf16 / 8-bit) | none; Qwen3-ForcedAligner as companion | Apache-2.0 | 2026-03-17; slow |
| NeuTTS-2E | `emotion="happy"` (6 emotions plus neutral), 4 fixed speakers | none stated | GGUF / llama.cpp | none | NeuTTS Open License 1.0 | 2026-07-22; slow |
| Kyutai TTS 1.6B / Pocket / Phonon 31M | No tags; expressivity comes from the voice prompt (e.g. Expresso "happy" voices) | Phonon 31M AA Elo 1108; Kyutai TTS EmergentTTS 21.94% | MLX / CPU (see B2) | Kyutai TTS: **word timestamps** | CC-BY-4.0 / Apache (Phonon 31M) | active |
| Kokoro-82M (current) | none (`voice`, `speed`) | AA Elo 1061; EmergentTTS 25.89% overall, **5.89% paralinguistics** | pip / MLX / ONNX / Core ML | **phoneme + word** | Apache-2.0 | 2025-08 (lib) |
| StyleTTS 2 | none (style vector) | AA Elo 887; CMOS +0.28 vs LJSpeech (paper) | PyTorch | durations internal | C MIT (phonemizer GPL) | 2024-03; dormant |
| **ElevenLabs v3/v4** (cloud reference) | `[laughs]` `[laughs harder]` `[starts laughing]` `[wheezing]` `[whispers]` `[sighs]` `[exhales]` `[sarcastic]` `[curious]` `[excited]` `[crying]` `[snorts]` `[mischievously]` | NVBench: best overall subjective scores (EN naturalness 4.60, F1 0.720) | cloud only | (API alignment, not checked) | commercial | docs say v4 is preferred over v3 |
| MiniMax speech-02-hd (cloud reference) | interjection syntax not checked **(unverified)** | EmergentTTS 36.77% | cloud only | — | commercial | — |

---

## 2. Tag-capable models: entries

### Ming-3.0-tts (0.5B dense; "tiny" 7.9B-A1.3B MoE)
- **What it does:** Qwen2.5-0.5B-based TTS with a DiT head, outputting 44.1 kHz. Supports zero-shot cloning, built-in voices, voice design, free-form instructions, emotion/speed/pitch/volume controls and 14 inline paralinguistic tags. Tags "are routed around text normalization, so they reach the model unchanged. Tags are case-sensitive and must include the brackets." The tiny MoE adds multi-speaker dialogue.
- **Link:** https://github.com/inclusionAI/Ming-3.0-tts · https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B · MLX: https://huggingface.co/mlx-community/Ming-3.0-tts-0.5B-8bit
- **Licence:** code MIT; weights MIT (HF metadata and the MLX cards).
- **Status:** released 2026-10 (README news). Repo latest commit 2026-11-19; HF updated 2026-11-19. Active. Usable tool, though the reference inference pins torch 2.6 / CUDA 12.4.
- **Hardware:** mlx-community cards: bf16 3.0 GB, RTF about 1.0, peak 4.4 GB; 8-bit 1.5 GB, RTF 0.39, peak 2.2 GB (M4 Pro). The MLX card says "mlx-audio 0.6.0 and earlier load the model but say the wrong words". The MLX port does not yet extract the CAM++ speaker embedding used for the emotion, attribute and dialect tasks. Cloning works from reference audio and transcript alone, so on MLX the emotion task may be incomplete **(unverified)**. M1 Pro speed not stated.
- **Quality evidence:** Artificial Analysis Speech Arena Elo 1179 ±12. Its own README (October 2026) claims "1st among open-weights on Controlled Voice" (Elo 1069) and "1st overall on Pronunciation Robustness" (93.2%). On its own NVBench table, PCER (tag-error rate; lower is better) is 22.80 (ZH single) / 37.00 (EN single) for 0.5B, against CosyVoice3 57.69 / 62.75 and Orpheus 88.77 / 71.92. Tiny scores lower still (17.23 / 32.95).
- **Could replace or serve in this project:** the strongest candidate for a voice that laughs, sighs, breathes and hesitates on the Mac's own framework (MLX, same as STT), under a clean licence. Its tag set lacks crying, whisper and sniff as events. Whisper and timbre go through voice design or instructions. It gives no timings, so the mouth needs an aligner (§3) or audio-driven visemes.
- **Verdict:** **adopt for evaluation (first candidate)**: best mix of event tags, arena quality, MIT licence and an existing MLX port.

### Breeze TTS 2 (BreezeBlue)
- **What it does:** bilingual EN/ZH TTS with voice clone, voice design, "voice direction" (steer tone, emotion, pace and delivery of a cloned voice) and inline vocal events: English `(laugh)`, `(cough)`, `(clears throat)`, `(sigh)`; Chinese `[笑]`, `[咳嗽]`, `[清嗓子]`, `[叹气]`. The audio tokenizer is from Qwen3-TTS.
- **Link:** https://huggingface.co/BreezeBlue/Breeze-TTS-2 · https://github.com/breezeblue-ai/breeze-tts
- **Licence:** code Apache-2.0. Weights, derivatives and **self-hosted outputs: research and non-commercial only**.
- **Status:** weights released 2026-08-25; HF updated 2026-09-09. Active.
- **Hardware:** official path needs Linux and a CUDA GPU; ~7.7 GiB eager. Community ports: `mlx-community/Breeze-TTS-2-mlx` (in mlx-audio, `breeze_tts`), and `HoppouAI/Breeze-TTS-2.cpp` GGUF (ggml + Vulkan, CPU fallback; q8_0 3.3 GB, q4_k 2.4 GB; "about 2x realtime at Q8_0 on an RTX 3060"). No Mac numbers.
- **Quality evidence:** AA Speech Arena Elo 1231 ±12. Behind it are only Fish Drama 3 and Drama 3 Preview, both too large for this Mac.
- **Could replace or serve in this project:** if arena-level naturalness matters more than licence, this is the best voice that could plausibly fit 16 GB. It has only four English event tags. It gives no timings.
- **Verdict:** **adapt / benchmark against Ming** (non-commercial research use is acceptable here; state it).

### Fish Audio S2 Pro (and Drama 3, OpenAudio S1-mini)
- **What it does:** a 4B dual-AR TTS with free-form inline `[tag]` instructions ("15,000+ unique tags") and multi-speaker `<|speaker:N|>`. Drama 3 (35B-A3B) adds director revisions and infilling.
- **Link:** https://github.com/fishaudio/fish-speech · https://huggingface.co/fishaudio/s2-pro · https://huggingface.co/fishaudio/drama-3
- **Licence:** S2 Pro and Drama 3 weights: Fish Audio Research Licence; "Research and non-commercial use is permitted free of charge". The codebase is under the Fish Audio Community Licence. S1-mini: CC-BY-NC-SA-4.0 (HF metadata; card gated, not read).
- **Status:** repo 2026-10-30, active. S2 Pro weights 2026-03-11. Drama 3 2026-10.
- **Hardware:** S2 Pro: "RTF 0.195, ~100 ms to first audio" on a single H200. mlx-audio port `mlx-community/fish-audio-s2-pro`; no Mac speed stated. Drama 3 int4 is 22.1 GB, so it does not fit 16 GB.
- **Quality evidence:** AA Elo: S2 Pro 1105, Drama 3 1280, OpenAudio S1 Mini 1044. Self-reported (README): EmergentTTS win rate 81.88%; Seed-TTS en WER 0.99%; Audio Turing Test 0.515. NVBench evaluated an older "Fish-Speech" release, with poor non-verbal results (EN F1 0.432, NVV PE 1.01); it does not say which version.
- **Could replace or serve in this project:** the most open-ended tag control (any bracketed phrase, e.g. `[whisper in small voice]`, `[pitch up]`). At 4B it is the heaviest candidate that might still run on the Mac.
- **Verdict:** **adapt / benchmark** if Ming's tag set proves too narrow; check memory on 16 GB first.

### Higgs Audio v3 TTS 4B (Boson AI)
- **What it does:** an LLM TTS (Higgs tokenizer: 8 codebooks at 25 fps, 24 kHz) for 100+ languages. Inline tokens use `<|category:value|>`: 21 emotions; style singing/shouting/whispering; 9 sound effects, each followed by an onomatopoeia ("Pair each token with the matching onomatopoeia immediately after it", e.g. `<|sfx:laughter|>Hehe`); and prosody with stated effects (≈0.65×–1.4× speed, ≈−3/+2.5 semitones, 400–700 ms and 700–1500 ms pauses, expressive high/low). Delivery tokens go at the start of the input; positional tokens go inline.
- **Link:** https://huggingface.co/bosonai/higgs-audio-v3-tts-4b (resolves to `bosonai/higgs-tts-3-4b`) · https://github.com/boson-ai/higgs-audio
- **Licence:** weights under the **Boson Higgs TTS 3 Research and Non-Commercial License** (a separate "Creator Use Grant" does not cover embedding it in a product).
- **Status:** HF updated 2026-09-04. The repo now only points to v3 (last commit 2026-06-04).
- **Hardware:** official path is SGLang-Omni on GPU (Docker `--gpus all`); mlx-audio lists `higgs_audio_v3`. No Mac numbers. 4B parameters.
- **Quality evidence:** AA Elo 1034 ±12. Own card (judge preference against its baseline row, "no inline control tags inserted"): overall 53.65%, paralinguistics 68.57%, against Fish S2 Pro 43.80/53.75 and Qwen3-TTS-1.7B 38.84/44.29.
- **Could replace or serve in this project:** the only model whose prosody tokens are calibrated in physical units. But they are bins, not continuous values, and the emotion tokens are labels (project-rule flag).
- **Verdict:** **watch / secondary benchmark**: richest vocabulary, but lower arena rank, 4B, NC licence.

### Chatterbox-Turbo / Chatterbox-Nano (Resemble AI)
- **What it does:** 350M (Turbo) and 110M (Nano) English cloning TTS with a one-step distilled decoder and "native" paralinguistic tags. The HF tokenizer's `added_tokens.json` holds 19 bracket tokens (listed in the table). The README names `[cough]`, `[laugh]` and `[chuckle]` "and more".
- **Link:** https://github.com/resemble-ai/chatterbox · https://huggingface.co/ResembleAI/chatterbox-turbo
- **Licence:** code MIT; weights MIT; outputs carry the Perth watermark.
- **Status:** "As of August 2026, Chatterbox is retired research and is no longer maintained" (README); last commit 2026-11-04. Archived in effect.
- **Hardware:** `device="cuda" | "cpu" | "mps"`. Nano runs "3x faster than realtime on 8 CPU cores". mlx-audio has `chatterbox_turbo`.
- **Quality evidence:** AA Elo 1023 (original 0.5B Chatterbox). EmergentTTS (original): overall 24.49%, paralinguistics 17.32%. No independent Turbo numbers read; the Podonos reports are linked but not read.
- **Could replace or serve in this project:** the cheapest tag-capable model, with a permissive licence and an MPS/CPU path. It is unmaintained.
- **Verdict:** **adapt only as a fallback** (retired upstream).

### Orpheus TTS (Canopy Labs)
- **What it does:** Llama-3B speech LLM emitting SNAC codes. The finetune-prod prompt is `{voice}: text` (voices tara, leah, jess, leo, dan, mia, zac, zoe) with tags `<laugh>`, `<chuckle>`, `<sigh>`, `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`, `<gasp>`. There is also a multilingual research family.
- **Link:** https://github.com/canopyai/Orpheus-TTS · https://huggingface.co/canopylabs/orpheus-3b-0.1-ft
- **Licence:** code Apache-2.0; HF metadata apache-2.0 (gated "auto"). Llama-3.2-3B lineage, so Llama terms may also apply **(unverified)**.
- **Status:** last commit 2025-12-05. Dormant. The smaller sizes on the roadmap were never released.
- **Hardware:** mlx-audio `llama` model (default tokenizer `mlx-community/orpheus-3b-0.1-ft-bf16`); README documents a llama.cpp no-GPU path.
- **Quality evidence:** NVBench (independent): EN precision 0.687, recall 0.774, **F1 0.728 (best of all tag-based systems in EN)**; naturalness 4.01, quality 4.11, NVV PE 3.31 (second only to ElevenLabs). On ZH it is weaker (F1 0.625). EmergentTTS: overall 29.44%, paralinguistics 48.57%.
- **Could replace or serve in this project:** the best independently measured open model at actually producing the requested non-verbal. It is 3B, dormant and has no timings.
- **Verdict:** **adapt / benchmark** as the "proven non-verbal" reference against Ming.

### Step-Audio-EditX (StepFun)
- **What it does:** a 3B LLM audio model for *iterative editing* of existing speech: emotion (angry, happy, sad, excited, fearful, surprised, disgusted …), style (whisper, serious, exaggerated, older, child …), speed, denoise, VAD, and paralinguistic insertion. You give the prompt audio and its text, plus the new text with a tag at the target position. Tags (Jan 2026 build): `[sigh]` `[inhale]` `[laugh]` `[chuckle]` `[exhale]` `[clears throat]` `[snort]` `[giggle]` `[cough]` `[breath]` `[uhm]` plus Chinese-style interjections (`[Surprise-oh]`, `[Question-ei]` …). It also does zero-shot cloning TTS.
- **Link:** https://github.com/stepfun-ai/Step-Audio-EditX · https://huggingface.co/stepfun-ai/Step-Audio-EditX · arXiv:2511.03601
- **Licence:** code Apache-2.0; the weights licence is not stated on the card **(unverified)**.
- **Status:** repo 2026-04-09; weights 2026-02-14. Slow.
- **Hardware:** "An NVIDIA GPU with CUDA support is required"; 12 GB minimum, 16 GB safer; AWQ 4-bit ~6–8 GB. No Mac path.
- **Quality evidence:** AA Elo 1101 (Mar 2026 build).
- **Could replace or serve in this project:** in principle it could add a laugh or breath to a Kokoro sentence after synthesis, keeping Kokoro's timings for the unchanged words. But editing regenerates the clip through its own decoder, so the original sample-exact timings would no longer hold **(inference)**. Not usable on this Mac.
- **Verdict:** **skip** for live use. Note it as an offline data-augmentation option on the GPU cloud.

### Maya1 (Maya Research)
- **What it does:** 3.3B Llama-style decoder emitting SNAC codes (24 kHz). It combines a natural-language voice description (`<description="…">`) with inline markers. Markers seen in the card: `<laugh>` `<laugh_harder>` `<chuckle>` `<giggle>` `<sigh>` `<exhale>` `<gasp>` `<gulp>` `<snort>` `<cry>` `<scream>` `<sing>` `<whisper>` and emotion markers. The card says markers "request expressive behavior near the relevant content, rather than specifying an exact acoustic timestamp".
- **Link:** https://huggingface.co/maya-research/maya1
- **Licence:** Apache-2.0 in metadata; the card refers to separate component-licence notes (not fully read).
- **Status:** card updated 2026-10-13.
- **Hardware:** "16 GB or more of VRAM on a CUDA-capable GPU with BF16 support". vLLM streaming. No MLX port found (mlx-audio has Maya2, which is Indic).
- **Quality evidence:** AA Elo 1050 ±11.
- **Verdict:** **skip**: CUDA-sized 3B with lower arena rank than Ming; offers nothing Ming or Orpheus lacks.

### Dia (1.6B) and Dia2 (1B/2B), Nari Labs
- **What it does:** Dia is a dialogue TTS with `[S1]`/`[S2]` and 21 parenthesised non-verbals. Dia2 is a streaming dialogue TTS that "can start generating as the first few words are given". Its `GenerationResult` includes "word timestamps relative to Mimi's ~12.5 Hz frame rate". Dia2's README lists no non-verbal tags.
- **Link:** https://github.com/nari-labs/dia · https://github.com/nari-labs/dia2 · https://huggingface.co/nari-labs/Dia2-2B
- **Licence:** Apache-2.0 (both).
- **Status:** Dia 2025-11-19; Dia2 2025-11-29. Both dormant.
- **Hardware:** Dia was "tested on only GPUs"; mlx-community/Dia-1.6B-fp16 exists. Dia2 requires CUDA 12.8+ and falls back to CPU; no MLX.
- **Quality evidence:** NVBench (Dia): EN F1 0.632, coverage 0.29 (widest tag set tested), naturalness 3.12, quality 2.82.
- **Could replace or serve in this project:** Dia2 is the only expressive model here that emits word timings natively. Whether it honours Dia-style `(laughs)` is **unverified**.
- **Verdict:** **skip** (dormant, CUDA, low NVBench naturalness). Dia2 is worth one test only if native word timings outweigh everything else.

### Fun-CosyVoice 3 (0.5B-2512), Alibaba
- **What it does:** LLM + flow-matching TTS (see `research/mechanism/notes/cosyvoice2-2024.md` for the CosyVoice 2 mechanism). It uses the instruction prefix `You are a helpful assistant. …<|endofprompt|>` and a fixed instruction list (`cosyvoice/utils/common.py`): dialects, loud/soft, fast/slow, happy/sad/angry, role-play. Inline tokens in `CosyVoice3Tokenizer`: `[breath]` `[quick_breath]` `[laughter]` `<laughter>…</laughter>` `[sigh]` `[cough]` `[noise]` `[hissing]` `[vocalized-noise]` `[lipsmack]` `[mn]` `[clucking]` `[accent]` `<strong>…</strong>`, plus ARPAbet and pinyin tokens. Code comment: "non-chat model, all these special tokens keep randomly initialized" (it refers to the tokenizer's added tokens; whether all are trained is **unverified**).
- **Link:** https://github.com/FunAudioLLM/CosyVoice · https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- **Licence:** Apache-2.0 (code and weights).
- **Status:** repo 2026-05-26 (slow); weights 2026-02-03.
- **Hardware:** PyTorch, vLLM, TRT-LLM; no MLX port in mlx-audio's model list. Mac **(unverified)**.
- **Quality evidence:** README Seed-TTS test-en WER 2.24, SS 71.8 (RL model 1.68 / 69.5). NVBench (CosyVoice 2): EN F1 0.463, naturalness 3.65, quality 3.92. Ming's NVBench table: CosyVoice3 EN-single PCER 62.75, against Ming 37.00.
- **Verdict:** **skip**: Ming (also a Qwen2.5-0.5B backbone) scores better on the same tag test and has an MLX port.

### OmniVoice (k2-fsa)
- **What it does:** diffusion-LM-style zero-shot TTS for 600+ languages. Supports `[laughter]`, `[sigh]` and 11 interjection tags, voice design (gender, age, pitch, accent, whisper) and CMU-phoneme overrides.
- **Link:** https://github.com/k2-fsa/OmniVoice
- **Licence:** code Apache-2.0; "The pre-trained model is licensed under the CC-BY-NC due to constraints from its training data (e.g., Emilia)" (HF card).
- **Status:** 2026-11-20. Active.
- **Hardware:** README: "Apple Silicon users: use device_map="mps"". mlx-community/OmniVoice-bf16.
- **Verdict:** **watch**: only two English events (laughter, sigh); no arena evidence read.

### IndexTTS-2 / 2.5 (bilibili)
- **What it does:** AR zero-shot TTS with timbre/emotion disentanglement. Emotion comes from a reference clip, an 8-float vector (`emo_vector`, order `[happy, angry, sad, afraid, disgusted, melancholic, surprised, calm]`) scaled by `emo_alpha`, or text via a Qwen emotion model. 2.5 adds `duration_factor` (0.5–2.0×). There are **no non-verbal event tags**.
- **Link:** https://github.com/index-tts/index-tts · https://huggingface.co/IndexTeam/IndexTTS-2.5
- **Licence:** bilibili Model Use Licence Agreement (custom). Royalty-free, but with a 100M-MAU clause and no use to improve other models except bilibili's own or non-commercial ones.
- **Status:** 2.5 released 2026-08-10; repo 2026-09-30.
- **Hardware:** CUDA-oriented (FP16/BF16, DeepSpeed, CUDA kernels). Mac **(unverified)**.
- **Verdict:** **skip** for non-verbal needs. Its continuous emotion vector is still a label space (project-rule flag).

### ZONOS3-Mini (Zyphra)
- **What it does:** 100M-active TTS (44.1 kHz) with cloning and voice design. Emotion, pace, projection and liveliness are steered by *activation steering* with signed strengths, down to individual words (blog examples: `happy+3.5`, `scared+8`, `pace−2`, `whisper+4`). "No dedicated breathiness control." Laughter and sighs are not mentioned.
- **Link:** https://huggingface.co/Zyphra/ZONOS3-Mini · https://www.zyphra.com/our-work/zonos3-mini
- **Licence:** weights Apache-2.0; reference implementation MIT.
- **Status:** HF 2026-11-17. Active.
- **Hardware:** MLX (mlx-audio `zonos3`); "<150 ms" time to first audio on an M3 MacBook Air (blog); runs in the browser.
- **Could replace or serve in this project:** not a non-verbal model, but the only new model with **continuous, word-level** controls. That is closer to the engine's per-channel design than labelled tags, although its axes are still named emotions.
- **Verdict:** **watch** (not for laughs and sighs; interesting for continuous delivery control).

### Smaller or older tag systems
- **ChatTTS:** `[uv_break]`, `[laugh]`, `[lbreak]` inline; `[oral_N][laugh_N][break_N]` refine prompt. Code AGPLv3+; weights CC BY-NC 4.0. NVBench EN F1 0.664, but at only 2% coverage. **Skip.**
- **Bark:** `[laughter]`, `[laughs]`, `[sighs]`, `[gasps]` …; MIT; dormant since 2024-04. NVBench naturalness 2.75. **Skip.**
- **NeuTTS-2E:** 6 categorical emotions, 4 fixed speakers; NeuTTS Open License 1.0. **Skip.**
- **Spark-TTS:** gender/pitch/speed attributes, no events; weights CC-BY-NC-SA. **Skip** (already in B2).
- **Sesame CSM-1B, Kyutai TTS, Pocket TTS, Phonon, Qwen3-TTS, VibeVoice, MOSS-TTS / TTSD, Voxtral TTS (CC-BY-NC), Magpie (NVIDIA Open Model License):** no documented non-verbal tags (READMEs and cards read). VibeVoice-TTS-1.5B's demo is "Disabled" after misuse. **Skip for this choice.** Phonon 31M is notable for quality at its size: AA Elo 1108, Apache, built on Pocket TTS.
- **Kokoro-82M (current):** no tags. AA Elo 1061 (above Maya1, Higgs v3 and Chatterbox). EmergentTTS paralinguistics win rate 5.89% (it cannot do non-verbals). Native phoneme timings. **Keep as the timing-safe baseline.**

### Research to track (no usable code found)
- **NVBench** (arXiv:2604.16211, 2026-04-21): a benchmark for non-verbal TTS (tag coverage, precision/recall/F1, NTD, naturalness, quality, NVV perceptual score). Use its protocol for the voice session's own A/B.
- **NVV-Locator** (arXiv:2609.09940, 2026-09-09): predicts word timestamps, 26 non-verbal categories and event boundaries jointly. 71.0% micro-F1 and 59.6 ms macro mean absolute boundary error on NVV-TimeBench. This is exactly the missing "where is the laugh" timing; no code link on the arXiv page.
- **NVVSpeech Challenge 2026 overview** (arXiv:2610.16076): reports "persistent recognition difficulties with breath and gasp" and a trade-off between intelligibility and acoustic quality in non-verbal generation.
- **Emilia2** (arXiv:2611.13614): 229k h, with non-verbal tags for 933k examples. A future training source (licence not read).
- **EARS non-verbal emotional TTS** (arXiv:2605.25504): tags encode non-verbal type, frequency and duration; eMOS 4.20, with "minor trade-offs in perceived naturalness".

---

## 3. Timings: aligners for arbitrary TTS output

Tag models return audio only, so the viseme track needs timings recovered from audio and transcript. Non-verbal tags must be stripped from the transcript before alignment. They then show up as unaligned gaps (laugh, breath) between words. Telling which gap is which needs an NVV-Locator-type model or simple energy/voicing rules **(inference)**.

### Qwen3-ForcedAligner-0.6B
- **What it does:** "timestamp prediction for arbitrary units within up to 5 minutes of speech in 11 languages", at word or character level.
- **Link:** https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B · MLX: `mlx-community/Qwen3-ForcedAligner-0.6B-8bit` (mlx-audio)
- **Licence:** Apache-2.0.
- **Status:** HF 2026-01-30; the mlx-audio port is active.
- **Hardware:** 0.6B; MLX 8-bit on the Mac.
- **Quality evidence (own card, AAS ms, lower is better; MFA-labelled raw test):** English 37.5, against WhisperX 92.1 and NFA 107.5. Average 42.9, against NFA 129.8 and WhisperX 133.2.
- **Verdict:** **adopt for word timings** (Apache, MLX, best stated accuracy). It does not give phonemes, so a word-to-phoneme split is still needed (e.g. Kokoro/misaki phonemes with proportional durations, or a phone aligner) **(inference)**.

### Montreal Forced Aligner (MFA)
- **What it does:** Kaldi-based forced aligner giving word and **phone** intervals (TextGrid); trainable on your own data.
- **Link:** https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner
- **Licence:** code MIT. Pretrained English acoustic model and dictionary licences not checked **(unverified)**.
- **Status:** last commit 2026-11-24; PyPI 3.4.5 on 2026-11-25. Active. Production-grade research tool.
- **Hardware:** CPU; installed via conda-forge. An Apple-silicon conda build is **(unverified)**.
- **Verdict:** **adopt for phone-level timings** (offline or per sentence). It is the reference the Qwen aligner's own benchmark is labelled with.

### wav2vec2 espeak phoneme CTC + `torchaudio.functional.forced_align`
- **What it does:** a phoneme-recognition CTC model (e.g. `facebook/wav2vec2-lv-60-espeak-cv-ft` or `facebook/wav2vec2-xlsr-53-espeak-cv-ft`) whose emissions are force-aligned to an espeak IPA phoneme sequence. This gives phone timings directly in the IPA family Kokoro already uses.
- **Licence:** weights Apache-2.0 (HF metadata, both models). torchaudio BSD. espeak-ng (needed to phonemise) is GPL.
- **Status:** models from 2021–2023 (stable). `forced_align` is still present in torchaudio 2.11.1 (checked here).
- **Verdict:** **adapt**: the licence-clean phone-level path inside the existing Python/PyTorch stack. Calibrate its offset (see the measurement below).

### ctc-forced-aligner (MahmoudAshraf97) and torchaudio MMS_FA
- **What it does:** CTC forced alignment with MMS / wav2vec2 models; word, character and sentence output; 1,130 languages. Its default model is `MahmoudAshraf/mms-300m-1130-forced-aligner`.
- **Licence:** code BSD-2-Clause. **Default model CC-BY-NC-4.0.** torchaudio's `MMS_FA` bundle is also "CC-BY-NC 4.0" (torchaudio docstring). Caution: PyPI `ctc-forced-aligner` 1.0.2 is a *different* fork (deskpai, ONNX model); the upstream installs from git.
- **Status:** upstream last commit 2026-11-25 (active).
- **Verdict:** **adapt (research use)**: works on CPU; non-commercial weights; the timing bias was measured below.

### NeMo Forced Aligner (NFA)
- **What it does:** aligns with NeMo CTC/hybrid ASR models; word, token and segment timestamps.
- **Licence:** Apache-2.0 (nemo-toolkit).
- **Status:** nemo-toolkit 3.0.0 on 2026-08-07.
- **Hardware:** heavy dependency; CPU possible **(unverified on Mac)**.
- **Quality:** AAS 107.5 ms English (Qwen card).
- **Verdict:** **skip**: heavier and less accurate than the Qwen aligner by that table.

### Charsiu, WhisperX, whisper-timestamped
- **Charsiu:** wav2vec2 phone aligner. Code MIT; HF models carry no licence tag; last commit 2022-09-18 (dormant). **Skip.**
- **WhisperX:** BSD-2-Clause; active (2026-11-21); word alignment through wav2vec2 models. AAS 92.1 ms in English per the Qwen card. **Skip** in favour of the Qwen aligner.
- **whisper-timestamped:** AGPL-3.0. **Skip.**

### Measured here: Kokoro native timings against MMS_FA on the same audio
- **What ran (2026-12-01, 09:03–09:04 UTC):**
  - Environment: container CPU (4 threads, Linux x86), uv venv with Python 3.12, torch 2.15.0, torchaudio 2.11.1, kokoro 0.9.4.
  - Script: `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d3/scripts/kokoro_mmsfa.py`.
  - Kokoro `KPipeline(lang_code='a')`, voice `af_bella`, text: "Well, I suppose that is one way to look at it. Honestly, I didn't expect you to say that!" (6.275 s of audio).
  - Word `start_ts`/`end_ts` were taken from Kokoro's tokens. The 24 kHz audio was resampled to 16 kHz and aligned with `torchaudio.pipelines.MMS_FA` (word list in lowercase, no star token).
- **Result** (`/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d3/exp/kokoro_mmsfa_result.json`; audio `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d3/exp/kokoro_bella.wav`):
  - All 19 words matched.
  - Word-start offset (aligner minus Kokoro) was **always positive, 38 to 137 ms**; mean 68.2 ms, median 58.4 ms.
  - Mean absolute word-end difference: 65.1 ms.
  - Kokoro's first word starts at 0.400 s. The first sample above 0.02 amplitude is at 0.413 s; the aligner says 0.441 s. So Kokoro's own starts track the acoustic onset, and the CTC aligner lags.
  - Kokoro word ends include the following pause ("it": Kokoro 2.675–3.150 s, aligner 2.727–2.827 s), so aligner ends are tighter at phrase ends.
  - Speed:
    - MMS_FA alignment: 3.05 s for 6.3 s of audio (CPU).
    - MMS_FA load: 56 s, including a 1.2 GB first download.
    - Kokoro load: 4.0 s.
    - Kokoro synthesis: 7.25 s for 6.3 s of audio (cold first call; the earlier check in `scratchpad/checks/log.md` measured RTF 0.43 warm).
- **Reading:**
  - A CTC aligner on TTS audio gives usable word order and coarse boundaries, but with a systematic lag of tens of ms. That lag is visible on a 30 Hz mouth (one frame is 33 ms). Calibrate a constant offset per aligner on Kokoro audio, where ground truth exists, before applying it to a tag model's audio **(inference from one sentence; one voice; n=19 words)**.
  - Not run: Qwen3-ForcedAligner and MFA. That is the next test, on the same file.

---

## 4. WORLD (pyworld) re-rendering: possible conflicts (all **inference**, no source tested this)
- **Non-verbal segments:**
  - Laughter, breaths, sighs and coughs are largely aperiodic or irregularly voiced.
  - WORLD's F0 estimators (DIO/Harvest) will mark much of them unvoiced or produce jumpy F0.
  - Re-imposing a phrase pitch contour or rate warp across a laugh will alter its character, or turn a breath into a voiced buzz if voicing is mis-estimated.
  - Safer: find the non-verbal spans (aligner gaps or event boundaries) and pass them through untouched, or apply loudness only.
- **Codec output:**
  - Most tag models decode through neural codecs or vocoders (SNAC 24 kHz: Orpheus, Maya1; Mimi: Dia/Dia2; Higgs tokenizer 25 fps; Ming's DiT head at 44.1 kHz).
  - Codec artefacts (phasey high band, smeared onsets) can bias WORLD's aperiodicity (D4C) and spectral envelope (CheapTrick), and larger F0 shifts may expose them.
  - Kokoro's iSTFTNet-style decoder gives WORLD cleaner input. Kokoro also allows the internal F0/energy edit route (`kokoro-82m.md`, 2026-11-28 update), which tag models do not.
- **Sample rates:** Ming outputs 44.1 kHz and the others 24 kHz. Choose WORLD frame period and FFT size per rate, and resample before analysis.
- **Double prosody:**
  - Emotion/style tags and the WORLD re-render both move pitch and rate. If the engine owns pitch, loudness and rate, the TTS should be asked for a neutral delivery, with only event tags.
  - Otherwise the two layers fight; the Higgs `pitch_*` and `speed_*` tokens and Ming's `pitch`/`speed` controls are the obvious overlaps.

---

## 5. Evaluation tools the voice session could adopt (offline analysis only)

### UTMOS22 (SpeechMOS) and UTMOSv2
- **What it does:** predicts naturalness MOS. UTMOS22 is loaded via `torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong")`. UTMOSv2 was the "VoiceMOS Challenge 2024 Track1" system (README).
- **Link:** https://github.com/tarepan/SpeechMOS · https://github.com/sarulab-speech/UTMOSv2
- **Licence:** code MIT (both). Weights licence not stated in the READMEs read **(unverified)**.
- **Status:** SpeechMOS 2023-10-24 (dormant); UTMOSv2 2026-04-02 (slow).
- **Verdict:** **adopt** for A/B triage. Predictors trained on read speech may score laughter and breaths as degradation **(inference)**, so score with and without non-verbal spans.

### DNSMOS
- **What it does:** ONNX models (`sig.onnx`, `bak_ovr.onnx`, `model_v8.onnx`) scoring signal, background and overall quality of noisy or processed speech.
- **Link:** https://github.com/microsoft/DNS-Challenge (DNSMOS/)
- **Licence:** repo content CC BY 4.0; code MIT (LICENSE-CODE).
- **Status:** 2026-11-10.
- **Verdict:** **adopt** as a cheap artefact detector, especially after WORLD re-rendering. It does not measure naturalness of expressiveness.

### NISQA / NISQA-TTS
- **What it does:** NISQA-TTS weights estimate the naturalness of synthetic speech.
- **Link:** https://github.com/gabrielmittag/NISQA
- **Licence:** code MIT; **weights CC BY-NC-SA 4.0**.
- **Status:** 2024-11-30 (dormant).
- **Verdict:** **adapt** (NC is acceptable here; state it).

### Audiobox Aesthetics (Meta)
- **What it does:** predicts aesthetics axes.
- **Licence:** CC BY 4.0 (repo LICENSE; PyPI 0.0.4).
- **Status:** 2025-06 (dormant).
- **Verdict:** **watch**.

### Speaker similarity: WavLM-SV and ECAPA
- **What it does:** speaker-similarity scores between reference and output, e.g. to check that the voice stays the same identity across tags.
- **Link:** `speechbrain/spkrec-ecapa-voxceleb` · `microsoft/wavlm-base-plus-sv` · Seed-TTS-eval (WavLM-large-SV checkpoint)
- **Licence:** ECAPA Apache-2.0. WavLM-SV carries no licence tag on HF, and the UniSpeech repo is CC BY-SA 3.0. The Seed-TTS-eval checkpoint is on Google Drive with no licence stated **(unverified)**.
- **Verdict:** **adopt ECAPA** (Apache).

### WER via ASR
- **What it does:** intelligibility check of the output. Seed-TTS-eval uses Whisper-large-v3 (EN) and Paraformer-zh, plus WavLM-large-SV for similarity.
- **Licence:** Whisper MIT. Parakeet-TDT-0.6B-v2 CC-BY-4.0 (also on MLX).
- **Verdict:** **adopt** (Whisper or parakeet-mlx, both already near the project's stack). Strip tags from the reference text and expect non-verbals to raise WER (NVBench reports both).

### Non-verbal correctness
- **What it does:** checks whether the requested event happened. NVBench's protocol (coverage, P/R/F1, NTD) needs an NVV-aware recogniser. EmergentTTS-Eval (Apache-2.0 code) uses Gemini 2.5 Pro as judge, a cloud call; that is acceptable offline, since the no-cloud rule is for live use.
- **Verdict:** **adapt** NVBench's metrics; a human listening pass is still needed (the NVVSpeech 2026 overview recommends it).

### emotion2vec+ (FunASR)
- **What it does:** 9-class speech emotion classifier (~300M for `emotion2vec_plus_large`).
- **Licence:** custom FunASR "model-license".
- **Status:** repo last commit 2024-12-23.
- **Verdict:** **offline analysis only, never in the live system.** The project forbids emotion classifiers in the live loop. Use it only to check that a tag produced a perceptible change in a test set, and only if the voice session wants that at all.

---

## Sources (read for this section)
- Existing notes: /home/user/affect/research/{chatterbox,coqui-xtts,f5-tts,kokoro-82m,melotts,parler-tts,piper-tts,voxcpm2,magic-tts-2026,wordvoice-2026,li-2023-styletts-2}.md; /home/user/affect/research/mechanism/notes/cosyvoice2-2024.md; scratchpad/sections/b2-tts-face-mac.md; scratchpad/checks/log.md
- https://arxiv.org/html/2604.16211v2 (NVBench, tables 3–4)
- https://export.arxiv.org/api/query?id_list=2610.16076 · 2609.09940 · 2611.13614 · 2605.25504 (abstracts)
- https://artificialanalysis.ai/text-to-speech/leaderboard/open-weights (Elo table as fetched 2026-12-01)
- https://github.com/inclusionAI/Ming-3.0-tts (README, cookbooks/instruction_en.md, LICENSE) · https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B · https://huggingface.co/mlx-community/Ming-3.0-tts-0.5B-bf16 · https://huggingface.co/mlx-community/Ming-3.0-tts-0.5B-8bit
- https://huggingface.co/BreezeBlue/Breeze-TTS-2 · https://huggingface.co/HoppouAI/Breeze-TTS-2.cpp
- https://github.com/fishaudio/fish-speech (README) · https://huggingface.co/fishaudio/s2-pro · https://huggingface.co/fishaudio/drama-3 · https://huggingface.co/fishaudio/drama-3-int4 · HF API fishaudio/s1-mini
- https://github.com/boson-ai/higgs-audio (README, README_V2.md, LICENSE) · https://huggingface.co/bosonai/higgs-tts-3-4b · https://huggingface.co/bosonai/higgs-tts-2-3b-base (README, LICENSE)
- https://github.com/resemble-ai/chatterbox (README) · https://huggingface.co/ResembleAI/chatterbox-turbo (file list, added_tokens.json)
- https://github.com/canopyai/Orpheus-TTS (README) · HF API canopylabs/orpheus-3b-0.1-ft
- https://github.com/stepfun-ai/Step-Audio-EditX (README, LICENSE) · https://huggingface.co/stepfun-ai/Step-Audio-EditX
- https://huggingface.co/maya-research/maya1
- https://github.com/nari-labs/dia · https://github.com/nari-labs/dia2 (READMEs) · https://huggingface.co/nari-labs/Dia2-2B
- https://github.com/FunAudioLLM/CosyVoice (README, example.py, cosyvoice/utils/common.py, cosyvoice/tokenizer/tokenizer.py)
- https://github.com/k2-fsa/OmniVoice (README, LICENSE) · https://huggingface.co/k2-fsa/OmniVoice
- https://github.com/index-tts/index-tts (README, LICENSE) · https://huggingface.co/IndexTeam/IndexTTS-2.5
- https://huggingface.co/Zyphra/ZONOS3-Mini · https://huggingface.co/Zyphra/ZONOS2 · https://www.zyphra.com/our-work/zonos3-mini
- https://github.com/2noise/ChatTTS · https://github.com/suno-ai/bark · https://github.com/SparkAudio/Spark-TTS · https://github.com/neuphonic/neutts · https://github.com/Zyphra/Zonos · https://github.com/SesameAILabs/csm · https://github.com/microsoft/VibeVoice · https://github.com/OpenMOSS/MOSS-TTS · https://github.com/OpenMOSS/MOSS-TTSD · https://github.com/QwenLM/Qwen3-TTS · https://github.com/kyutai-labs/pocket-tts · https://github.com/kyutai-labs/delayed-streams-modeling (READMEs)
- https://huggingface.co/gradium/phonon-31m-en · https://huggingface.co/mistralai/Voxtral-4B-TTS-2603 · https://huggingface.co/nvidia/magpie_tts_multilingual_357m
- https://github.com/Blaizzy/mlx-audio (README model tables; tts/models directory; fish_qwen3_omni, breeze_tts, omnivoice, higgs_audio_v3, zonos3 READMEs; llama.py) · https://pypi.org/pypi/mlx-audio/json
- https://elevenlabs.io/docs/best-practices/prompting/eleven-v3
- https://github.com/boson-ai/EmergentTTS-Eval-public (README leaderboard, LICENSE) · https://github.com/BytedanceSpeech/seed-tts-eval (README)
- https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B · https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner (README, LICENSE) · https://pypi.org/pypi/montreal-forced-aligner/json · https://github.com/MahmoudAshraf97/ctc-forced-aligner (README, LICENSE) · https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner (API) · https://pypi.org/pypi/ctc-forced-aligner/json · torchaudio 2.11.1 `pipelines/_wav2vec2/impl.py` (MMS_FA docstring) · https://github.com/lingjzhu/charsiu · https://github.com/m-bain/whisperX · https://github.com/linto-ai/whisper-timestamped · https://pypi.org/pypi/nemo-toolkit/json · HF API facebook/wav2vec2-lv-60-espeak-cv-ft, facebook/wav2vec2-xlsr-53-espeak-cv-ft
- https://github.com/tarepan/SpeechMOS · https://github.com/sarulab-speech/UTMOSv2 · https://github.com/microsoft/DNS-Challenge (LICENSE, LICENSE-CODE, DNSMOS/) · https://github.com/gabrielmittag/NISQA (README, LICENSE) · https://github.com/facebookresearch/audiobox-aesthetics · https://huggingface.co/emotion2vec/emotion2vec_plus_large · HF API speechbrain/spkrec-ecapa-voxceleb, microsoft/wavlm-base-plus-sv, nvidia/parakeet-tdt-0.6b-v2, openai/whisper-large-v3-turbo · https://github.com/microsoft/UniSpeech (LICENSE)
