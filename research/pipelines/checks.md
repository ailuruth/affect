# In-container checks

Tools run inside this survey's cloud container (Linux x86-64, 4 CPU threads, no GPU, no paid resources). The numbers say what the tool does, not how fast it is on the operator's M1 Pro. Each entry gives the date, the version and exactly what was run.

## Kokoro 0.9.4 (`kokoro` pip), `KPipeline` with word timestamps (2026-12-01, ~08:50Z)

- **Set-up:** fresh venv, Python 3.12, `kokoro==0.9.4`, torch 2.15.0+cpu, `KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')`, voice `af_bella`, `split_pattern=r'(?<=[.!?])\s+'` (one segment per sentence).
- **Timestamps (checked):** each yielded `Result` carries `.tokens`, one per word, each with its phonemes and `start_ts` / `end_ts` in seconds from the segment start. Example: `Hello` `həlˈO` 0.375–0.65 s; `there` `ðˈɛɹ` 0.65–1.25 s. The timings are per word. Per-phoneme durations stay inside the model (`pred_dur`), which is what the project's viseme code needs. The word timings are a ready check on that code.
- **Speed in this container (CPU, first call, warm-up included):** the first sentence (1.55 s of audio) came back after 1.62 s. The whole two-sentence reply (6.12 s of audio) took 2.64 s, a real-time factor of 0.43. Loading the pipeline took 10.9 s. This is not an M1 number.
- **Install trap (checked):** on first use the pipeline downloads and installs spaCy's `en_core_web_sm` 3.8.0 from GitHub releases. An offline Mac install has to supply it in advance, or the first call fails without network. The project's offline-hub rule (engine/output/tts.py) applies to the Hugging Face hub; check whether it also covers this spaCy download.
