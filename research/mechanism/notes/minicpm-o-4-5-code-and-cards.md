# MiniCPM-o 4.5: official code, documentation and deployment cards

- OpenBMB. MiniCPM-o / MiniCPM-V GitHub repository (main branch; README and `docs/minicpm_o4dot5_en.md`, `docs/deployment_en.md`). https://github.com/OpenBMB/MiniCPM-o
- OpenBMB. `minicpm-o-4_5-pytorch-simple-demo` (commit 47709a9, 15 Sep 2026), which bundles the model's remote code in `MiniCPMO45/`. https://github.com/OpenBMB/minicpm-o-4_5-pytorch-simple-demo
- OpenBMB / tc-mb. `llama.cpp-omni` (OpenBMB commit a64932e, 19 Oct 2026; tc-mb commit 7bee433, 30 Nov 2026). https://github.com/OpenBMB/llama.cpp-omni, https://github.com/tc-mb/llama.cpp-omni
- OpenSQZ. MiniCPM-V-CookBook: `demo/web_demo/WebRTC_Demo/README.md`, `deployment/llama.cpp/minicpm-o4_5_llamacpp.md`. https://github.com/OpenSQZ/MiniCPM-V-CookBook

**What I read (2026-11-30):**
- **MiniCPM-o repository.** The repo README (it now leads with MiniCPM-V 4.7). All of `docs/minicpm_o4dot5_en.md`: feature list, architecture bullets, evaluation tables (omni half-duplex, vision duplex, audio, speech generation, emotion control, inference efficiency), the Transformers usage code (model init, **duplex omni mode**, half-duplex streaming), web-demo deployment requirements, limitations, and the model-weights table. In `docs/deployment_en.md`, only the framework table.
- **Demo repo.** `MiniCPMO45/modeling_minicpmo.py`, read in full for: class `MiniCPMODuplex` (`__init__`, `prepare`, `streaming_prefill`, `streaming_generate`, `_convert_results_to_tts_input`, `_generate_waveform_from_tokens`), `MiniCPMO.init_tts`, `MiniCPMTTS.__init__` and `MiniCPMTTS.generate_chunk`. From `MiniCPMO45/utils.py`: `StreamDecoder` (`__init__`, `feed`, `decode`). From `configuration_minicpmo.py`: `MiniCPMTTSConfig` and `MiniCPMOConfig` defaults. Also `tokenizer_config.json`, `added_tokens.json`, `generation_config.json`, `README_UNIFIED.md` (start), `core/schemas/duplex.py` (config fields and prepare docstring), and the demo README resource table.
- **llama.cpp-omni.** The README (architecture, runtime pipeline, latency and memory tables, HTTP API). In `tools/omni/omni.cpp`: `sample_with_hidden_and_token` and the hidden-state helpers. `include/llama.h`: `llama_set_adapter_cvec`.
- **CookBook.** The WebRTC demo README (hardware requirements, model files, quantisations, CoreML vision option).
- **Not reachable.** Hugging Face (`huggingface.co`) and ModelScope (`modelscope.cn`) are blocked by this session's network policy (HTTP 403 at the proxy; DNS failure through WebFetch). So **I did not read the Hugging Face model cards** for `openbmb/MiniCPM-o-4_5`, `-gguf` or `-AWQ`, nor the `config.json` that ships with the weights. Card figures below come from the GitHub copy of the model page (`docs/minicpm_o4dot5_en.md`), whose README links to those cards. The `MiniCPMO45/` code is the copy bundled in the official demo repo. I could not check that it is byte-identical to the Hugging Face remote code.
- No MLX port of MiniCPM-o 4.5 is mentioned anywhere I read. I did not search further.

## The mechanism (exact)

### Duplex loop (Python, `MiniCPMODuplex`; public API `model.as_duplex()`, then `prepare` / `streaming_prefill` / `streaming_generate`)
1. **`prepare(prefix_system_prompt, suffix_system_prompt, ref_audio, prompt_wav_path)`.**
   - Resets state, initialises the Token2wav stream cache from `prompt_wav_path`, and feeds the system-prompt tokens.
   - Then feeds the **reference audio's Whisper embeddings into the LLM context**: `get_audio_embedding(... chunk_length=audio_chunk_length)` → `decoder.feed(embeds)`.
   - Documented wrapper format: prefix `<|im_start|>system\n{text}\n<|audio_start|>`, suffix `<|audio_end|><|im_end|>`.
   - The voice is therefore set twice: (a) as audio embeddings in the LLM prompt, and (b) as the prompt waveform for Token2wav.
2. **`streaming_prefill(audio_waveform, frame_list, text_list, max_slice_nums=1)`, called once per second.**
   - Feeds `<unit>`.
   - For each frame it feeds `<image>` + 64 resampler embeddings + `</image>`, and `<slice>…</slice>` per extra slice.
   - Then the audio. Buffer requirements: `FIRST_CHUNK_MS=1035` for the first call, `CHUNK_MS=1000` afterwards, `SAMPLE_RATE=16000`. Features come from `processor.process_audio_streaming`, with `prefix_extra_frames` 0 on the first chunk and 2 after, and `suffix_extra_frames=2`. Embeddings come from `get_audio_embedding_streaming`, which runs the Whisper encoder with its own KV cache (`audio_past_key_values`), then `audio_projection_layer`, then `audio_avg_pooler`.
   - The audio embeddings are fed with `return_logits=True`, so **`self.pending_logits` = LM-head logits at the last input position of the unit**. That is the listen/speak decision distribution.
   - Optional `text_list` can also be fed inside the unit.
   - `stack_frames=1` gives 1 frame/s. With `stack_frames>1`, intermediate frames are tiled into one extra "stacked" image per second (from `core/schemas/common.py`).
3. **`streaming_generate(...)`.**
   - Loops `j < max_new_speak_tokens_per_chunk` (default **20**). In `ls_mode="explicit"`, `<|chunk_eos|>` is forced at j = max−1.
   - Each step samples `last_id = decoder.decode(logits, ...)`.
   - **If the sampled token is `<|listen|>` while the current turn has not ended, it is replaced by `<|tts_bos|>`.** So the model cannot fall silent mid-turn; it must first emit `<|turn_eos|>`.
   - Chunk terminators: `<|listen|>`, `<|chunk_eos|>`, `<|chunk_tts_eos|>`. Turn terminator: `<|turn_eos|>`.
   - For each emitted token from j ≥ 1 it stores `[token_id, hidden, end_of_turn]`. `hidden` is the **last-layer hidden state, shape [1, 1, 4096]**.
   - Ends the unit with `</unit>`.
   - Returns a dict with `is_listen`, `text`, `audio_waveform` (24 kHz; 1 s of zeros when listening), `end_of_turn`, `current_time`, and timing fields `cost_llm`, `cost_tts`, `cost_token2wav`.
   - Defaults: `temperature=0.7, top_k=20, top_p=0.8, text_repetition_penalty=1.05, text_repetition_window_size=512`; `length_penalty=1.1` on `<|turn_eos|>` (values above 1 suppress turn end).
4. **`StreamDecoder.decode` (utils.py).**
   - First draws one sample from the raw softmax. If that sample is `<|chunk_eos|>`, it is returned at once.
   - Otherwise `chunk_eos` and forbidden ids (`<|tts_pad|>`) are masked, and repetition and length penalties are applied.
   - Then `logits[0, listen_id] *= listen_prob_scale`.
   - Then, if `listen_top_k` is set and `listen_id` ranks inside the top k, listen is returned.
   - Otherwise it samples with temperature, top-k and top-p.
   - **Caveat found in the code:** `StreamDecoder.listen_id = tokenizer.eos_token_id`, and the bundled `tokenizer_config.json` sets `eos_token` to `<|im_end|>` (151645), not `<|listen|>` (151705). In this copy, `listen_prob_scale` and `listen_top_k` may therefore act on `<|im_end|>`. The C++ engine targets `<|listen|>` explicitly (below). I have not run it; this needs checking against the Hugging Face tokenizer config.
   - `force_listen_count` (default 0) forces listen for the first N calls.
5. **`feed(embeds [L, 4096], return_logits)`.**
   - Calls `self.m(inputs_embeds=embeds.unsqueeze(0), position_ids=arange(past, past+L), past_key_values=self.cache, output_hidden_states=True)`. `self.m` = `model.llm`, the Qwen3 causal LM.
   - Returns `logits = lm_head(out.hidden_states[-1])[:, -1]` ([1, vocab]) and `out.hidden_states[-1]` ([1, L, 4096]).
   - All 37 hidden-state tensors are computed (embeddings + 36 layers) but only the last is returned.
   - The KV cache is a `DynamicCache` held in `decoder.cache`.
   - Sliding window: `sliding_window_mode` is `"off"` by default. `"basic"` uses high/low marks of 4000/3500 tokens. `"context"` keeps the system prompt plus a text summary marker `"\n\nprevious: "` (≤500 tokens, ≤24 units) and re-indexes RoPE for the kept cache.

### LLM → speech
- **`_convert_results_to_tts_input(total_hidden_in_unit)`:**
  `tts_embeds = tts.emb_text(token_ids) + L2normalize(tts.projector_semantic(h_last))`, then `<audio_bos>` is appended. Shape **[1, n_tokens+1, 768]**.
  - `projector_semantic` is an MLP, 4096 → 768 → 768 per the report.
  - `projector_spk` exists in the class but is **not used** in the duplex path.
- **`MiniCPMTTS.generate_chunk`.** A 20-layer Llama (hidden 768) autoregressively samples speech tokens. It keeps its own `tts_past_key_values` and a running `text_start_pos` across the turn; both reset at `end_of_turn`.
  - Per call: `max_new_token = 26` (25+1). `min_new_tokens = 26`, except 0 at the start or end of a turn.
  - Sampling: `tts_temperature = 0.8`, repetition penalty 1.05. EOS = `num_audio_tokens − 1`.
- **Token2wav.** Streaming mode loads **`stepaudio2.Token2wav`** (Step-Audio 2's flow-matching + HiFi-GAN token-to-wave) from `assets/token2wav`, with `n_timesteps=10` (Python duplex default) and optional fp16. Non-streaming mode instead loads `cosyvoice.cli.cosyvoice.CosyVoice2` from `assets/CosyVoice2-0.5B`.
  - Speech tokens are buffered and vocoded in windows of `CHUNK_SIZE=25` tokens + `pre_lookahead` (3 in llama.cpp-omni: "28 tokens input, 25 tokens stride").
  - The voice comes from `prompt_wav_path` through `set_stream_cache` (flow and HiFT caches).
  - **There is no emotion or style input to the TTS other than the LLM hidden state and the reference wav.**
- **Special tokens** (from `added_tokens.json`):
  - `<unit>` 151683, `</unit>` 151684;
  - `<|tts_bos|>` 151703, `<|tts_eos|>` 151704;
  - **`<|listen|>` 151705, `<|speak|>` 151706**;
  - `<|turn_eos|>` 151717, `<|chunk_eos|>` 151718, `<|chunk_tts_eos|>` 151721, `<|tts_pad|>` 151722.
  - `<|emotion_start|>` 151710 and `<|emotion_end|>` 151711 exist in the vocabulary, but no Python file in `MiniCPMO45/` references "emotion". Their use is undocumented.

### llama.cpp-omni (C++; the Mac path)
- The model is split into GGUF modules: VPM (vision + resampler), APM (Whisper + avg-pool + projector), LLM (Qwen3-8B; F16 / Q8_0 / Q4_K_M and other quantisations), TTS (Llama) with a separate projector GGUF, and Token2Wav (`encoder.gguf` ~144 MB, `flow_matching.gguf` ~437 MB, `flow_extra.gguf` ~13 MB, `hifigan2.gguf` ~79 MB, `prompt_cache.gguf` ~67 MB).
- Pipeline: `omni_init`, then `stream_prefill` (index 0 = system prompt + reference-audio embedding; index > 0 = 1 s audio + frame), then `stream_decode`. "LLM … entering speech generation upon `<|speak|>` and switching to listening state upon `<|listen|>`". LLM, TTS and Token2Wav "execute in parallel via asynchronous queues".
- HTTP server: `/v1/stream/omni_init`, `/v1/stream/prefill` (one 1-s 16 kHz wav + one image per call; "Always send an audio chunk, even when muted"), `/v1/stream/decode` (SSE), `/v1/stream/break`, `/v1/stream/update_session_config`.
- **Listen bias in C++** (`sample_with_hidden_and_token`): in duplex mode, `logits[<|listen|>] += (listen_prob_scale − 1.0) * 2.0`. This is an additive bias, unlike the multiplicative one in Python. `<|tts_pad|>` is set to −∞. A length penalty is applied to `<|turn_eos|>`.
- Hidden states for TTS: `eval_tokens_with_hidden` copies `llama_get_embeddings(ctx_llama)` (n_tokens × n_embd floats) after each decode. Logits come from `llama_get_logits_ith(ctx, -1)`.
- The fork keeps llama.cpp's **control-vector API**: `llama_set_adapter_cvec(ctx, data, len, n_embd, il_start, il_end)` adds a per-layer n_embd vector (buffer n_embd × n_layers starting at layer 1) to the residual stream. It also keeps the LoRA adapter API with per-adapter scales.

## Numbers

- **Doc feature claims:** "decides at a frequency of 1Hz to speak or not"; images up to 1.8 MP; "high-FPS videos (up to 10fps)"; "int4 and GGUF format quantized models in 16 sizes"; frameworks: llama.cpp, Ollama, vLLM, SGLang, FlagOS; training frameworks: LLaMA-Factory and SWIFT (not checked for duplex support).
- **Weights table (GitHub copy of the model page):**
  - MiniCPM-o 4.5: 19 GB;
  - MiniCPM-o 4.5 gguf: 10 GB;
  - MiniCPM-o 4.5 AWQ: 11 GB.

  All are labelled "GPU".
- **Efficiency table (doc):**
  - bf16: 154.3 tok/s, TTFT 0.6 s, 19.0 GB;
  - int4: 212.3 tok/s, TTFT 0.6 s, 11.0 GB.
- **PyTorch web demo:**
  - Requirements: "Nvidia GPU with at least 28GB GPU memory".
  - Demo README: ~21.5 GB VRAM per worker; omni full-duplex per-unit latency on A100 ~0.9 s (~0.5 s with `torch.compile`).
  - The Python code is CUDA-oriented. Default device is `"cuda"`, `torch.cuda.empty_cache()` is called, and a search found no MPS path.
- **llama.cpp-omni, latency (README):**
  - RTX 4090 (F16): TTFT < 550 ms; prefill vision+audio ~65 ms (audio-only ~21 ms); LLM decode ~38 ms/token; TTS ~8.5 ms/token; Token2Wav RTF ~0.15.
  - **Apple M4 Max (Metal):** TTFT < 650 ms; audio prefill ~30 ms; LLM decode ~12 ms/token; TTS ~10 ms/token; Token2Mel ~235 ms/chunk; vocoder ~220 ms/chunk (**CPU**, HiFi-GAN); Token2Wav total RTF ~0.47 (28 tokens → 1 s audio in ~450 ms).
- **llama.cpp-omni, memory on Apple silicon (README):**

  | Full omni | Model size | Unified memory |
  |---|---|---|
  | F16 | ~15 GB | ~19 GB |
  | Q8_0 | ~8.1 GB | ~12 GB |
  | Q4_K_M | ~4.7 GB | ~8.5 GB |

  "Recommended: 16GB Mac for Q4_K_M/Q8_0, 32GB+ Mac for F16."
- **llama.cpp-omni, memory on NVIDIA:**
  - full omni: F16 ~20 GB, Q8_0 ~13 GB, Q4_K_M ~9 GB;
  - audio-only Q8_0: ~12 GB;
  - vision-only Q8_0: ~10 GB.
- **Doc requirements:**
  - "For half-duplex speech realtime conversation: Apple M3/M4/M5 chip with at least 16GB RAM";
  - "**For full-duplex omnimodal live streaming: Apple M4 Max chip with at least 24GB RAM** or low-resource Nvidia GPU with at least 12GB GPU memory".
- **CookBook WebRTC demo:**
  - The full set (LLM Q4_K_M + vision/audio/TTS F16 + Token2Wav) totals **~8.3 GB**, with a runtime footprint of **~10 GB** including KV cache and buffers.
  - macOS duplex: **minimum "M4 Pro, 36GB+ RAM", recommended "M4 Max, 64GB+ RAM"**; "M4 Max verified to achieve RTF < 1.0"; "**M1/M2/M3 chips lack the bandwidth and compute power needed for real-time duplex streaming**."
  - Simplex: M1–M4 with 16 GB.
  - Available LLM quantisations: Q4_0, Q4_1, Q4_K_M (recommended), Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0, F16.
  - The vision encoder can run on the ANE via CoreML (`--vision-backend coreml`).
- **Benchmarks published in the docs:**
  - vision duplex: LiveSports-3K-CC 54.4 (win rate vs GPT-4o);
  - omni half-duplex: average 68.5 over 7 benchmarks;
  - emotion control: Expresso 29.8 and ESD 82.1 with neutral reference audio (CosyVoice2: 17.9 and 53.4).

  No Full-Duplex-Bench, FD-Bench or Duplex-MPE results.
- **Derived (my arithmetic, not from the sources):**
  - Qwen3-8B KV cache = 36 layers × 2 (K, V) × 8 KV heads × 128 × 2 bytes = **144 KiB per token** in fp16. That is ≈0.56 GiB at 4,096 tokens and ≈1.1 GiB at 8,192.
  - One omni unit (1 frame, no slices) is about 1 + 66 + 10 + (1…20) + 1 ≈ **80–100 positions per second**. An 8,192 context therefore fills in roughly 1.5 minutes without the sliding window.
  - Audio-only units are ≈13–33 positions per second.

## Hooks for an external state

| What | Where (Python copy) | Shape / type | Read or write |
|---|---|---|---|
| Last-layer hidden state per input chunk | return of `decoder.feed(..., return_logits=True)` in `streaming_prefill` (currently discarded as `_`) | [1, L, 4096] (L = 10 audio positions, or 64 per image) | read; a trivial code change |
| All 36 layers' hidden states | `out.hidden_states` inside `StreamDecoder.feed` (computed, not returned) | 37 × [1, L, 4096] | read; or forward hooks on `model.llm.model.layers[i]` to add a vector (steering) |
| Listen/speak decision logits | `MiniCPMODuplex.pending_logits` after `streaming_prefill`; the decision token is the first sampled in `streaming_generate` | [1, 151,748] logits; ids 151705 `<|listen|>`, 151706 `<|speak|>` | read and bias; existing knobs `listen_prob_scale`, `listen_top_k`, `force_listen_count`, `length_penalty` (`<|turn_eos|>`) |
| Per-output-token hidden states sent to TTS | `total_hidden_in_unit` → `_convert_results_to_tts_input` | n × [1, 1, 4096] → `tts_embeds` [1, n+1, 768] | read and add or modulate before `generate_chunk` (the prosody path) |
| TTS sampling and KV | `tts_temperature` (tensor), `tts_repetition_penalty`, `tts_past_key_values`, `tts_text_start_pos` | scalar, DynamicCache | write |
| Voice / timbre | `prompt_wav_path` → `Token2wav.set_stream_cache` (flow and HiFT caches); `ref_audio` Whisper embeddings in the LLM prompt | wav; [T, 4096] embeddings | write at `prepare` (a session-level change, not per chunk) |
| Soft-token injection | `decoder.feed(embeds)` accepts arbitrary [L, 4096] embeddings; `streaming_prefill` already mixes `<unit>`, image, audio and text embeddings | [L, 4096] | write; extra positions each second, occupying context |
| LLM KV cache | `decoder.cache` (DynamicCache), with unit bookkeeping `register_unit_start/end` and sliding window | per layer K, V [1, 8, T, 128] | read and write (prefix tuning, cache editing) |
| C++ / Mac equivalents | `llama_get_logits_ith`, `llama_get_embeddings`, `llama_set_adapter_cvec` (per-layer additive vector, settable between decodes), LoRA scales; the listen bias is `listen_prob_scale` in `omni_init` / `update_session_config` | float buffers | read and write; needs C++ changes or new server fields to expose per-chunk hidden states |

No hook exists for facial expression. The model has no face output.

## Limits and what it does not do
- **Mac real-time duplex is not supported on M1-class hardware by the developers' own statement** (CookBook: "M1/M2/M3 chips lack the bandwidth and compute power needed for real-time duplex streaming"; minimum M4 Pro 36 GB; the model doc says M4 Max 24 GB). The only published Apple timings are for M4 Max, where Token2Wav alone is RTF ~0.47 and the vocoder runs on CPU.
- **Memory:** the lowest published full-omni figure is ~8.5 GB unified memory (Q4_K_M) or ~10 GB runtime (CookBook). Inside a 12 GB total, that leaves roughly 1.5–3.5 GB for the engine, the OS share and the KV-cache growth not already counted.
- **The decision rate is 1 Hz** (`CHUNK_MS=1000`, plus 1035 ms on the first chunk). Audio is produced per 1-s unit and left-padded to at least 1 s. Within a speaking turn the code forbids `<|listen|>` until `<|turn_eos|>`. Interruption by the user therefore relies on the model choosing `<|turn_eos|>`, or on an external `break` event.
- No backchannel, laughter or emotion tokens are used in the duplex code. `<|emotion_start|>`/`<|emotion_end|>` exist only in the vocabulary.
- The doc's own limitations: weak foundation capability in full-duplex mode, mispronunciation in omni streaming, mixed English/Chinese, web-demo latency.
- The PyTorch reference path is CUDA-only in practice (28 GB demo requirement). An external module working in Python on a Mac would need the C++ engine extended, or a custom MPS/MLX port. No MLX port was found in the sources read.
- Hugging Face model cards and `config.json` were not read (network block). The exact `num_audio_tokens`, `audio_chunk_length`, `listen_speak_type` values and the HF tokenizer's `eos_token` are unconfirmed.

## Sources
- https://github.com/OpenBMB/MiniCPM-o (README.md; docs/minicpm_o4dot5_en.md; docs/deployment_en.md), via raw.githubusercontent.com
- https://github.com/OpenBMB/minicpm-o-4_5-pytorch-simple-demo (MiniCPMO45/modeling_minicpmo.py, utils.py, configuration_minicpmo.py, tokenizer files; core/schemas/duplex.py; README.md)
- https://github.com/OpenBMB/llama.cpp-omni and https://github.com/tc-mb/llama.cpp-omni (README.md; tools/omni/omni.cpp; include/llama.h)
- https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/demo/web_demo/WebRTC_Demo/README.md
- Not reached (blocked): https://huggingface.co/openbmb/MiniCPM-o-4_5, https://huggingface.co/openbmb/MiniCPM-o-4_5-gguf, https://huggingface.co/openbmb/MiniCPM-o-4_5-AWQ, https://modelscope.cn/models/OpenBMB/MiniCPM-o-4_5
