# Open-weight expressive TTS for live use on an M1 Pro 16 GB: desk survey

Date of survey: 2026-12-01. Desk research only. No weights downloaded, nothing installed, nothing measured.

Scope: the most human, expressive open-weight TTS that could replace Kokoro-82M (af_bella) as the agent's live voice on an Apple M1 Pro with 16 GB unified memory. "Live" here means the whole TTS process fits in about 5 GB and produces audio at least as fast as real time.

Conventions:
- Every figure carries its source URL. "Not read" means I could not read the source. "Unverified" marks a claim from a secondary source or my own inference.
- Download sizes come from the Hugging Face model API (`https://huggingface.co/api/models/<repo>?blobs=true`), read 2026-12-01, and are the sum of all files in the repo unless a single file is named. Repo totals often include duplicate formats, so the size one variant actually needs is usually smaller. Where I summed only the needed files, the bullet says "(my arithmetic)".
- RTF: lower is faster (compute time / audio time). RTFx: higher is faster (audio time / compute time). "×RT" means multiples of real time.
- Most per-model facts were gathered by four parallel research passes and compiled here. Claims those passes marked unverified stay marked.

## Leaderboards (read on 2026-12-01)

### 1. Artificial Analysis Speech Arena

Source: https://artificialanalysis.ai/text-to-speech/leaderboard, read 2026-12-01. The page renders server-side, so it was readable without JS. The page gives no snapshot date. Release dates are the page's own.

- It ranks 106 models, 20 of them open-weight. It flags open weights by linking each one to HF or GitHub.
- The page's own summary: the top open-weight models are "1. Fish Audio Drama 3 (Elo 1280), 2. Fish Audio Drama 3 Preview (Elo 1241), 3. Breeze TTS 2 (Elo 1231), 4. Ming-3.0-tts (Elo 1179), and 5. Phonon 31M (English) (Elo 1108)."
- The Elo scale is anchored at Zonos-v0.1 = 1000.
- The board also lists "Qwen3 TTS" (#96, 932) and "Qwen3 TTS Flash" (#93, 943) as proprietary. Those are Alibaba's API models. The open Qwen3-TTS weights are not on this board.
- The open-weight links on the page point to: fishaudio/drama-3, BreezeBlue/Breeze-TTS-2, inclusionAI/Ming-3.0-tts-0.5B, gradium/phonon-31m-en, fishaudio/s2-pro, stepfun-ai/Step-Audio-EditX, mistralai/Voxtral-4B-TTS-2603, nvidia/magpie_tts_multilingual_357m, hexgrad/Kokoro-82M, maya-research/maya1, bosonai/higgs-audio-v3-tts-4b, resemble-ai/chatterbox, Zyphra/Zonos, microsoft/VibeVoice-1.5B.

### Artificial Analysis Speech Arena: open-weight rows (plus the top 3 overall for scale)

| AA rank | 95% rank range | model | Elo (± 95% CI) | samples | released | open weights |
|---|---|---|---|---|---|---|
| 1 | 1-3 | Qwen-Audio-3.1-TTS-Plus | 1349 ±19 | 1,211 | Sept 2026 | no |
| 2 | 1-3 | Eleven v4 Turbo | 1345 ±14 | 2,956 | Sept 2026 | no |
| 3 | 1-3 | Eleven v4 | 1340 ±14 | 3,213 | Sept 2026 | no |
| 8 | 7-11 | Fish Audio Drama 3 | 1280 ±15 | 2,198 | Oct 2026 | yes |
| 14 | 14-15 | Fish Audio Drama 3 Preview | 1241 ±12 | 3,204 | Oct 2026 | yes |
| 15 | 14-16 | Breeze TTS 2 | 1231 ±12 | 3,327 | Aug 2026 | yes |
| 27 | 24-30 | Ming-3.0-tts | 1179 ±12 | 2,959 | Oct 2026 | yes |
| 46 | 42-50 | Phonon 31M (English) | 1108 ±13 | 2,161 | Oct 2026 | yes |
| 48 | 43-50 | Fish Audio S2 Pro | 1105 ±11 | 3,177 | Mar 2026 | yes |
| 49 | 45-54 | Step Audio EditX (Mar 2026) | 1101 ±11 | 2,787 | Feb 2026 | yes |
| 51 | 49-57 | Voxtral TTS | 1094 ±11 | 2,895 | Mar 2026 | yes |
| 65 | 61-71 | Magpie-Multilingual 357M (Feb 2026) | 1064 ±11 | 2,652 | Feb 2026 | yes |
| 69 | 62-72 | Kokoro 82M v1.0 | 1061 ±10 | 5,706 | Jan 2025 | yes |
| 74 | 69-77 | Maya1 | 1050 ±11 | 3,599 | Jun 2025 | yes |
| 77 | 66-86 | OpenAudio S1 Mini | 1044 ±20 | 1,678 | Jun 2025 | yes |
| 81 | 76-87 | Higgs Audio V3 TTS | 1034 ±12 | 2,523 | Jun 2026 | yes |
| 87 | 83-87 | Chatterbox | 1023 ±11 | 4,926 | May 2025 | yes |
| 89 | 89 | Zonos-v0.1 | 1000 (anchor) | 5,048 | Feb 2025 | yes |
| 91 | 91-93 | VibeVoice 1.5B | 955 ±14 | 2,278 | Aug 2025 | yes |
| 92 | 91-93 | OpenVoice v2 | 955 ±13 | 3,206 | Apr 2024 | yes |
| 97 | 96-99 | XTTS v2 | 917 ±15 | 2,784 | Nov 2023 | yes |
| 102 | 100-103 | StyleTTS 2 | 887 ±15 | 2,788 | Jun 2023 | yes |
| 105 | 105-106 | MetaVoice v1 | 845 ±18 | 1,729 | Feb 2024 | yes |

### 2. TTS Arena V2 (Hugging Face, TTS-AGI)

Source: https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2. The Space page needs JS and returned no data through a plain fetch. I read the JSON API behind it instead: https://tts-agi-tts-arena-v2.hf.space/api/leaderboard?type=tts, read 2026-12-01. The Space was last modified 2026-11-27 (HF API).

- The board ranks by a Bradley–Terry fit, ordered by a conservative lower bound. That is why the Elo values are not monotonic in rank. A model needs 100 votes to appear and is "preliminary" until it has 300. Source: the Space's FAQ text.
- The "open" flag is the arena's own field and is inconsistent. Chatterbox, Maya 1, StyleTTS 2 and Spark TTS are open-weight but are flagged not open. They may be the vendors' hosted versions.
- Few current open models appear here. Qwen3-TTS, Fish S2, Higgs, IndexTTS, VoxCPM, ZONOS3 and Breeze are all absent from the English board.
- Domain boards exist (`&domain=expressive`, `&domain=conversational`).
  - Expressive: Chatterbox is 11th of 16 (1507). Kokoro v1.0 is 14th (1421), the only one flagged open.
  - Conversational: Chatterbox is 13th (1481). Kokoro is 17th (1439) and Veena 18th (1412).
- Four models are suspended for vote manipulation, per https://docs.ttsarena.org/integrity-decisions (linked from the board; the page itself was not read). Audio8-TTS-Realistic-0.6B is one of them.

Full English board, default view (non-preliminary plus preliminary models already shown by default):

| rank | model | Elo ± | votes | "open" flag | status | link |
|---|---|---|---|---|---|---|
| 1 | Aurora | 1694 ± 42 | 380 | — |  |  |
| 2 | star-june-2026 | 1621 ± 41 | 402 | — |  |  |
| 3 | Gradium TTS 2026.10 | 1616 ± 48 | 195 | — | preliminary | https://gradium.ai/ |
| 4 | MiniMax Speech 02 HD | 1584 ± 21 | 2049 | — |  | https://minimax.io/ |
| 5 | Inworld TTS 1.5 MAX | 1580 ± 29 | 696 | — |  | https://inworld.ai/tts |
| 6 | Inworld TTS MAX | 1564 ± 18 | 2090 | — |  | https://inworld.ai/tts |
| 7 | MiniMax Speech 02 Turbo | 1564 ± 20 | 2082 | — |  | https://minimax.io/ |
| 8 | Inworld TTS | 1542 ± 18 | 2710 | — |  | https://inworld.ai/tts |
| 9 | Hume Octave | 1542 ± 19 | 1968 | — |  | https://hume.ai/ |
| 10 | Papla P1 | 1540 ± 20 | 1817 | — | inactive | https://papla.media/ |
| 11 | Eleven v3 | 1558 ± 33 | 418 | — |  | https://elevenlabs.io/ |
| 12 | Lightning v3.1 Pro | 1555 ± 35 | 385 | — |  | https://smallest.ai/ |
| 13 | OpenAudio S2 | 1554 ± 36 | 421 | — |  | https://fish.audio/ |
| 14 | MiniMax Speech 2.8 HD | 1552 ± 38 | 353 | — |  | https://minimax.io/ |
| 15 | Gradium TTS (pre-2026.08) | 1555 ± 41 | 301 | — |  | https://gradium.ai/ |
| 16 | Eleven Turbo v2.5 | 1531 ± 19 | 1931 | — |  | https://elevenlabs.io/ |
| 17 | CastleFlow v1.0 | 1529 ± 18 | 2440 | — | inactive | https://async.ai/ |
| 18 | Eleven Flash v2.5 | 1527 ± 19 | 1945 | — |  | https://elevenlabs.io/ |
| 19 | MiniMax Speech 2.6 Turbo | 1546 ± 40 | 355 | — |  | https://minimax.io/ |
| 20 | Eleven Multilingual v2 | 1522 ± 19 | 1983 | — |  | https://elevenlabs.io/ |
| 21 | Parmesan | 1520 ± 21 | 1337 | — |  |  |
| 22 | Deepdub eTTS 3.2 | 1526 ± 41 | 291 | — | preliminary | https://deepdub.ai/ |
| 23 | MiniMax Speech 2.6 HD | 1521 ± 38 | 383 | — |  | https://minimax.io/ |
| 24 | MiniMax Speech 2.8 Turbo | 1516 ± 36 | 370 | — |  | https://minimax.io/ |
| 25 | Chatterbox | 1489 ± 19 | 2561 | — |  | https://www.resemble.ai/chatterbox/ |
| 26 | Typecast SSFM 3.0 | 1497 ± 34 | 449 | — |  | https://typecast.ai/developers/ |
| 27 | Cartesia Sonic 2 | 1492 ± 32 | 464 | — |  | https://cartesia.ai/ |
| 28 | Kokoro v1.0 | 1476 ± 20 | 1850 | open | inactive | https://huggingface.co/hexgrad/Kokoro-82M |
| 29 | OpenAudio S1 | 1490 ± 37 | 434 | — |  | https://fish.audio/ |
| 30 | Magpie Research Preview | 1479 ± 30 | 583 | — | inactive | https://github.com/NVIDIA-NeMo/NeMo |
| 31 | Hithink Speech 2.6 | 1479 ± 39 | 402 | — |  | https://readifyai.com/ |
| 32 | Magpie Multilingual | 1445 ± 21 | 1622 | — | inactive | https://build.nvidia.com/nvidia/magpie-tts-multilingual |
| 33 | Voice.ai Text to Speech V1 | 1434 ± 39 | 344 | — |  | https://voice.ai/ |
| 34 | NeuTTS Max | 1414 ± 34 | 522 | — | inactive | https://neuphonic.ai/ |
| 35 | Silk Mulberry 1.5 | 1422 ± 35 | 397 | — |  | https://rumik.ai/ |
| 36 | Maya 1 | 1411 ± 30 | 586 | — | inactive | https://mayaresearch.ai/ |
| 37 | Veena | 1391 ± 23 | 1212 | open | inactive | https://mayaresearch.ai/ |
| 38 | Tontaube V1 | 1416 ± 52 | 177 | open | preliminary | https://huggingface.co/TontaubeAI/TontaubeV1 |
| 39 | Wordcab TTS | 1379 ± 18 | 2557 | — | inactive | https://wordcab.com/ |
| 40 | CosyVoice 2.0 | 1380 ± 37 | 426 | open | inactive | https://github.com/FunAudioLLM/CosyVoice |
| 41 | Fluxions Vui | 1386 ± 57 | 200 | open | preliminary | https://fluxions.ai/ |
| 42 | StyleTTS 2 | 1370 ± 61 | 163 | — | preliminary, inactive | https://github.com/yl4579/StyleTTS2 |
| 43 | Tontaube V0 | 1327 ± 43 | 323 | — | inactive | https://tontaube.ai/ |
| 44 | Spark TTS | 1255 ± 69 | 154 | — | preliminary, inactive | https://github.com/SparkAudio/Spark-TTS |
| — | SwanTale | 1534 ± 131 | 29 | — | preliminary, suspended | https://docs.ttsarena.org/integrity-decisions |
| — | Audio8-TTS-Realistic-0.6B | 1286 ± 143 | 26 | — | preliminary, suspended | https://huggingface.co/Edge0 |
| — | U2-TTS | 1541 ± 102 | 46 | — | preliminary, suspended | https://www.unisound.com/ |
| — | Vocu V3.0 | 1352 ± 25 | 1084 | — | suspended | https://vocu.ai/ |

### 3. Hugging Face Open TTS Leaderboard (hf-audio)

Source: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard. This is a Gradio app. Its backing dataset, hf-audio/tts_leaderboard_results, returned HTTP 401 (gated), so I could not read it. I read the tables through the Space's Gradio API instead (`/gradio_api/call/_refresh_leaderboard` and `/_refresh_streaming`) on 2026-12-01, with results version "latest", which is v1.8.1, dated 28-11-2026 in the Space's `leaderboard_data.py`.

- Metrics (Space `constants.py`):
  - WER is computed with Qwen3-ASR-1.7B, or Whisper-large-v3 for some languages.
  - RTFx is measured on one GPU (H200) at batch 32 where supported. Rows marked CPU in the footnotes are not comparable.
  - SIM uses the seed-tts-eval WavLM model.
  - UTMOS22 is reported for English only.
  - TTFA is the median time to first streamed chunk at batch 1.
- Each row's English WER is averaged over the Seed-TTS, CV3-Eval, MiniMax and ZTTS2-Mini-clean sets. "Average ER" is in percent.
- Version-log entry of 26-11-2026: "Remove fishaudio/s2-pro, neuphonic/neutts-nano-q8-gguf, ConwayResearch/Underdog-Woof (Mira), tencent/AuK-Flash." No reason is given in the log.
- Streaming-table footnotes name two runtimes:
  - "audio.cpp" (https://github.com/0xShug0/audio.cpp).
  - "photon" (https://moondream.ai/blog/photon-can-now-speak; not read).
- The leaderboard's footnote says the Qwen3-TTS 1.7B streaming row uses faster-qwen3-tts (https://github.com/andimarafioti/faster-qwen3-tts; not read).

#### English, no cloning (47 models)

| Rank | Model | Average ER ⬇️ | Average RTFx ⬆️ | UTMOS (en) ⬆️ | Size (B) | License | # languages | Voice cloning | Batch inference | Transformers |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hexgrad/Kokoro-82M | 0.64 | 78.5 | 4.51 | 0.08 | apache 2.0 | 8 | — | — | — |
| 2 | sahilmahendrakar/Paradee-8M-v1.3 | 0.68 | 53.56 | 4.38 | 0.008 | apache-2.0 | 4 | — | — | — |
| 3 | inclusionAI/Ming-3.0-tts-0.5B | 0.7 | 1.16 | 4.28 | 1.48 | mit | 7 | ✅ | — | — |
| 4 | kyutai/pocket-tts | 0.71 | 9.27 | 4.37 | 0.1 | cc-by-4.0 | 6 | ✅ | — | — |
| 5 | gradium/phonon-40m-en¹ | 0.71 | 4.08 | 4.45 | 0.0505 | CC-BY-NC-4.0 | 1 | ✅ | — | ✅ |
| 6 | Edge0/Audio8-TTS-Realistic-0.6b | 0.72 | 11.08 | 4.45 | 0.94 | apache-2.0 | 23 | ✅ | ✅ | — |
| 7 | n4ze3m/tiny-voca (F2)NEW² | 0.74 | 53.87 | 4.43 | 0.0045 | apache-2.0 | 1 | — | — | — |
| 8 | owensong/Inflect-Micro-v3NEW | 0.74 | 74.75 | 4.36 | 0.0118 | apache-2.0 | 1 | — | — | — |
| 9 | drmhse/nano-edge-tts-standaloneNEW³ | 0.74 | 61.29 | 4.44 | 0.0033 | apache-2.0 | 1 | — | — | — |
| 10 | n4ze3m/tiny-voca (M2)NEW⁴ | 0.75 | 51.03 | 4.35 | 0.0045 | apache-2.0 | 1 | — | — | — |
| 11 | gradium/phonon-31m-en⁵ | 0.76 | 4.64 | 4.46 | 0.0411 | apache-2.0 | 1 | ✅ | — | ✅ |
| 12 | owensong/Inflect-Mini-v3 | 0.77 | 49.81 | 4.5 | 0.0343 | apache-2.0 | 1 | — | — | — |
| 13 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 0.78 | 13.01 | 4.43 | 1.92 | apache 2.0 | 10 | — | ✅ | — |
| 14 | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (RL) | 0.81 | 2.84 | 4.27 | 0.11 | cc-by-4.0 | 9 | ✅ | — | — |
| 15 | jordand/echo-tts-base | 0.81 | 4.94 | 4.29 | 2.8 | cc-by-nc-sa-4.0 | 1 | ✅ | ✅ | — |
| 16 | Supertone/supertonic-3 | 0.82 | 54.79 | 4.45 | 0.1 | Open RAIL-M | 31 | — | ✅ | — |
| 17 | software-mansion/Reverb-TTSNEW | 0.83 | 213.68 | 4.46 | 0.297 | cc-by-nc-4.0 | 7 | ✅ | ✅ | — |
| 18 | owensong/Inflect-Atom-v3NEW⁶ | 0.85 | 12.75 | 3.65 | 0.0002 | apache-2.0 | 1 | — | — | — |
| 19 | empero-ai/PiVo-1.4M⁷ | 0.86 | 11.43 | 4.33 | 0.0014 | apache-2.0 | 1 | — | — | — |
| 20 | k2-fsa/OmniVoice | 0.88 | 40.09 | 4.38 | 0.81 | cc-by-nc | 646 | ✅ | ✅ | — |
| 21 | ampixa/sanoTTS (heart)⁸ | 0.92 | 130.64 | 3.26 | 0.0023 | gpl-3.0 | 1 | — | — | — |
| 22 | ampixa/sanoTTS (heart-nano)⁹ | 0.92 | 173.14 | 3.88 | 0.0001 | gpl-3.0 | 1 | — | — | — |
| 23 | Zyphra/ZONOS3-Mini¹ | 0.94 | 71.28 | 4.37 | 0.8 | apache-2.0 | 22 | ✅ | ✅ | — |
| 24 | spybyscript/scyllasband | 0.95 | 115.11 | 4.34 | 0.16 | apache-2.0 | 6 | — | — | — |
| 25 | ResembleAI/chatterbox (ChatterboxTTS) | 0.98 | 2.25 | 4.4 | 0.8 | mit | — | ✅ | — | — |
| 26 | WhissleAI/steer-tts | 0.99 | 52.91 | 4.4 | 0.0407 | cc-by-nc-4.0 | 1 | — | — | — |
| 27 | WhissleAI/steer-tts-edge | 1.01 | 105.88 | 4.32 | 0.0155 | cc-by-nc-4.0 | 1 | — | — | — |
| 28 | microsoft/VibeVoice-Realtime-0.5B | 1.02 | 2.73 | 4.46 | 1.36 | mit | 10 | — | — | — |
| 29 | LiquidAI/LFM3-Audio-2B | 1.09 | 14.42 | 4.46 | 2.05 | custom | 18 | — | ✅ | — |
| 30 | BreezeBlue/Breeze-TTS-2 | 1.1 | 3.31 | 3.95 | 3.47 | custom | 2 | ✅ | — | — |
| 31 | ConwayResearch/Underdog-Woof² | 1.15 | 12.72 | 4.46 | 0.038 | custom | 1 | — | — | — |
| 32 | ampixa/sanoTTS (amy)³ | 1.17 | 14.77 | 3.98 | 0.0015 | gpl-3.0 | 1 | — | — | — |
| 33 | maya-research/maya2-native | 1.2 | 100.74 | 4.15 | 2.03 | apache-2.0 | 12 | ✅ | ✅ | — |
| 34 | tencent/AuK | 1.32 | 6.4 | 4.0 | 1.53 | mit | 2 | ✅ | ✅ | — |
| 35 | facebook/seamless-m4t-v2-large | 1.34 | 163.29 | 3.98 | 1.67 | cc-by-nc-4.0 | 96 | — | ✅ | ✅ |
| 36 | nvidia/magpie_tts_multilingual_357m | 1.58 | 11.66 | 4.47 | 0.31 | custom | 9 | — | — | — |
| 37 | IndexTeam/IndexTTS-2.5 | 1.6 | 2.37 | 3.82 | 1.67 | custom | 5 | ✅ | — | — |
| 38 | mistralai/Voxtral-4B-TTS-2603 | 1.63 | 48.32 | 4.29 | 4.0 | cc-by-nc-4.0 | 9 | — | ✅ | — |
| 39 | TEQUILA123/suxin-lightNEW⁴ | 1.68 | 38.3 | 3.92 | 0.0286 | mit | 2 | — | — | — |
| 40 | fishaudio/drama-3 | 1.72 | 22.7 | 4.44 | 35.0 | custom | 83 | ✅ | ✅ | — |
| 41 | Firoj112/pawp-tts-1.5mNEW⁵ | 1.79 | 119.4 | 2.83 | 0.0015 | cc-by-4.0 | 1 | — | — | — |
| 42 | microsoft/speecht5_tts | 1.79 | 111.29 | 4.26 | 0.14 | mit | — | — | ✅ | ✅ |
| 43 | OpenMOSS-Team/MOSS-TTS | 1.89 | 3.09 | 4.27 | 8.49 | apache 2.0 | 20 | ✅ | ✅ | — |
| 44 | openbmb/VoxCPM2 | 2.27 | 1.85 | 3.94 | 2.38 | apache 2.0 | 30 | ✅ | — | — |
| 45 | bosonai/higgs-tts-3-4b | 2.36 | 61.19 | 4.41 | 4.65 | custom | 102 | ✅ | — | — |
| 46 | Firoj112/pawp-tts-300kNEW⁶ | 2.37 | 254.36 | 1.84 | 0.0003 | cc-by-4.0 | 1 | — | — | — |
| 47 | vibevoice/VibeVoice-1.5B-hf | 3.63 | 22.84 | 3.43 | 2.7 | mit | 2 | ✅ | ✅ | ✅ |

#### English, voice cloning (21 models)

| Rank | Model | Average ER ⬇️ | Average RTFx ⬆️ | UTMOS (en) ⬆️ | Average SIM ⬆️ | Size (B) | License | # languages | Voice cloning | Batch inference | Transformers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gradium/phonon-31m-en¹ | 0.73 | 3.11 | 4.23 | 58.78 | 0.0411 | apache-2.0 | 1 | ✅ | — | ✅ |
| 2 | software-mansion/Reverb-TTSNEW | 0.73 | 107.64 | 3.96 | 74.17 | 0.297 | cc-by-nc-4.0 | 7 | ✅ | ✅ | — |
| 3 | Edge0/Audio8-TTS-Realistic-0.6b | 0.8 | 11.52 | 4.25 | 69.0 | 0.94 | apache-2.0 | 23 | ✅ | ✅ | — |
| 4 | k2-fsa/OmniVoice | 0.8 | 22.49 | 4.0 | 77.76 | 0.81 | cc-by-nc | 646 | ✅ | ✅ | — |
| 5 | Qwen/Qwen3-TTS-12Hz-1.7B-Base | 0.82 | 9.4 | 4.24 | 72.91 | 1.92 | apache 2.0 | 10 | ✅ | ✅ | — |
| 6 | gradium/phonon-40m-en² | 0.82 | 4.5 | 4.23 | 58.8 | 0.0505 | CC-BY-NC-4.0 | 1 | ✅ | — | ✅ |
| 7 | kyutai/pocket-tts | 0.86 | 9.04 | 4.09 | 54.08 | 0.1 | cc-by-4.0 | 6 | ✅ | — | — |
| 8 | bosonai/higgs-tts-3-4b | 0.94 | 55.64 | 4.17 | 69.98 | 4.65 | custom | 102 | ✅ | — | — |
| 9 | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (RL) | 0.96 | 2.54 | 4.04 | 73.16 | 0.11 | cc-by-4.0 | 9 | ✅ | — | — |
| 10 | OpenMOSS-Team/MOSS-TTS | 0.98 | 15.33 | 4.07 | 71.69 | 8.49 | apache 2.0 | 20 | ✅ | ✅ | — |
| 11 | tencent/AuK | 0.99 | 4.51 | 3.88 | 80.77 | 1.53 | mit | 2 | ✅ | ✅ | — |
| 12 | Zyphra/ZONOS3-Mini | 1.01 | 69.2 | 4.07 | 70.48 | 0.8 | apache-2.0 | 22 | ✅ | ✅ | — |
| 13 | jordand/echo-tts-base | 1.17 | 5.04 | 3.92 | 76.03 | 2.8 | cc-by-nc-sa-4.0 | 1 | ✅ | ✅ | — |
| 14 | BreezeBlue/Breeze-TTS-2 | 1.27 | 3.26 | 3.99 | 71.61 | 3.47 | custom | 2 | ✅ | — | — |
| 15 | ydqmkkx/GibbsTTS | 1.44 | 24.12 | 3.66 | 74.5 | 0.58 | mit | 2 | ✅ | ✅ | — |
| 16 | IndexTeam/IndexTTS-2.5 | 1.5 | 2.19 | 3.67 | 61.48 | 1.67 | custom | 5 | ✅ | — | — |
| 17 | openbmb/VoxCPM2 | 1.7 | 1.8 | 3.86 | 75.79 | 2.38 | apache 2.0 | 30 | ✅ | — | — |
| 18 | maya-research/maya2-native | 1.87 | 57.86 | 3.94 | 64.49 | 2.03 | apache-2.0 | 12 | ✅ | ✅ | — |
| 19 | fishaudio/drama-3 | 1.9 | 20.67 | 4.14 | 66.81 | 35.0 | custom | 83 | ✅ | ✅ | — |
| 20 | vibevoice/VibeVoice-1.5B-hf | 2.38 | 22.98 | 3.87 | 66.28 | 2.7 | mit | 2 | ✅ | ✅ | ✅ |
| 21 | inclusionAI/Ming-3.0-tts-0.5B | 4.05 | 1.11 | 3.68 | 67.22 | 1.48 | mit | 7 | ✅ | — | — |

#### Streaming, A100, batch 1 (36 rows)

| Rank | Model | TTFA p95 (ms) | TTFA p50 (ms) | RTFx ⬆️ | Streaming API | Size (B) |
|---|---|---|---|---|---|---|
| 1 | Zyphra/ZONOS3-Mini¹ | 13.7 | 12.1 | 14.1 | ✅ | 0.8 |
| 2 | maya-research/maya2-native | 20.5 | 19.1 | 5.45 | ✅ | 2.03 |
| 3 | Serveurperso/Qwen3-TTS-GGUF² | 25.1 | 20.9 | 5.83 | ✅ | 1.92 |
| 4 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (audio.cpp)³ | 25.8 | 22.0 | 6.09 | ✅ | 1.92 |
| 5 | LiquidAI/LFM2.5-Audio-1.5B (audio.cpp)⁴ | 28.7 | 26.6 | 8.76 | ✅ | 1.53 |
| 6 | kyutai/pocket-tts (audio.cpp)⁵ | 31.5 | 28.5 | 10.34 | ✅ | 0.1 |
| 7 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (photon)⁶ | 34.3 | 33.1 | 9.36 | ✅ | 1.92 |
| 8 | microsoft/VibeVoice-1.5B (audio.cpp)⁷ | 41.0 | 37.0 | 4.34 | ✅ | 2.7 |
| 9 | kyutai/pocket-tts | 44.0 | 41.0 | 6.49 | ✅ | 0.1 |
| 10 | BreezeBlue/Breeze-TTS-2 | 46.5 | 44.1 | 2.49 | ✅ | 3.47 |
| 11 | Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (photon)⁸ | 50.7 | 45.2 | 11.13 | ✅ | 0.9 |
| 12 | openbmb/VoxCPM2 (audio.cpp)⁹ | 56.1 | 50.4 | 4.59 | ✅ | 2.38 |
| 13 | BreezeBlue/Breeze-TTS-2 (audio.cpp)¹ | 68.8 | 56.9 | 2.22 | ✅ | 3.47 |
| 14 | spybyscript/scyllasband | 69.1 | 53.6 | 61.04 | — | 0.16 |
| 15 | fishaudio/s2-pro (audio.cpp)² | 71.9 | 62.5 | 1.43 | ✅ | 4.95 |
| 16 | LiquidAI/LFM3-Audio-2B | 79.6 | 60.5 | 1.3 | ✅ | 2.05 |
| 17 | mistralai/Voxtral-4B-TTS-2603 (audio.cpp)³ | 82.0 | 78.6 | 6.17 | ✅ | 4.0 |
| 18 | owensong/Inflect-Micro-v2 | 88.6 | 66.7 | 84.78 | — | 0.0093 |
| 19 | microsoft/VibeVoice-Realtime-0.5B | 91.4 | 79.6 | 1.6 | ✅ | 1.36 |
| 20 | LiquidAI/LFM2.5-Audio-1.5B | 99.7 | 97.3 | 1.24 | ✅ | 1.53 |
| 21 | sahilmahendrakar/Paradee-8M-v1.3 | 109.2 | 93.4 | 43.72 | — | 0.008 |
| 22 | mistralai/Voxtral-4B-TTS-2603 | 120.5 | 115.5 | 5.64 | ✅ | 4.0 |
| 23 | hexgrad/Kokoro-82M (photon)⁴ | 123.6 | 77.8 | 50.68 | — | 0.08 |
| 24 | owensong/Inflect-Micro-v3NEW | 125.1 | 84.4 | 64.65 | — | 0.0118 |
| 25 | hexgrad/Kokoro-82M | 130.6 | 102.7 | 38.87 | — | 0.08 |
| 26 | openbmb/VoxCPM2 | 159.7 | 157.5 | 1.04 | ✅ | 2.38 |
| 27 | bosonai/higgs-tts-3-4b | 164.3 | 155.6 | 4.23 | ✅ | 4.65 |
| 28 | inclusionAI/Ming-3.0-tts-0.5B | 261.6 | 254.3 | 0.66 | ✅ | 1.48 |
| 29 | owensong/Inflect-Mini-v3 | 262.3 | 143.8 | 39.07 | — | 0.0343 |
| 30 | software-mansion/Reverb-TTSNEW | 356.8 | 333.3 | 17.21 | — | 0.297 |
| 31 | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice⁵ | 395.7 | 389.0 | 2.71 | ✅ | 1.92 |
| 32 | k2-fsa/OmniVoice (audio.cpp)⁶ | 898.5 | 397.8 | 11.6 | — | 0.81 |
| 33 | facebook/seamless-m4t-v2-large | 1562.9 | 898.8 | 4.98 | — | 1.67 |
| 34 | Supertone/supertonic-3 (audio.cpp)⁷ | 1813.6 | 600.1 | 8.12 | — | 0.1 |
| 35 | Supertone/supertonic-3 | 2051.8 | 1911.3 | 3.17 | — | 0.1 |
| 36 | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (RL) | 8039.2 | 2565.7 | 1.46 | ✅ | 0.11 |

### 4. Other boards seen but not used for ranking
- Vendor or third-party tables quoted inside model cards: EmergentTTS-Eval on the Higgs TTS 3 card, Seed-TTS-eval on many cards. These are cited per model below, labelled as the vendor's table.
- Gradium's own arena (cited on the Phonon card) and VoiceArena (cited on the Maya2 card). Both are vendor-cited and were not read directly.

## Cross-cutting runtimes for Apple silicon

### mlx-audio (Blaizzy / Prince Canuma)
- An MLX port library. Its README TTS table lists Kokoro, KittenTTS, Qwen3-TTS, ZONOS3-Mini, Audio8, Maya2 Native, Higgs Audio v3, Fish Audio Drama 3, OmniVoice, Reverb, CSM/MisoTTS, Dia, OuteTTS, Spark, Chatterbox (v2/v3), Soprano, Phonon, Ming (several), KugelAudio, Voxtral TTS, rumik-oss 1, VoxCPM2, LongCat-AudioDiT, MeloTTS, MOSS-TTS, MOSS-TTS-Nano, Higgs Audio v2. https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/README.md
- The installed mlx-audio 0.6.9 has more model directories than the README table names, according to the operator's install: breeze_tts, chatterbox_turbo, confucius4, dramabox, echo_tts, tada, vibevoice, indextts, zonos2, irodori_tts, fish_qwen3_omni, arktts and others. The per-model READMEs on GitHub main exist for dramabox, tada, breeze_tts, echo_tts, confucius4, arktts, zonos2, fish_qwen3_omni, kugelaudio and higgs_audio_v3. https://github.com/Blaizzy/mlx-audio/tree/main/mlx_audio/tts/models
- The README publishes no Apple speed figures except in per-model docs (Qwen3-TTS and Higgs v2, cited below).
- The exact mlx-community repos and their sizes are in the section "mlx-audio load targets" after the per-model sections.

### audio.cpp (0xShug0)
- "A high-performance C++ audio inference framework built on top of ggml." It runs on Metal, and "Apple builds enable Metal by default". Homebrew and prebuilt macOS arm64 packages exist. https://github.com/0xShug0/audio.cpp
- The repo was created 2026-06-23. Release v0.9.7 is dated 2026-11-30, and the last push was 2026-12-01 (GitHub API).
- Its TTS families include zonos3, zonos2, ming3_tts, omnivoice, maya1, fish_audio (S2 Pro), fish_drama3, qwen3_tts, voxcpm2, index_tts2, chatterbox, chatterbox_turbo, breeze_tts, vibevoice, pocket_tts, kokoro_tts, soprano_tts, supertonic, neutts, echo_tts, higgs_audio_tts, moss_ttsd, cosyvoice3 and voxtral_tts. https://github.com/0xShug0/audio.cpp
- Pre-converted GGUFs are hosted at https://huggingface.co/audio-cpp/audio.cpp-gguf (not gated).
- It publishes no Apple RTF for any TTS model. The HF Open TTS Leaderboard measures it on A100 only (streaming table above).
- Licence: GitHub reports "Other" (NOASSERTION). I did not read the licence file.
- I did not verify whether it exposes ZONOS3 activation steering.

---

## Chatterbox (Resemble AI): original 500M, Turbo, Nano, Flash, Multilingual V3

- **Retired.** The README banner says "As of August 2026, Chatterbox is retired research and is no longer maintained." The code stays public as an MIT archive. https://github.com/resemble-ai/chatterbox
- **Variants:**
  - Original: 500M, English.
  - Turbo: 350M, English. Its decoder was distilled from 10 steps to 1.
  - Nano: 110M, English, aimed at CPU.
  - Multilingual V3: 0.5B, 23+ languages.
  - Source: https://github.com/resemble-ai/chatterbox
- **Flash:** a block-diffusion variant with a Llama-520M T3 decoder, English. https://huggingface.co/ResembleAI/chatterbox-flash
- **Download (HF API):**
  - Original: ≈3.2 GB (t3_cfg 2.13 + s3gen 1.06 + ve 0.006). Multilingual V3 is the same size (t3_mtl23ls_v3 2.14 + s3gen_v3 1.06). https://huggingface.co/api/models/ResembleAI/chatterbox?blobs=true
  - Turbo: ≈3.0 GB. https://huggingface.co/api/models/ResembleAI/chatterbox-turbo?blobs=true
  - Nano: ≈1.9 GB. https://huggingface.co/api/models/ResembleAI/chatterbox-nano?blobs=true
  - Flash: ≈3.2 GB. https://huggingface.co/api/models/ResembleAI/chatterbox-flash?blobs=true
- **Licence:** MIT for code and weights. Not gated. Every output carries the PerTh watermark. https://huggingface.co/ResembleAI/chatterbox-turbo
- **Last modified (HF):**
  - Turbo: 2025-12-15.
  - Original/Multilingual: 2026-06-10.
  - Flash: 2026-07-06.
  - Nano: 2026-07-21.
  - Source: https://huggingface.co/api/models?author=ResembleAI
- **Apple silicon:**
  - PyTorch MPS: `example_for_mac.py` in the repo.
  - MLX: mlx-community chatterbox-*, chatterbox-turbo-* and chatterbox-multilingual-v3 (sizes in the mlx-audio section).
  - ONNX: ResembleAI/chatterbox-turbo-ONNX.
  - GGUF: through audio.cpp.
- **Published Apple speed:**
  - Flash via MLX on an M4: RTF 0.778, or 0.665 at 4-bit. https://huggingface.co/ResembleAI/chatterbox-flash
  - Nano: "3x faster than realtime on 8 CPU cores". https://github.com/resemble-ai/chatterbox
- **Streaming:** the original README does not document streaming. Flash streams block by block: TTFP 118 ms by default, 103 ms at D=32, RTF 0.107, GPU not named. https://huggingface.co/ResembleAI/chatterbox-flash
- **Metrics:** Seed-TTS test-en, from the table on the Flash card. https://huggingface.co/ResembleAI/chatterbox-flash
  - Chatterbox: SIM-o 0.685, WER 2.20, UTMOS 4.10.
  - Flash: SIM-o 0.704, WER 2.04, UTMOS 4.08.
  - HF Open TTS Leaderboard, English: ER 0.98, UTMOS 4.4 (table above).
- **Voice identity:** zero-shot cloning from a reference clip.
- **Expressiveness:**
  - Original and Multilingual: `exaggeration` is a **continuous** scalar (default 0.5; about 0.7+ for dramatic speech). `cfg_weight` is also continuous. No tags.
  - Turbo and Nano: inline tags `[laugh]`, `[chuckle]`, `[cough]` "and more". The full list is not published.
  - Sigh, breath and hesitation are not documented.
  - Source: https://github.com/resemble-ai/chatterbox
- **Resemble Dramabox** (same publisher, 2026) is covered below.
- **Live on M1 Pro: maybe, leaning yes.**
  - The MLX 4-bit to 8-bit builds are 0.4–1.3 GB.
  - Apple speed is published only for Flash (M4) and Nano (CPU).
  - The project is retired.

## Qwen3-TTS (Alibaba Qwen)

- **Variants,** released 2026-01-22. https://github.com/QwenLM/Qwen3-TTS
  - 12Hz-1.7B-VoiceDesign: voice from a text description.
  - 12Hz-1.7B-CustomVoice: 9 presets plus instruction control.
  - 12Hz-1.7B-Base: 3-second cloning.
  - 12Hz-0.6B-CustomVoice: presets.
  - 12Hz-0.6B-Base: cloning.
  - Qwen3-TTS-Tokenizer-12Hz.
  - The 25 Hz variants appear only in the paper.
- **Successor:** none found. No Qwen open TTS has appeared since January 2026, and all repos were last modified 2026-01-29 or earlier. https://huggingface.co/api/models?author=Qwen&search=TTS
  - The proprietary "Qwen-Audio-3.1-TTS-Plus" tops the Artificial Analysis board. It is an API model, not open.
- **Size:**
  - 1.7B-VoiceDesign: 1.92B params, ≈4.5 GB (model 3.83 + speech_tokenizer 0.68). https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign?blobs=true
  - 0.6B-Base: 0.91B params, ≈2.5 GB. https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-0.6B-Base?blobs=true
- **Licence:** Apache-2.0 for code and weights. Not gated.
- **Apple silicon:**
  - mlx-audio covers all five variants, at 4-, 5-, 6- and 8-bit and bf16.
  - mlx-audio's own table for 1.7B-CustomVoice-6bit at batch 1: throughput 1.67×, average TTFB 84.8 ms, memory 3.88 GB. The chip is not named. https://github.com/Blaizzy/mlx-audio/tree/main/mlx_audio/tts/models/qwen3_tts
  - GGUF + Metal through audio.cpp and through qwen3-tts.cpp (MIT, CoreML code predictor). https://github.com/predict-woo/qwen3-tts.cpp
  - The official code targets CUDA.
- **Streaming:** yes.
  - Paper Table 2, internal vLLM, GPU not named: first packet 97 ms for 0.6B and 101 ms for 1.7B. https://arxiv.org/html/2601.15621
  - HF Open TTS streaming, A100: the 1.7B-CustomVoice through audio.cpp has TTFA p50 22.0 ms. Through faster-qwen3-tts it is 389 ms (table above).
- **Metrics:**
  - Seed-TTS WER: 1.7B-Base zh 0.77, en 1.24. 0.6B-Base zh 0.92, en 1.32. https://github.com/QwenLM/Qwen3-TTS
  - InstructTTSEval EN (APS/DSD/RP): VoiceDesign 82.9/82.4/68.4. CustomVoice 77.3/77.1/63.7.
  - HF Open TTS Leaderboard, English: 1.7B-CustomVoice is #13 without cloning (ER 0.78, UTMOS 4.43). 1.7B-Base is #5 with cloning (SIM 72.91).
- **Voice identity:** voice design from text (1.7B only), 9 presets (CustomVoice), or a 3-second clone (Base).
- **Expressiveness:**
  - Emotion, tone and rate come from a natural-language `instruct` string.
  - Laughter, sighs, breaths and fillers are not documented. https://arxiv.org/html/2601.15621
  - No continuous controls.
- **Live on M1 Pro:** yes for 0.6B. Maybe-to-yes for 1.7B at 4–6 bit (3.88 GB at 1.67× on an unnamed Mac).

## Zonos (Zyphra): v0.1 transformer and hybrid, ZONOS2, ZONOS3-Mini

- **v0.1 (Feb 2025):**
  - Transformer: 1.62B params, 3.25 GB. https://huggingface.co/api/models/Zyphra/Zonos-v0.1-transformer?blobs=true
  - Hybrid: 1.65B params, 3.30 GB. It needs an RTX 3000-series or newer GPU. https://huggingface.co/api/models/Zyphra/Zonos-v0.1-hybrid?blobs=true
  - Apache-2.0, not gated, last modified 2025-06-03.
  - About 2× real time on an RTX 4090. Streaming is not documented. https://github.com/Zyphra/Zonos
- **v0.1 controls** (all **continuous** except language and speaker_noised): https://raw.githubusercontent.com/Zyphra/Zonos/main/CONDITIONING_README.md
  - `emotion`: an 8-dim vector (Happiness, Sadness, Disgust, Fear, Surprise, Anger, Other, Neutral).
  - `pitch_std`: 0–400 (about 20–45 normal, 60–150 expressive).
  - `speaking_rate`: 0–40 phonemes per second.
  - `fmax`: 0–24000.
  - Hybrid only: `vqscore_8` and `dnsmos_ovrl`.
  - Laughter, sighs and breaths are not documented.
- **v0.1 Apple paths:**
  - mlx-community/Zonos-v0.1-transformer-bf16 (3.60 GB). It supports the emotion vector, pitch and rate. https://huggingface.co/mlx-community/Zonos-v0.1-transformer-bf16
  - GGUF builds exist.
  - One M1 Mac mini 16 GB report: about 13 s of audio in about 7 min. Probably the CPU path; unverified. https://jasontech.tistory.com/3
- **v0.1 leaderboard:** it is the Elo anchor (1000, #89) on Artificial Analysis.
- **ZONOS2 (2026-06-12):** https://www.zyphra.com/our-work/zonos2
  - MoE, 8B total, 900M active, Apache-2.0. model.pth is 15.3 GB. https://huggingface.co/api/models/Zyphra/ZONOS2?blobs=true
  - The card says "Linux only … NVIDIA GPU".
  - Controls: 8 discrete speeds, quality dials, stable/expressive modes. No emotion vector.
  - Live on M1 Pro: **no** (15 GB).
- **ZONOS3-Mini (2026-11-09):** https://www.zyphra.com/our-work/zonos3-mini
  - MoE, 800M total, about 100M active (64 experts, top-2). 11 layers: 9 Gated DeltaNet + 2 attention. ZAC-1 codec at 15 Hz. Output 44.1 kHz. https://huggingface.co/Zyphra/ZONOS3-Mini
  - Paper: arXiv 2611.16525 (not read).
  - Download: the repo totals 30.92 GB because it holds PyTorch, GGUF, WebGPU and teacher files. One variant is small:
    - GGUF backbone 0.66 GB + codec 2.20 GB (or zac-keep2 0.45 GB).
    - mlx-community/ZONOS3-Mini 1.41 GB.
    - Source: https://huggingface.co/api/models/Zyphra/ZONOS3-Mini?blobs=true
  - Weights Apache-2.0. Not gated.
  - Runtimes: SGLang, an MLX server, C++/ggml (Metal), WebGPU, mlx-audio and audio.cpp.
  - Vendor TTFA: under 150 ms on an M3 MacBook Air. https://www.zyphra.com/our-work/zonos3-mini
  - Median TTFA 80 ms at 8 concurrent requests on an H100. https://huggingface.co/Zyphra/ZONOS3-Mini
  - HF Open TTS streaming, A100: TTFA p50 12.1 ms, RTFx 14.1, #1. CPU: TTFA p50 163 ms, RTFx 3.11 (tables above).
  - **Controls:** "activation steering" with signed, **continuous** strengths: emotion (happy, angry, scared, arousal), pace, projection, liveliness, whisper.
    - Blog examples: pace ±2, projection ±3, liveliness ±8, happy +3.5, scared +8, whisper +4.
    - Steering can apply to a word span during streaming.
    - Zyphra calls the controls "targets, not guarantees". The blog states no valid range.
    - Source: https://www.zyphra.com/our-work/zonos3-mini
  - **Bucketed conditioning:** loudness (10 buckets), f_max (10) and speaking rate (30).
  - **MLX caveat:** the mlx-community port does not expose the steering. It exposes only loudness, fmax, rate, speed and speaker_cfg. https://huggingface.co/mlx-community/ZONOS3-Mini and https://github.com/Neywa-Labs/mlx-audio/blob/main/mlx_audio/tts/models/zonos3/README.md
  - Voice: 27 presets; cloning from 5–60 s of audio with no transcript; a 192-d speaker embedding; accent task vectors.
  - Laughter, sighs and breaths are not mentioned. There is no breathiness control.
  - Metrics:
    - The card has no WER/SIM table, only a ZTTS2-Eval plot.
    - Vendor "TTS Capability Index": #1 among open models (vendor benchmark).
    - HF Open TTS Leaderboard: #23 without cloning (ER 0.94, UTMOS 4.37), #12 with cloning (SIM 70.48).
  - **Live on M1 Pro: yes, plausibly.** About 100M active parameters, a vendor M3 Air TTFA under 150 ms, and a 3.11× real-time CPU figure on the leaderboard. To use continuous steering you need the PyTorch or official ggml path, not mlx-audio.

## Fish Audio S2 Pro, OpenAudio S1 / S1-mini, Fish Audio Drama 3

- **S2 Pro (fishaudio/s2-pro, March 2026):**
  - 5B params (Slow AR 4B + Fast AR 400M, Dual-AR, RVQ codec). ≈11 GB (9.12 GB of safetensors + codec 1.87 GB). Not gated. https://huggingface.co/api/models/fishaudio/s2-pro?blobs=true
  - Report: arXiv 2603.08823.
  - **Licence trap:** weights use the Fish Audio Research License (non-commercial; commercial needs a written licence). It forbids using outputs to improve other foundation models and requires a "Built with Fish Audio" credit. https://huggingface.co/fishaudio/s2-pro/blob/main/LICENSE.md
  - Expressiveness: free-form inline `[tag]` descriptions, "15,000+" of them, such as `[laughing]`, `[sigh]`, `[inhale]`, `[chuckle]`, `[whisper]`, `[pitch up]`. None is continuous. https://huggingface.co/fishaudio/s2-pro
  - Metrics, vendor tech report: https://arxiv.org/html/2603.08823v2
    - Seed-TTS-Eval WER zh 0.54, en 0.99.
    - EmergentTTS-Eval win rate: overall 81.88%, Paralinguistics 91.61%, Emotions 86.61%.
    - These win rates are against a different baseline from the Higgs table below, so the two are not comparable.
  - Streaming: RTF 0.195 and TTFA about 100 ms on an H200.
  - Apple: mlx-community fish-audio-s2-pro-8bit 6.73 GB and bf16 11.01 GB.
    - M5 Max 128 GB, bf16: 0.82–1.15× real time, peak 15.9–17.9 GB. https://zackproser.com/blog/local-tts-studio
  - Leaderboards: AA #48 (1105). It was removed from the HF Open TTS Leaderboard on 26-11-2026, with no reason given.
  - **Live on M1 Pro: no** (11 GB; about 1× real time even on an M5 Max).
- **Fish Audio S2.1 Pro:** AA lists it as proprietary (#26, 1179). No open repo was found under fishaudio. https://huggingface.co/api/models?author=fishaudio
- **OpenAudio S1-mini:**
  - 0.5B, distilled from S1 (4B, proprietary). CC-BY-NC-SA-4.0, **gated**. https://huggingface.co/fishaudio/s1-mini
  - Seed-TTS Eval EN: WER 0.011, CER 0.005.
  - Discrete parenthesis markers: 47 emotions (including "hesitating"), tones (whispering, shouting), and specials (laughing, chuckling, sobbing, sighing, panting, groaning). No breath marker.
  - Download size: not read. No mlx-audio entry.
  - AA #77 (1044).
  - Live: **maybe** (small; no Apple data).
- **Fish Audio Drama 3 (Oct 2026):**
  - 35B total / 3B active MoE with FP8 experts. 41.50 GB. https://huggingface.co/fishaudio/drama-3
  - Fish Audio Community License: free non-commercial use; commercial use only under USD 500k annual revenue; no hosted service. https://huggingface.co/fishaudio/drama-3/raw/main/LICENSE
  - Inline tags such as [sighs] and [laughs]. Cloning with a transcript, up to 16 speakers.
  - TTFA p50 88.9 ms on an H200.
  - **It is the top open-weight model on AA** (#8, 1280), and the Preview is #14. HF Open TTS Leaderboard: #40 (ER 1.72).
  - MLX: 3-bit 19.75 GB, 4-bit 23.78 GB.
  - **Live on M1 Pro: no** (at least 19.8 GB even at 3-bit).

## Breeze TTS 2 (BreezeBlue = RESONIA, INC., Delaware)

- **Publisher:** the LICENSE names the licensor as "RESONIA, INC., doing business as BreezeBlue", under Delaware law. Licence v1.1, updated 2026-09-01. https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE
- **Release:** weights and code on 2026-08-25. https://github.com/BreezeBlue-ai/breeze-tts
- **Size:** 3B on the card. The repo is 7.68 GB, including a Qwen3-TTS-based tokenizer of 0.68 GB. The HF Open TTS Leaderboard lists 3.47B. Not gated. https://huggingface.co/api/models/BreezeBlue/Breeze-TTS-2?blobs=true
- **Licence trap:** code Apache-2.0; weights BreezeBlue Research and Non-Commercial License. Self-hosted outputs are non-commercial. Personal and hobbyist use is allowed. Cloning a real person needs consent. https://huggingface.co/BreezeBlue/Breeze-TTS-2
- **Expressiveness:**
  - Inline vocal-event tags "such as" `(laugh)`, `(cough)`, `(clears throat)`, `(sigh)` in English, and `[笑]`, `[叹气]` in Chinese.
  - Natural-language "voice direction" for tone, emotion and pace, with CFG 4 recommended.
  - No continuous control. Breath and hesitation are not documented.
  - Source: https://huggingface.co/BreezeBlue/Breeze-TTS-2 and https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/mlx_audio/tts/models/breeze_tts/README.md
- **Voice:** clone (reference + transcript), design (text description), or direction (reference + instruction).
- **Streaming:** TTFA under 40 ms and RTF 0.32 on an H100 fast path. The official code is Linux/CUDA only.
  - HF Open TTS streaming, A100: TTFA p50 44.1 ms, RTFx 2.49.
- **Metrics:**
  - No Seed-TTS or EmergentTTS numbers are published.
  - HF Open TTS Leaderboard: #30 without cloning (ER 1.10, UTMOS 3.95), #14 with cloning (SIM 71.61).
  - AA #15 (1231): the third open-weight model on AA.
- **Apple:**
  - mlx-community Breeze-TTS-2-mlx: bf16 7.63 GB, 8-bit 4.60 GB, 4-bit 3.04 GB.
  - On an M5 Pro 48 GB: 8-bit TTFA p50 178 ms, RTF 0.535, peak 7.23 GiB. BF16: 272 ms, RTF 0.868, peak 9.22 GiB. https://soniqo.audio/guides/breeze
  - Community pruned build mchen04/Vireo-TTS-3B-MLX-mixed4bit (2.1 GB), on an **M2 MacBook Pro 16 GB**: 1.12–1.21× real time cloning, 0.91× voice design, warm TTFA 285–322 ms, peak 3.0 GB. https://huggingface.co/mchen04/Vireo-TTS-3B-MLX-mixed4bit
  - GGUF through audio.cpp.
- **Live on M1 Pro: maybe.** Only a pruned 4-bit build reaches about 1.1–1.2× on an M2 16 GB. The M1 Pro has more GPU cores than the M2 but an older architecture, so the outcome is unverified.

## VibeVoice (Microsoft): 1.5B, 7B (Large), Realtime-0.5B

- **Takedown history:**
  - Released 2025-08-25.
  - On 2025-09-05 Microsoft "removed the VibeVoice-TTS code from this repository", citing responsible AI. https://github.com/microsoft/VibeVoice
  - The 7B weights are marked "Disabled" on the 1.5B card. https://huggingface.co/microsoft/VibeVoice-1.5B
  - Community forks keep the code: https://github.com/vibevoice-community/VibeVoice
  - Since 2026 the repo has shipped only ASR models.
- **1.5B:** Qwen2.5-1.5B LLM (HF metadata says 3B params). 5.41 GB. MIT, not gated. https://huggingface.co/api/models/microsoft/VibeVoice-1.5B?blobs=true
- **Realtime-0.5B:** Qwen2.5-0.5B + an acoustic decoder of about 340M. 2.04 GB. MIT. Released 2025-12-03. https://huggingface.co/api/models/microsoft/VibeVoice-Realtime-0.5B?blobs=true
- **Metrics:**
  - Paper Table 2, Seed test for 1.5B: en WER 3.04, SIM 0.689. https://arxiv.org/html/2508.19205
  - Realtime-0.5B: LibriSpeech test-clean WER 2.00, SIM 0.695. https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B
  - HF Open TTS Leaderboard: Realtime-0.5B #28 (ER 1.02, UTMOS 4.46). 1.5B #47 (ER 3.63).
  - AA: 1.5B #91 (955).
- **Streaming:** Realtime streams text in and audio out, with first audible audio at about 300 ms ("hardware dependent"). Microsoft says "Mac M4 Pro achieve[s] realtime" but gives no number. https://raw.githubusercontent.com/microsoft/VibeVoice/refs/heads/main/docs/vibevoice-realtime-0.5b.md
- **Voice identity:**
  - Realtime: preset voices only. The tokenizer was withheld to prevent cloning.
  - 1.5B: clones from a speech prompt, up to 4 speakers.
  - Outputs carry an audible disclaimer and a watermark.
- **Expressiveness:** none controllable. "Spontaneous" emotion and singing are claimed. Laughter is not documented.
- **Apple:**
  - mlx-community VibeVoice-Realtime-0.5B: 4-bit 0.73 GB to fp16 2.14 GB.
  - Community CoreML port claims about 1.4× real time "on device" (unverified). https://huggingface.co/mlboydaisuke/VibeVoice-Realtime-0.5B-CoreAI
- **Live on M1 Pro:**
  - Realtime: maybe. It fits, but it is uncontrollable and has no cloning.
  - 1.5B: maybe/no.
  - 7B: no (withdrawn).

## IndexTTS2 and IndexTTS-2.5 (bilibili IndexTeam)

- **Releases:** IndexTTS-2 on 2025-09-08, IndexTTS-2.5 on 2026-08-10 (release v2.5.0 dated 2026-08-13). Last commit 2026-09-29. https://github.com/index-tts/index-tts
- **Params:**
  - 2.5 card: "~0.8B (GPT backbone)". https://huggingface.co/IndexTeam/IndexTTS-2.5
  - HF Open TTS Leaderboard: 1.67B total.
  - The IndexTTS2 paper gives no counts. https://arxiv.org/abs/2506.21619
- **Download:**
  - IndexTTS-2: 5.90 GB.
  - IndexTTS-2.5: 5.49 GB.
  - Aux models (w2v-bert-2.0, MaskGCT codec, CAMPPlus, BigVGAN) download on first run; their size was not read.
  - Ungated. The 2.5 card says roughly 6 GB of VRAM on an NVIDIA GPU.
- **Licence:** code and weights use the "bilibili Model Use License Agreement".
  - Commercial use is allowed.
  - Above 100M MAU or RMB 1B revenue you need a separate licence.
  - Clause: you may not use it to improve other models, except non-commercial ones.
  - Source: https://github.com/index-tts/index-tts/blob/main/LICENSE
- **Apple:**
  - Community MLX port vanch007/mlx-indextts2, M3 Max, 8-bit GPT, 16 diffusion steps: warm RTF 1.614 for v2.0 and 1.059 for v2.5, so slower than or about real time. https://github.com/vanch007/mlx-indextts2
  - mlx-community repos: IndexTTS-2-MLX 4.33 GB, IndexTTS-2-fp16 4.69 GB, IndexTTS-2.5-fp16 4.48 GB.
  - mlx-audio's `indextts` directory looks like IndexTTS-1/1.5 (no s2mel). Unverified.
- **Streaming:** none officially. The MLX port only streams completed segments.
- **RTX 4090 RTF** (README): 2.0 fp16 0.3257; 2.5 bf16 0.2065.
- **Metrics:**
  - IndexTTS2 paper Table 1: SeedTTS test-en WER 1.521, SS 0.860; LibriSpeech test-clean WER 3.115, SS 0.870. https://arxiv.org/abs/2506.21619
  - 2.5 README, CV3-Eval en: WER 5.12, SS 68.06.
  - HF Open TTS Leaderboard: 2.5 is #37 without cloning (ER 1.60) and #16 with cloning.
- **Voice identity:** zero-shot cloning from one clip.
- **Expressiveness:** this has the richest **continuous** interface in the survey.
  - `emo_vector`: 8 floats [happy, angry, sad, afraid, disgusted, melancholic, surprised, calm].
  - `emo_alpha`: 0.0–1.0, blending in an emotion reference clip.
  - `duration_factor`: 0.5–2.0 (2.5 only).
  - Also a separate emotion reference audio, and emotion from text via a Qwen model.
  - No laughter, sigh or breath tags are documented.
  - Source: https://github.com/index-tts/index-tts
- **Live on M1 Pro: no.** It is about 1× real time or slower on an M3 Max, has no token streaming, and is about 5.5 GB plus aux models.

## Dia (1.6B) and Dia2 (1B, 2B), Nari Labs

- **Dia 1.6B:**
  - Apache-2.0, ungated. The dia-v1.pth file is 6.44 GB. https://github.com/nari-labs/dia
  - The README says it was "tested on only GPUs". On an RTX 4090 it runs at 2.1× real time with compile, using about 4.4 GB of VRAM.
  - No streaming.
  - Inline non-verbal tags: (laughs), (sighs), (gasps), (inhales), (exhales), (coughs), (clears throat), (mumbles), (chuckle) and others. The README warns they "might result in unexpected output".
  - Voice is random per generation unless an audio prompt and its transcript are given.
  - No continuous controls.
  - DSM paper Table 3: Dia EN WER 2.79. https://arxiv.org/abs/2509.08753
  - Last commit 2025-11-19.
- **Dia2:**
  - Released 2025-11-19. Dia2-1B 4.31 GB, Dia2-2B 7.68 GB. Apache-2.0. Mimi codec. English. https://github.com/nari-labs/dia2
  - It can start audio from the first words. The real streaming server is listed as "upcoming".
  - Non-verbal tags are not documented.
  - Last commit 2025-11-29, so dormant.
  - mlx-community/Dia2-2B-bf16 (4.23 GB, Swift MLXEngine): "On an M5 Max … ≈ 1.8× realtime". https://huggingface.co/mlx-community/Dia2-2B-bf16
- **Live on M1 Pro:** Dia 1.6B no (no streaming). Dia2-1B maybe; the M1 Pro is likely near or below real time (unverified).

## Orpheus (Canopy Labs)

- **Model:** Orpheus 3B 0.1 (Llama-3.2-3B + SNAC). The fp32 safetensors are 15.13 GB. https://github.com/canopyai/Orpheus-TTS
  - Multilingual research release in 2025-04 (fr, de, ko, hi, zh, es_it).
  - The planned 1B/400M/150M models were never released.
- **Licence and maintenance:** Apache-2.0; the HF repo is gated (auto-approve). Last commit 2025-12-05. Low activity.
- **Apple:**
  - mlx-community orpheus-3b-0.1-ft: 4-bit 1.89 GB, 6-bit 2.71 GB, 8-bit 3.54 GB, bf16 6.63 GB.
  - GGUF Q4_K_M: 2.36 GB.
  - Whether mlx-audio still loads it through its `llama` dir is unverified (the README no longer names Orpheus).
  - No Apple speed published.
- **Streaming:** "~200ms streaming latency", hardware not stated.
- **Metrics:** DSM paper: EN WER 3.51, SIM 38.86. https://arxiv.org/abs/2509.08753
- **Voices and expressiveness:** 8 English presets. Inline tags `<laugh> <chuckle> <sigh> <cough> <sniffle> <groan> <yawn> <gasp>`. No continuous control.
- **Live on M1 Pro: maybe.** A 3B autoregressive model emitting SNAC tokens is likely borderline (unverified). Unmaintained.

## Maya1, Maya2 Native, Veena (Maya Research)

- **Maya1:**
  - 3.30B params (Llama, 28 layers) + SNAC. 6.60 GB in bf16. Apache-2.0, ungated. https://huggingface.co/maya-research/maya1
  - Voice design from a natural-language description. No cloning documented.
  - Inline tags: `<laugh> <laugh_harder> <giggle> <chuckle> <sigh> <exhale> <gasp> <gulp> <cry> <whisper> <angry> <excited> <sarcastic>` and others.
  - The card says tags carry no "exact timestamp, duration or intensity". No continuous control.
  - Streaming latency "below 100 ms, depending on hardware", on CUDA.
  - mlx-community/maya1-4bit is listed at 8.52 GB, which is odd for 4-bit; not checked.
  - Leaderboards: AA #74 (1050). TTS Arena #36 (1411, inactive).
  - Live: **maybe** (same profile as Orpheus).
- **Maya2 Native (2026-10-25):**
  - 2.50B unique params (Qwen3-1.7B + 555M depth decoder + Mimi). 5.06 GB in bf16. Apache-2.0. https://huggingface.co/maya-research/maya2-native
  - 11 Indic languages + English. 20 presets plus cloning from 3–10 s.
  - Tags `[laughs] [sighs] [whispers]` are "best effort and were not the focus of this release".
  - TTFA about 14 ms on an H100.
  - mlx-audio loads `maya-research/maya2-native`. A community MLX 8-bit build exists (aruntemme/maya2-native-mlx-8bit, 3.33 GB); loader compatibility is unverified.
  - HF Open TTS Leaderboard: #33 without cloning, #18 with cloning; streaming #2 (TTFA p50 19.1 ms on A100).
  - Live: **maybe** (Indic-focused; tags best effort).
- **Maya 2 Flash / Global:** AA lists them as proprietary. No open weights found.
- **Veena:** open (TTS Arena, #37, inactive); Indic. Not researched further.

## Sesame CSM-1B

- **Model:** Llama-3.2-1B backbone + audio decoder + Mimi. Apache-2.0. https://github.com/SesameAILabs/csm
  - The repo is **gated**, and it also needs the gated meta-llama/Llama-3.2-1B.
  - The demo voice model is not released.
  - Last commit 2025-05-27.
- **Apple:** the example code selects `mps`. mlx-community csm-1b-8bit 1.71 GB, csm-1b-fp16 3.11 GB. No Apple speed published.
- **Metrics:**
  - DSM paper: EN WER 3.82, SIM 74.44.
  - Higgs v2 card, EmergentTTS: Emotions 15.96%. https://huggingface.co/bosonai/higgs-tts-2-3b-base
- **Expressiveness:** only through conversational context (previous audio and text segments). No tags, no continuous control.
- **Live on M1 Pro:** maybe to run; a poor fit for driven expressiveness.

## Kyutai TTS (DSM) and Kyutai Pocket TTS

- **Kyutai TTS 1.6B (tts-1.6b-en_fr):**
  - "Actually 1.8B parameters". 4.07 GB. Weights CC-BY-4.0; code MIT/Apache. https://huggingface.co/kyutai/tts-1.6b-en_fr
  - Official MLX path through moshi-mlx with `--quantize 8/4` "if the model is not fast enough to keep with real-time". No Apple speed published. https://github.com/kyutai-labs/delayed-streams-modeling
  - True text-in streaming: 150 ms latency on an H100 (DSM paper Table 6). https://arxiv.org/abs/2509.08753
  - DSM paper: EN WER 1.72, SIM 76.46. MUSHRA EN 54.8.
  - Cloning is restricted to pre-computed voice embeddings. No tags or emotion control.
  - Live: **maybe**.
- **Pocket TTS:**
  - "100M parameters". One model is 0.07–1.30 GB. Code MIT, weights CC-BY-4.0. https://github.com/kyutai-labs/pocket-tts
  - The repo with cloning is gated (auto). v4.0.1 was released 2026-10-21; last commit 2026-11-30.
  - "~200ms to get the first audio chunk". "~6x real-time on a CPU of MacBook Air M4", on 2 CPU cores. The README saw no GPU speedup on Apple silicon.
  - Ports: Rust, community CoreML, ONNX, WASM. mlx-community pocket-tts: 4-bit 0.09 GB to full 0.24 GB.
  - HF Open TTS Leaderboard: #4 without cloning (ER 0.71), #7 with cloning.
  - No expressiveness controls.
  - Live: **yes**, but not expressive.
- **Phonon 31M (Gradium, built on Pocket TTS):**
  - Apache-2.0; the 40M variants are gated CC-BY-NC. https://huggingface.co/gradium/phonon-31m-en
  - AA #46 (1108), the fifth open-weight model on AA. HF Open TTS Leaderboard: #11 without cloning, **#1 with cloning**.
  - About 100 presets, no expressiveness controls. Live: yes, but not expressive.

## Higgs Audio v2 ("Higgs TTS 2") and Higgs Audio v3 ("Higgs TTS 3"), Boson AI

- **v2:**
  - bosonai/higgs-tts-2-3b-base: "3.6B (LLM) + 2.2B (Audio Dual FFN)". 11.58 GB in bf16. https://huggingface.co/bosonai/higgs-tts-2-3b-base
  - Weights use the "Boson Higgs Audio 2 Community License", based on Llama 3: more than 100,000 annual active users needs an expanded licence. The GitHub repo is archived ("you no longer need this repo"). https://github.com/boson-ai/higgs-audio
  - v2 card: SeedTTS-Eval WER 2.44, SIM 67.70. EmergentTTS Emotions 75.71%.
  - Control: natural-language scene description + cloning. No tag list. Not continuous.
  - mlx-audio, M5 Max, long-prompt RTF: bf16 0.60 at 6.8 GB, q8 0.36 at 6.18 GB, q6 0.33 at 4.75 GB, q4 0.26 at 3.32 GB (q4 is "deferred — seed-sensitive"). https://github.com/Blaizzy/mlx-audio/blob/main/docs/models/tts/higgs_audio.md
  - Live: **maybe-to-no**.
- **v3 (created 2026-06-04):**
  - bosonai/higgs-tts-3-4b (bosonai/higgs-audio-v3-tts-4b redirects to it). About 4B, Qwen3-based. 9.32 GB in bf16. 100+ languages. https://huggingface.co/bosonai/higgs-tts-3-4b
  - **Licence trap:** "Boson Higgs TTS 3 Research and Non-Commercial License". A "Creator Use Grant" allows monetized creator content with credit.
  - **Controls:** inline `<|category:value|>` tokens, all discrete.
    - Emotion: 21 values (e.g. amusement, contemplation, longing, sadness, helplessness).
    - Style: singing, shouting, whispering.
    - SFX: cough, laughter, crying, screaming, humming, sigh, sniff and others; each must be followed by its onomatopoeia, e.g. "Hehe".
    - Prosody: speed_very_slow…very_fast (≈0.65×–1.4×), pitch_low or high (≈−3 / +2.5 semitones), pause or long_pause, expressive_high or low.
    - Zero-shot cloning.
  - **Metrics** (vendor table on the v3 card):
    - SeedTTS WER 1.11.
    - EmergentTTS overall 53.65%, Paralinguistics 68.57%, Emotions 53.75%.
    - That is the highest overall in the vendor's table: Fish S2 Pro 43.80, MOSS-TTS-v1.5 43.89, OmniVoice 40.82, Qwen3-TTS 38.84, IndexTTS-2 31.12.
  - Streaming: "sub-second time-to-first-audio"; on 1×H100, mean latency 617 ms and RTF 0.147.
  - Leaderboards: AA #81 (1034). HF Open TTS Leaderboard: #45 without cloning (ER 2.36), #8 with cloning; streaming A100 TTFA p50 155.6 ms.
  - Apple:
    - mlx-audio loads the bf16 repo (9.3 GB).
    - Community q6 build: whitelabel/mlx-q6-higgs-tts-3-4b, 3.73 GB.
    - Community 4-bit build: Reza2kn/Higgs-Audio-v3-TTS-4bit-MLX, 2.06 GB, "not a complete drop-in runtime yet".
    - No Apple speed published.
  - **Live on M1 Pro: maybe.** It needs a quantized build. Its real-time speed is unverified.

## CosyVoice 2 and Fun-CosyVoice3 (FunAudioLLM / Tongyi)

- **Repo:** github.com/FunAudioLLM/CosyVoice now redirects to QwenAudio/CosyVoice. Last pushed 2026-05-25. https://github.com/FunAudioLLM/CosyVoice
- **CosyVoice2-0.5B (2024-12):**
  - The repo is 4.86 GB; about 3.5–4 GB is needed (my arithmetic). Apache-2.0.
  - Bi-streaming, latency "as low as 150ms", hardware not stated.
  - Card table: test-en WER 2.57, SIM 65.9. https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
  - TTS Arena #40 (1380, inactive).
- **Fun-CosyVoice3-0.5B-2512 (2025-12):**
  - The repo is 9.75 GB; one variant is about 5.4 GB (my arithmetic). Apache-2.0. https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
  - Card table: base en WER 2.24, SIM 71.8; RL en 1.68, SIM 69.5.
  - HF Open TTS Leaderboard: RL #14 without cloning, #9 with cloning. In streaming on A100, TTFA p50 is 2566 ms, the slowest in that table.
- **Expressiveness:**
  - The tokenizer defines inline tokens `[breath] [quick_breath] [laughter] <laughter></laughter> <strong></strong> [sigh] [cough] [lipsmack] [mn] …`. https://raw.githubusercontent.com/FunAudioLLM/CosyVoice/main/cosyvoice/tokenizer/tokenizer.py
  - Natural-language instructions through `inference_instruct2`: emotions, speed, volume, dialects.
  - The only **continuous** control is `speed`. https://raw.githubusercontent.com/FunAudioLLM/CosyVoice/main/cosyvoice/cli/cosyvoice.py
  - Training on all of these tags for v3 is unverified.
- **Apple:**
  - No official MPS or MLX path; MPS PR #1869 is open (not read).
  - Community MLX 4-bit and 8-bit builds (aufklarer, mlx-community via mlx-audio-plus). Rust/Candle with Metal.
  - No Apple speed published.
- **Live on M1 Pro:** maybe.

## Step-Audio-EditX (StepFun)

- **Size:** 3B on the README, 4B per the HF metadata. 8.31 GB (AWQ-4bit 3.79 GB). https://huggingface.co/stepfun-ai/Step-Audio-EditX
- **Licence:** code Apache-2.0; no weights licence stated. Last push 2026-04-09. https://github.com/stepfun-ai/Step-Audio-EditX
- **Hardware:** CUDA only; about 12 GB at batch 1.
- **Expressiveness:** it is an iterative editor of existing audio.
  - 14 discrete emotions and 32 styles.
  - Paralinguistic tags: sigh, inhale, laugh, chuckle, exhale, breath, uhm, and others.
  - Intensity grows only by running more edit iterations. No continuous control.
- **Leaderboard:** AA #49 (1101).
- **Live on M1 Pro: no.**

## VoxCPM 0.5B, 1.5 and 2 (OpenBMB)

- **Models:** 0.5B (2025-09, 1.61 GB), 1.5 (2025-12, 1.95 GB), 2 (2026-04, 2B, 4.96 GB, 48 kHz, 30 languages). Apache-2.0. Pushed 2026-11-09. https://github.com/OpenBMB/VoxCPM
- **Apple:**
  - MPS through `device="auto"`.
  - mlx-community VoxCPM2: 4-bit 2.30 GB, 8-bit 3.23 GB, bf16 4.96 GB. VoxCPM1.5: 4-bit 0.63 GB to fp16 1.95 GB.
  - CoreML/Neural Engine port for 1.0 and 1.5 beta (not read).
  - llama.cpp-omni: VoxCPM2 Q8_0 on an M4 Pro runs at **RTF ~1.76**, slower than real time.
- **Metrics:**
  - Seed-TTS-eval EN: VoxCPM2 WER 1.84, SIM 75.3.
  - InstructTTSEval EN for VoxCPM2: APS 84.2, DSD 83.2, RP 71.4.
  - HF Open TTS Leaderboard: #44 without cloning, #17 with cloning; RTFx 1.85 on H200.
- **Voice:** VoxCPM2 does voice design from a parenthesised description and controllable cloning (clip + style instruction).
- **Expressiveness:** emotion comes from instructions. No laughter or breath tags documented. The continuous knobs (`cfg_value`, `inference_timesteps`) are not emotional.
- **Live on M1 Pro:** VoxCPM2 maybe (unlikely, being slower than real time on an M4 Pro). VoxCPM1.5 maybe.

## Spark-TTS-0.5B (SparkAudio)

- **Size:** 0.5B (Qwen2.5). 3.95 GB; mlx-community 4-6bit 2.21 GB to bf16 2.92 GB. https://huggingface.co/SparkAudio/Spark-TTS-0.5B
- **Licence trap:** code Apache-2.0; weights CC-BY-NC-SA-4.0. The card says the licence was "updated from Apache 2.0".
- **Maintenance:** last push 2025-04-09, so stale.
- **Controls:** gender is discrete; pitch and speed each take one of 5 discrete levels. No laughter. https://raw.githubusercontent.com/SparkAudio/Spark-TTS/main/sparktts/utils/token_parser.py
- **Leaderboard:** TTS Arena #44 (1255, preliminary, inactive).
- **Live:** maybe; low expressiveness.

## MOSS-TTSD and the MOSS-TTS family (OpenMOSS)

- **Models:**
  - MOSS-TTSD v1.0: 8B, 16.73 GB, 2026-02-10. https://github.com/OpenMOSS/MOSS-TTSD
  - MOSS-TTS v1.5: 8B, 17.0 GB.
  - MOSS-TTS-Local-Transformer v1.5: 4B, 9.12 GB.
  - MOSS-TTS-Realtime: 1.7B, 4.68 GB.
  - MOSS-TTS-Nano: ~0.1B, 0.24 GB.
  - All Apache-2.0. https://github.com/OpenMOSS/MOSS-TTS
- **Nano licence trap:** the README says to treat Nano as "not yet licensed for redistribution". https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- **Expressiveness:** no emotion or paralinguistic tags; only `[pause X.Ys]` and duration tokens.
- **Metrics:** Seed-TTS-eval EN, 8B: WER 1.84, SIM 70.86. HF Open TTS Leaderboard: MOSS-TTS #43 without cloning, #10 with cloning.
- **MLX:** mlx-community MOSS-TTS-8B-8bit 10.48 GB; Local-Transformer-v1.5 4-bit 2.62 GB; MOSS-TTSD-v1.0-MLX-8bit 8.89 GB; Nano 0.29 GB.
- **Live:** 8B models no. Realtime no or maybe (RTF 0.51 on an L20 GPU). Nano yes, but no expressive control.

## NeuTTS Air, Nano, 2E (Neuphonic)

- **Models:**
  - Air: ~552M. 3.04 GB; Q4 GGUF 0.53 GB. Apache-2.0.
  - Nano: ~229M, 0.96 GB.
  - 2E: ~236M, 0.50 GB.
  - Nano and 2E use the NeuTTS Open License 1.0, which asks for a paid licence once annual revenue reaches $5M. https://raw.githubusercontent.com/neuphonic/neutts/main/LICENSE
  - All repos are auto-gated. https://github.com/neuphonic/neutts
- **Apple:** llama.cpp (Metal or CPU). Q4 language model on an iMac M4 CPU: Air 111 tok/s, Nano 195 tok/s. With a 50 Hz codec, Air's LM runs at about 2.2× real time before the codec (my arithmetic).
- **Expressiveness:** 2E selects one of 7 discrete emotions. No laughter or breath. Outputs are watermarked.
- **Leaderboard:** neutts-nano-q8-gguf was removed from the HF Open TTS Leaderboard on 26-11-2026.
- **Live:** yes, but low expressiveness.

## Kani-TTS and Kani-TTS-2 (nineninesix)

- **v1:** 370M, with an official MLX build (1.48 GB). Code Apache-2.0; some weights "other"; NanoCodec under the NVIDIA Open Model License. The README says "Limited emotional expressivity". https://github.com/nineninesix-ai/kani-tts
- **v2 (Feb 2026):** 0.4B on LFM2, weights lfm1.0. The model file is 0.74 GB. Identity comes from a **continuous** 128-dim WavLM speaker embedding. No emotion control. https://huggingface.co/nineninesix/kani-tts-2-en
- **Live:** maybe; low expressiveness.

## Soprano (ekwek)

- **Model:** Soprano-1.1-80M (2026-01-14). 0.28 GB; MLX 5-bit 0.08 GB. Apache-2.0. Last push 2026-01-15. https://github.com/ekwek1/soprano
- **Speed and features:** up to 20× real time on CPU; under 250 ms latency on CPU; streams. A single English voice. No cloning, emotion or tags.
- **Live:** yes, but not expressive.

## Supertonic 1, 2, 3 (Supertone)

- **Models:** Supertonic 3 (2026-04-29), ~99M, 31 languages, 0.41 GB. Code MIT, weights OpenRAIL-M. ONNX. https://github.com/supertone-inc/supertonic
- **Archived:** the GitHub repo moved to supertone-oss-archive and is archived, with no further updates.
- **Speed:** Supertonic 1 ONNX on an M4 Pro CPU runs at RTF 0.012–0.023. https://huggingface.co/Supertone/supertonic
- **Expressiveness:** inline `<laugh>`, `<breath>`, `<sigh>` (GitHub says ten tags in total). Preset styles only, no cloning, no continuous control. https://huggingface.co/Supertone/supertonic-3
- **Leaderboard:** HF Open TTS #16 (ER 0.82).
- **Live:** yes. The tags are discrete and the repo is archived.

## Echo-TTS (Jordan Darefsky, HF "jordand")

- **It exists:** jordand/echo-tts-base. A 2.4B DiT per the blog (2.8B per the HF Open TTS Leaderboard). 5.60 GB. https://jordandarefsky.com/blog/2025/echo/ and https://github.com/jordandare/echo-tts
- **Licence trap:** code MIT; weights **and outputs** CC-BY-NC-SA-4.0, because it depends on the Fish S1-DAC codec.
- **Hardware and speed:** CUDA, at least 8 GB. No streaming. 30 s of audio in 1.45 s on an A100.
- **Expressiveness:** non-verbals from text such as "(laughs)". No emotion control.
- **Leaderboard:** HF Open TTS #15 without cloning, #13 with cloning.
- **MLX:** mlx-community/echo-tts-base, 5.60 GB.
- **Live: no.**

---

## Other 2026 open-weight models (not in the brief)

### Ming-3.0-tts (Ant Group / inclusionAI)
- **Release:** 2026-10-20. https://technode.com/2026/10/20/ant-group-open-sources-ming-3-0-speech-models-with-voice-design-and-audio-understanding/
- **0.5B:** Qwen2.5-0.5B backbone with a DiT head. 3.00 GB; MIT. https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
  - The HF Open TTS Leaderboard lists 1.48B. The difference probably comes from counting the DiT head, codec and speaker encoder (unverified).
- **Tiny:** MoE. 18.0 GB; MLX 4-bit 6.66 GB.
- **Leaderboards:**
  - AA #27 (1179): the fourth open-weight model on AA.
  - HF Open TTS Leaderboard: **#3 without cloning** (ER 0.70, UTMOS 4.28), #21 with cloning.
  - Speed is slow on GPU: RTFx 1.16 on H200; in streaming on A100, TTFA p50 254 ms and RTFx 0.66 (tables above).
- **Metrics (0.5B card):** Seed-TTS-eval en WER 1.584%, SIM 0.691. CV3 emotion average 72.33%. Attribute-control accuracy: speed 99%, volume 95%, pitch 86%.
- **Controls:**
  - 14 inline tags: [Breathing], [Cough], [Sigh], [Laughter], [Uhm], [Surprise-ah], [Surprise-oh], [Dissatisfaction-hnn], [Confirmation-en], [Question-ei], [Question-ah], [Question-en], [Question-oh], [Question-huh]. https://github.com/inclusionAI/Ming-3.0-tts/blob/main/cookbooks/instructions.md
  - 7 discrete emotion labels. Speed, pitch and volume at 3 levels each.
  - A free-form instruction mode, which cannot be combined with the above.
  - Voice design from a description, plus presets and cloning.
  - No continuous control.
- **Apple:** mlx-community Ming-3.0-tts-0.5B-8bit 1.62 GB, bf16 3.00 GB; also audio.cpp. No Apple speed published.
- **Live on M1 Pro: maybe.** It is the best breath/sigh/laugh/filler tag set in a small model. The GPU RTFx under 1 in streaming suggests it may not reach real time on an M1 Pro.

### Vui Nano (Fluxions)
- **Size:** 305M total, 219M active. bf16 weights are 611 MB. Code and weights Apache-2.0. https://huggingface.co/fluxions/vui and https://github.com/fluxions-ai/vui
- **Speed:** int8 vui-nano-1.1 runs at about 1.5–2.7× real time on an M4. The MLX stack is "WIP"; a C CPU engine exists.
- **Expressiveness:**
  - 21 inline tags, including [breath], [laugh], [hesitate], [sigh] and [overlap].
  - It conditions on the dialogue so far, including the user's audio, held in the KV cache for about 6 minutes.
  - Whether its SQ and WPS knobs are continuous was not read.
- **Metrics:** WER 2.9% on a 12-line eval.
- **Leaderboard:** TTS Arena #41 (1386 ± 57, preliminary).
- **Live on M1 Pro:** maybe/yes; the margin is unknown.

### OmniVoice (k2-fsa)
- **Size:** 0.6B on the card (0.81B per the HF Open TTS Leaderboard). 3.27 GB. Code Apache-2.0, **weights CC-BY-NC**. https://huggingface.co/k2-fsa/OmniVoice
- **Features:** non-verbal tags such as [laughter] (mlx-audio also lists [sigh]). Attribute-based voice design. Cloning.
- **Leaderboard:** HF Open TTS #20 without cloning, #4 with cloning.
- **MLX:** OmniVoice-4bit 1.14 GB to fp32 3.27 GB.
- **Live:** maybe/yes.

### Voxtral-4B-TTS-2603 (Mistral, 2026-03-23)
- **Size and licence:** ~4B, 8.02 GB, **weights CC-BY-NC-4.0**. https://huggingface.co/mistralai/Voxtral-4B-TTS-2603
- **Features:** 20 presets plus cloning. Emotion comes from reference audio and context only.
- **Leaderboards:** AA #51 (1094). HF Open TTS #38.
- **MLX:** 4-bit 2.54 GB, 6-bit 3.50 GB.
- **Live:** maybe at 4-bit; little control.

### Magpie-Multilingual 357M (NVIDIA)
- **Licence and features:** NVIDIA Open Model License. 5 English presets. No paralinguistics. https://huggingface.co/nvidia/magpie_tts_multilingual_357m
- **Leaderboards:** AA #65 (1064). HF Open TTS #36.

### Resemble Dramabox (2026-04)
- **Size and licence:** an IC-LoRA fine-tune of LTX-2.3 3.3B audio-only, conditioned on Gemma 3 12B text embeddings. 8.55 GB, plus the Gemma encoder. LTX-2 Community License. https://huggingface.co/ResembleAI/Dramabox
- **Expressiveness:** prompt-driven. Laughs ("Hahaha" inside quotes), sighs, breaths, pauses and emotion are written as stage directions in the prompt. Optional 10 s voice reference.
- **Hardware:** "~24 GB peak" VRAM on an H100.
- **MLX:** mlx-community/ResembleAI-Dramabox (8.52 GB). It defaults to the encoder mlx-community/gemma-3-12b-it-8bit (14.45 GB). https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/mlx_audio/tts/models/dramabox/README.md
- **Live: no** (more than 20 GB in total; diffusion; no streaming).

### Hume TADA (2026-01 to 03)
- **Models:** TADA-1B (Llama-3.2-1B, English) and TADA-3B-ml (Llama-3.2-3B, 10 languages). Llama 3.2 Community License. Paper arXiv 2602.23068. https://huggingface.co/HumeAI/tada-1b
- **Download:** tada-1b 3.92 GB, tada-3b-ml 8.87 GB (HF API).
- **MLX:** HumeAI/mlx-tada-1b 4.59 GB, mlx-tada-3b 9.53 GB, mlx-community/tada-tts 8.18 GB. The mlx-audio table calls these 2B and 4B params. https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/mlx_audio/tts/models/tada/README.md
- **Features:** cloning from reference + transcript. Continuous `speed_up_factor` (two-pass). No emotion or paralinguistic controls documented.
- **Live:** maybe (1B); not expressive by control.

### Others, one line each
- **KugelAudio-0-open:** 7B, MIT, 18.69 GB. Too big. https://huggingface.co/kugelaudio/kugelaudio-0-open
- **Confucius4-TTS (NetEase Youdao):** Apache-2.0, 3.06 GB, 14 languages, cloning without a transcript. No expressive controls documented in the card's opening section. mlx-community/Confucius4-TTS-mlx-int8 2.80 GB. https://huggingface.co/netease-youdao/Confucius4-TTS
- **LongCat-AudioDiT 1B (Meituan):** ZH/EN diffusion, MIT according to a sibling pass (unverified). mlx-community 4-bit 1.42 GB to bf16 5.68 GB.
- **rumik-oss-1:** 3B Indic, CC-BY-NC-4.0, description-conditioned delivery with inline vocalizations. MLX 4-bit 1.93 GB. https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/README.md
- **Reverb-TTS (Software Mansion):** 297M, CC-BY-NC-4.0. HF Open TTS #17 without cloning and #2 with cloning. nativ-community 4-bit 0.98 GB. https://huggingface.co/software-mansion/Reverb-TTS
- **Audio8-TTS-Realistic (Edge0, the "arktts" dir in mlx-audio):** 0.6B, Apache-2.0. Suspended on TTS Arena for vote manipulation (arena API above). nativ-community 4-bit 1.70 GB.
- **TontaubeV1:** 2.87B, custom licence. TTS Arena #38 (preliminary). Style tags. https://huggingface.co/TontaubeAI/TontaubeV1
- **tencent/AuK:** MIT, 1.5B, and it also needs Qwen2.5-Omni-3B. Pitch, volume and speed by discrete instruction templates. https://huggingface.co/tencent/AuK
- **LiquidAI LFM3-Audio-2B:** speech-to-speech omni model, LFM Open License. Not a controllable TTS. https://huggingface.co/LiquidAI/LFM3-Audio-2B
- **Irodori-TTS:** Japanese TTS with many mlx-community builds. Not researched. Publisher not read.
- **YatharthS/VelvetVoice:** CC-BY-4.0, Pocket-TTS based, text-prompted emotion. Claims 2–20× real time on CPU. https://huggingface.co/YatharthS/VelvetVoice
- **Kokoro:** no successor found. hexgrad lists only Kokoro-82M v1.0 and v1.1-zh. https://huggingface.co/hexgrad/Kokoro-82M
  - Kokoro is **#1 on the HF Open TTS Leaderboard** for English intelligibility (ER 0.64, UTMOS 4.51). It is #69 (1061) on AA and #28 (1476) on TTS Arena.
## mlx-audio load targets (exact HF repo names)

Sizes are repo totals from the HF API (`?blobs=true`), read 2026-12-01. Licence is the repo card's `license` field as declared ("None" means the field is absent; the upstream licence still applies). Most names come from an HF search of mlx-community (`https://huggingface.co/api/models?author=mlx-community&search=<name>`) and from the mlx-audio README and per-model READMEs. A repo listed here is not proof that mlx-audio 0.6.9 loads it. Loader compatibility is documented only for the repos that an mlx-audio README names, which are listed in the next paragraph.

Repos named in an mlx-audio README: mlx-community/ZONOS3-Mini, mlx-community/Zyphra-ZONOS2, mlx-community/chatterbox-multilingual-v3, mlx-community/chatterbox-fp16, mlx-community/ResembleAI-Dramabox, mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16, mlx-community/Breeze-TTS-2-mlx, mlx-community/Ming-3.0-tts-0.5B-bf16, mlx-community/Ming-3.0-tts-tiny-{bf16,8bit,4bit}, mlx-community/Ming-omni-tts-0.5B-bf16, bosonai/higgs-audio-v3-tts-4b, mlx-community/higgs-audio-v2-3B-mlx-{q8,q6}, maya-research/maya2-native, mlx-community/OmniVoice-bf16, mlx-community/VoxCPM2-{bf16,8bit,4bit}, mlx-community/Voxtral-4B-TTS-2603-mlx-bf16, mlx-community/Dia-1.6B-fp16, mlx-community/csm-1b, mlx-community/echo-tts-base, HumeAI/mlx-tada-1b, HumeAI/mlx-tada-3b, mlx-community/Spark-TTS-0.5B-bf16, mlx-community/MOSS-TTS-Nano-100M, mlx-community/Soprano-1.1-80M-bf16, mlx-community/Kokoro-82M-{bf16,8bit,6bit,4bit}, mlx-community/fish-audio-drama-3-4bit, mlx-community/fish-audio-s2-pro (fish_qwen3_omni README), rumik-ai/rumik-oss-1-mlx-{8bit,4bit}, nativ-community/Audio8-TTS-Realistic-0.6b-{bf16,4bit,8bit}, software-mansion/Reverb-TTS, kugelaudio/kugelaudio-0-open. Sources: https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/README.md and https://github.com/Blaizzy/mlx-audio/tree/main/mlx_audio/tts/models

| model (mlx-audio dir) | repo | GB | card licence | modified |
|---|---|---|---|---|
| ZONOS3-Mini (mlx-audio `zonos3`; steering not exposed) | mlx-community/ZONOS3-Mini | 1.41 | apache-2.0 | 2026-11-09 |
|  | mlx-community/ZONOS3-Mini-swift-ptq | 1.28 | apache-2.0 | 2026-11-12 |
| ZONOS2 (`zonos2`) | mlx-community/Zyphra-ZONOS2 | 15.36 | apache-2.0 | 2026-06-13 |
| Zonos v0.1 transformer (`zonos`) | mlx-community/Zonos-v0.1-transformer-bf16 | 3.60 | apache-2.0 | 2026-06-03 |
| Chatterbox original / Multilingual V3 (`chatterbox`) | mlx-community/Chatterbox-TTS-4bit | 1.02 | None | 2025-12-05 |
|  | mlx-community/Chatterbox-TTS-8bit | 1.28 | None | 2025-12-05 |
|  | mlx-community/Chatterbox-TTS-fp16 | 2.70 | None | 2025-12-05 |
|  | mlx-community/chatterbox-4bit | 0.61 | apache-2.0 | 2026-01-05 |
|  | mlx-community/chatterbox-5bit | 0.69 | apache-2.0 | 2026-01-05 |
|  | mlx-community/chatterbox-6bit | 0.77 | apache-2.0 | 2026-01-05 |
|  | mlx-community/chatterbox-8bit | 0.93 | apache-2.0 | 2026-01-05 |
|  | mlx-community/chatterbox-fp16 | 2.58 | apache-2.0 | 2026-01-05 |
|  | mlx-community/chatterbox-multilingual-v3 | 2.71 | mit | 2026-07-31 |
| Chatterbox Turbo (`chatterbox_turbo`) | mlx-community/Chatterbox-Turbo-TTS-4bit | 0.81 | None | 2025-12-22 |
|  | mlx-community/Chatterbox-Turbo-TTS-8bit | 0.97 | None | 2025-12-22 |
|  | mlx-community/Chatterbox-Turbo-TTS-fp16 | 1.25 | None | 2025-12-22 |
|  | mlx-community/chatterbox-turbo-4bit | 0.42 | apache-2.0 | 2025-12-17 |
|  | mlx-community/chatterbox-turbo-5bit | 0.49 | apache-2.0 | 2025-12-17 |
|  | mlx-community/chatterbox-turbo-6bit | 0.56 | apache-2.0 | 2025-12-17 |
|  | mlx-community/chatterbox-turbo-8bit | 0.71 | apache-2.0 | 2025-12-17 |
|  | mlx-community/chatterbox-turbo-fp16 | 2.99 | apache-2.0 | 2025-12-17 |
|  | mlx-community/chatterbox-turbo-mlx-q4 | 4.26 | mit | 2025-12-17 |
| Resemble Dramabox (`dramabox`; also needs mlx-community/gemma-3-12b-it-8bit, 14.45 GB) | appautomaton/dramabox-tts-3.3b-bf16-mlx | 8.52 | other | 2026-09-11 |
|  | mlx-community/ResembleAI-Dramabox | 8.52 | other | 2026-05-14 |
| Qwen3-TTS 1.7B VoiceDesign (`qwen3_tts`) | mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit | 2.31 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-5bit | 2.50 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-6bit | 2.70 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit | 3.08 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16 | 4.52 | apache-2.0 | 2026-01-25 |
| Qwen3-TTS 1.7B CustomVoice | mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-4bit | 2.31 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-5bit | 2.50 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-6bit | 2.70 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit | 3.08 | apache-2.0 | 2026-01-26 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16 | 4.52 | apache-2.0 | 2026-01-25 |
| Qwen3-TTS 1.7B Base | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit | 2.34 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-5bit | 2.53 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-6bit | 2.72 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit | 3.10 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16 | 4.54 | apache-2.0 | 2026-01-25 |
| Qwen3-TTS 0.6B CustomVoice | mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-4bit | 1.69 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-5bit | 1.76 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-6bit | 1.83 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit | 1.97 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16 | 2.50 | apache-2.0 | 2026-01-25 |
| Qwen3-TTS 0.6B Base | mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit | 1.71 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-Base-5bit | 1.78 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-Base-6bit | 1.85 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit | 1.99 | apache-2.0 | 2026-01-25 |
|  | mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16 | 2.52 | apache-2.0 | 2026-01-25 |
| Breeze TTS 2 (`breeze_tts`) | mlx-community/Breeze-TTS-2-mlx | 7.63 | other | 2026-08-26 |
|  | mlx-community/Breeze-TTS-2-mlx-4bit | 3.04 | other | 2026-08-26 |
|  | mlx-community/Breeze-TTS-2-mlx-8bit | 4.60 | other | 2026-08-26 |
| Ming-3.0-tts 0.5B (`dense`/Ming-3.0 TTS) and Tiny (`lingv3_tts`) | mlx-community/Ming-3.0-tts-0.5B-8bit | 1.62 | mit | 2026-10-22 |
|  | mlx-community/Ming-3.0-tts-0.5B-bf16 | 3.00 | mit | 2026-10-22 |
|  | mlx-community/Ming-3.0-tts-tiny-4bit | 6.66 | mit | 2026-10-19 |
|  | mlx-community/Ming-3.0-tts-tiny-8bit | 10.61 | mit | 2026-10-19 |
|  | mlx-community/Ming-3.0-tts-tiny-bf16 | 18.00 | mit | 2026-10-19 |
| Ming-omni-tts 0.5B (`bailingmm`) | mlx-community/Ming-omni-tts-0.5B-4bit | 0.88 | apache-2.0 | 2026-03-07 |
|  | mlx-community/Ming-omni-tts-0.5B-bf16 | 3.00 | apache-2.0 | 2026-11-29 |
| Higgs Audio v3 (`higgs_audio_v3`; mlx-audio loads bosonai/higgs-audio-v3-tts-4b bf16 9.32 GB; community quantized builds below, loader compatibility unverified) | Reza2kn/Higgs-Audio-v3-TTS-4bit-MLX | 2.06 | other | 2026-06-04 |
|  | aufklarer/Higgs-TTS-3-4B-MLX-bf16 | 9.32 | other | 2026-07-10 |
|  | whitelabel/mlx-q6-higgs-tts-3-4b | 3.73 | other | 2026-07-24 |
| Higgs Audio v2 (`higgs_audio`) | mlx-community/higgs-audio-v2-3B-mlx-q6 | 4.77 | apache-2.0 | 2026-04-18 |
|  | mlx-community/higgs-audio-v2-3B-mlx-q8 | 6.20 | apache-2.0 | 2026-04-18 |
|  | mlx-community/higgs-audio-v2-tokenizer | 0.81 | None | 2026-04-18 |
| IndexTTS-2 / 2.5 (`indextts`; whether 0.6.9 loads v2 is unverified) | mlx-community/IndexTTS-2-MLX | 4.33 | other | 2026-08-31 |
|  | mlx-community/IndexTTS-2-fp16 | 4.69 | other | 2026-07-09 |
|  | mlx-community/IndexTTS-2.5-fp16 | 4.48 | other | 2026-09-02 |
|  | mlx-community/index-tts2-mlx | 8.08 | None | 2026-07-05 |
| Fish Audio S2 Pro (`fish_qwen3_omni`) | mlx-community/fish-audio-s2-pro-8bit | 6.73 | other | 2026-03-20 |
|  | mlx-community/fish-audio-s2-pro-bf16 | 11.01 | other | 2026-03-20 |
|  | mlx-community/fishaudio-s2-pro-8bit-mlx | 6.74 | other | 2026-04-11 |
| Fish Audio Drama 3 (`fish_drama3`) | mlx-community/fish-audio-drama-3-3bit | 19.75 | other | 2026-10-14 |
|  | mlx-community/fish-audio-drama-3-4bit | 23.78 | other | 2026-10-31 |
|  | mlx-community/fish-audio-drama-3-8bit | 42.18 | other | 2026-10-15 |
|  | mlx-community/fish-audio-drama-3-bf16 | 72.38 | other | 2026-11-01 |
| Maya2 Native (`maya2`; mlx-audio loads maya-research/maya2-native, 5.06 GB; community builds below) | aruntemme/maya2-native-mlx | 0.00 | apache-2.0 | 2026-10-27 |
|  | aruntemme/maya2-native-mlx-8bit | 3.33 | apache-2.0 | 2026-10-28 |
|  | aruntemme/maya2-native-mlx-bf16 | 5.02 | apache-2.0 | 2026-10-28 |
| Maya1 | mlx-community/maya1-4bit | 8.52 | apache-2.0 | 2025-12-24 |
| OmniVoice (`omnivoice`) | mlx-community/OmniVoice | 3.27 | apache-2.0 | 2026-05-30 |
|  | mlx-community/OmniVoice-4bit | 1.14 | apache-2.0 | 2026-05-30 |
|  | mlx-community/OmniVoice-8bit | 1.45 | apache-2.0 | 2026-05-30 |
|  | mlx-community/OmniVoice-bf16 | 1.64 | None | 2026-06-28 |
|  | mlx-community/OmniVoice-bfloat16 | 2.04 | apache-2.0 | 2026-05-30 |
|  | mlx-community/OmniVoice-fp32 | 3.27 | apache-2.0 | 2026-05-30 |
| VoxCPM2 (`voxcpm2`) | mlx-community/VoxCPM2-4bit | 2.30 | apache-2.0 | 2026-04-08 |
|  | mlx-community/VoxCPM2-8bit | 3.23 | apache-2.0 | 2026-04-08 |
|  | mlx-community/VoxCPM2-bf16 | 4.96 | apache-2.0 | 2026-04-08 |
| VoxCPM1.5 (`voxcpm`) | mlx-community/VoxCPM1.5 | 1.95 | apache-2.0 | 2025-12-10 |
|  | mlx-community/VoxCPM1.5-4bit | 0.63 | apache-2.0 | 2025-12-16 |
|  | mlx-community/VoxCPM1.5-5bit | 0.73 | apache-2.0 | 2025-12-16 |
|  | mlx-community/VoxCPM1.5-6bit | 0.83 | apache-2.0 | 2025-12-16 |
|  | mlx-community/VoxCPM1.5-8bit | 1.03 | apache-2.0 | 2025-12-16 |
|  | mlx-community/VoxCPM1.5-fp16 | 1.95 | apache-2.0 | 2025-12-16 |
| Voxtral TTS (`voxtral_tts`) | mlx-community/Voxtral-4B-TTS-2603-mlx-4bit | 2.54 | cc-by-nc-4.0 | 2026-03-27 |
|  | mlx-community/Voxtral-4B-TTS-2603-mlx-6bit | 3.50 | cc-by-nc-4.0 | 2026-03-27 |
|  | mlx-community/Voxtral-4B-TTS-2603-mlx-bf16 | 8.04 | cc-by-nc-4.0 | 2026-03-27 |
| VibeVoice Realtime 0.5B (`vibevoice`) | mlx-community/VibeVoice-Realtime-0.5B-4bit | 0.73 | mit | 2025-12-15 |
|  | mlx-community/VibeVoice-Realtime-0.5B-5bit | 0.85 | mit | 2025-12-15 |
|  | mlx-community/VibeVoice-Realtime-0.5B-6bit | 0.98 | mit | 2025-12-15 |
|  | mlx-community/VibeVoice-Realtime-0.5B-8bit | 1.22 | mit | 2025-12-15 |
|  | mlx-community/VibeVoice-Realtime-0.5B-fp16 | 2.14 | mit | 2025-12-15 |
| Dia / Dia2 (`dia`) | mlx-community/Dia-1.6B | 6.44 | apache-2.0 | 2025-04-23 |
|  | mlx-community/Dia-1.6B-3bit | 3.22 | apache-2.0 | 2025-04-24 |
|  | mlx-community/Dia-1.6B-4bit | 3.22 | apache-2.0 | 2025-04-24 |
|  | mlx-community/Dia-1.6B-6bit | 3.22 | apache-2.0 | 2025-04-24 |
|  | mlx-community/Dia-1.6B-fp16 | 3.22 | apache-2.0 | 2025-04-27 |
|  | mlx-community/Dia2-2B-bf16 | 4.23 | apache-2.0 | 2026-10-07 |
| Sesame CSM-1B (`sesame`) | mlx-community/csm-1b | 6.22 | apache-2.0 | 2025-03-22 |
|  | mlx-community/csm-1b-8bit | 1.71 | apache-2.0 | 2025-05-06 |
|  | mlx-community/csm-1b-fp16 | 3.11 | apache-2.0 | 2025-04-06 |
| Orpheus 3B ft (Llama; mlx-audio support unverified) | mlx-community/orpheus-3b-0.1-ft-4bit | 1.89 | apache-2.0 | 2025-03-21 |
|  | mlx-community/orpheus-3b-0.1-ft-6bit | 2.71 | apache-2.0 | 2025-03-21 |
|  | mlx-community/orpheus-3b-0.1-ft-8bit | 3.54 | apache-2.0 | 2025-03-21 |
|  | mlx-community/orpheus-3b-0.1-ft-bf16 | 6.63 | apache-2.0 | 2025-03-21 |
| Echo-TTS (`echo_tts`) | mlx-community/echo-tts-base | 5.60 | cc-by-nc-sa-4.0 | 2026-02-27 |
| Hume TADA (`tada`) | HumeAI/mlx-tada-1b | 4.59 | llama3.2 | 2026-03-24 |
|  | HumeAI/mlx-tada-3b | 9.53 | llama3.2 | 2026-03-24 |
|  | mlx-community/tada-tts | 8.18 | llama3.2 | 2026-04-05 |
| Spark-TTS (`spark`) | mlx-community/Spark-TTS-0.5B-4-6bit | 2.21 | cc-by-nc-sa-4.0 | 2025-05-08 |
|  | mlx-community/Spark-TTS-0.5B-6bit | 2.32 | cc-by-nc-sa-4.0 | 2025-05-08 |
|  | mlx-community/Spark-TTS-0.5B-8bit | 2.45 | cc-by-nc-sa-4.0 | 2025-05-08 |
|  | mlx-community/Spark-TTS-0.5B-bf16 | 2.92 | cc-by-nc-sa-4.0 | 2025-05-10 |
| MOSS-TTS family (`moss_tts`) | mlx-community/MOSS-TTS-8B-8bit | 10.48 | apache-2.0 | 2026-03-24 |
|  | mlx-community/MOSS-TTS-Local-Transformer-MLX-8bit | 3.27 | apache-2.0 | 2026-04-11 |
|  | mlx-community/MOSS-TTS-Local-Transformer-v1.5-4bit | 2.62 | apache-2.0 | 2026-09-02 |
|  | mlx-community/MOSS-TTS-Local-Transformer-v1.5-8bit | 4.88 | apache-2.0 | 2026-09-02 |
|  | mlx-community/MOSS-TTS-Local-Transformer-v1.5-bf16 | 9.12 | apache-2.0 | 2026-09-02 |
|  | mlx-community/MOSS-TTS-Nano-100M | 0.29 | apache-2.0 | 2026-04-24 |
|  | mlx-community/MOSS-TTSD-v1.0-MLX-8bit | 8.89 | apache-2.0 | 2026-03-31 |
| Pocket TTS (`pocket_tts`) | mlx-community/pocket-tts | 0.24 | cc-by-4.0 | 2026-02-06 |
|  | mlx-community/pocket-tts-4bit | 0.09 | cc-by-4.0 | 2026-01-20 |
|  | mlx-community/pocket-tts-6bit | 0.11 | cc-by-4.0 | 2026-01-20 |
|  | mlx-community/pocket-tts-8bit | 0.14 | cc-by-4.0 | 2026-01-20 |
| Reverb-TTS (`reverb`) | nativ-community/Reverb-TTS-4bit | 0.98 | cc-by-nc-4.0 | 2026-11-19 |
|  | nativ-community/Reverb-TTS-8bit | 1.12 | cc-by-nc-4.0 | 2026-11-19 |
| rumik-oss-1 (`rumik_oss`) | rumik-ai/rumik-oss-1-mlx-4bit | 1.93 | cc-by-nc-4.0 | 2026-09-09 |
|  | rumik-ai/rumik-oss-1-mlx-8bit | 3.62 | cc-by-nc-4.0 | 2026-09-09 |
| LongCat-AudioDiT 1B (`longcat_audiodit`) | mlx-community/LongCat-AudioDiT-1B-4bit | 1.42 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-5bit | 1.58 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-6bit | 1.73 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-8bit | 2.05 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-bf16 | 5.68 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-mxfp4 | 1.30 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-mxfp8 | 1.93 | None | 2026-03-31 |
|  | mlx-community/LongCat-AudioDiT-1B-nvfp4 | 1.34 | None | 2026-03-31 |
| Confucius4 (`confucius4`) | mlx-community/Confucius4-R2T2-8bit | 2.48 | other | 2026-09-22 |
|  | mlx-community/Confucius4-R2T2-bf16 | 4.09 | other | 2026-09-22 |
|  | mlx-community/Confucius4-TTS-mlx-int8 | 2.80 | apache-2.0 | 2026-06-20 |
| Soprano (`soprano`) | mlx-community/Soprano-1.1-80M-5bit | 0.08 | None | 2026-02-04 |
|  | mlx-community/Soprano-1.1-80M-6bit | 0.10 | None | 2026-02-04 |
|  | mlx-community/Soprano-1.1-80M-8bit | 0.12 | None | 2026-02-04 |
|  | mlx-community/Soprano-1.1-80M-bf16 | 0.28 | None | 2026-02-04 |
| Kokoro (`kokoro`, current voice) | mlx-community/Kokoro-82M-4bit | 0.67 | apache-2.0 | 2026-01-05 |
|  | mlx-community/Kokoro-82M-6bit | 0.35 | apache-2.0 | 2026-01-05 |
|  | mlx-community/Kokoro-82M-8bit | 0.35 | apache-2.0 | 2026-01-05 |
|  | mlx-community/Kokoro-82M-bf16 | 0.39 | apache-2.0 | 2025-12-02 |
## Final table

Abbreviations:
- AA = Artificial Analysis rank (Elo).
- Arena = TTS Arena V2 rank (Elo).
- OTL = HF Open TTS Leaderboard English rank, without cloning / with cloning.
- "live" = whole process about 5 GB and at least real time on an M1 Pro 16 GB. Every "yes" is a desk judgement, not a measurement.

Sources are in the per-model sections above.

| model | params | download GB | licence (code / weights) | Apple-silicon path | streaming | laughter / sigh / breath / hesitation | control type | leaderboard standing | live on M1 Pro? |
|---|---|---|---|---|---|---|---|---|---|
| ZONOS3-Mini | 0.8B total / ~0.1B active | 1.41 (MLX); 30.9 repo | not stated / Apache-2.0 | mlx-audio, ggml+Metal, audio.cpp, WebGPU | yes; <150 ms on M3 Air (vendor) | none; whisper steer only | **continuous** steering (emotion, arousal, pace, projection, liveliness, whisper; per word) + bucketed rate/loudness + reference audio | OTL #23 / #12; streaming #1 | yes (steering not in MLX port) |
| Zonos v0.1 transformer / hybrid | 1.62B / 1.65B | 3.25 / 3.30 | Apache / Apache | MLX bf16 3.6 GB, MPS, GGUF | no | none | **continuous** 8-dim emotion, pitch_std, speaking_rate, fmax + reference audio | AA #89 (1000, anchor) | maybe: 2× RT on a 4090; one slow M1 report |
| ZONOS2 | 8B / 0.9B active | 15.3 | Apache / Apache | MLX 15.36 GB, audio.cpp | yes | not documented | discrete speed, modes | none | no: 15 GB |
| Chatterbox 500M / Multilingual V3 | 0.5B | ≈3.2 (MLX 4-bit 0.61) | MIT / MIT | MPS, mlx-audio, audio.cpp | no (Flash only) | none | **continuous** exaggeration + cfg_weight + reference audio | AA #87 (1023); Arena #25 (1489); OTL #25 | maybe/yes; retired Aug 2026 |
| Chatterbox Turbo / Nano / Flash | 350M / 110M / ~0.5B | ≈3.0 / 1.9 / 3.2 (Turbo MLX 4-bit 0.42) | MIT / MIT | mlx-audio (Turbo), ONNX (Turbo), Flash MLX RTF 0.67–0.78 on M4 | Flash yes (TTFP 103–118 ms) | laugh, chuckle, cough tags (Turbo/Nano) | tags + reference audio | not listed separately | maybe/yes; retired |
| Qwen3-TTS 0.6B Base / CustomVoice | 0.91B | ≈2.5 (MLX 4-bit 1.69) | Apache / Apache | mlx-audio, audio.cpp, qwen3-tts.cpp | yes; 97 ms first packet (GPU) | not documented | presets + reference audio (instruction for 1.7B only) | OTL quality table: not listed; OTL streaming (photon, A100) TTFA p50 45.2 ms | yes |
| Qwen3-TTS 1.7B VoiceDesign / CustomVoice / Base | 1.92B | ≈4.5 (MLX 4-bit 2.31, 6-bit 2.70) | Apache / Apache | mlx-audio (6-bit 1.67×, 3.88 GB, chip unnamed), audio.cpp | yes; 101 ms (GPU), 22 ms audio.cpp A100 | not documented | natural-language instruction; text voice design; presets; reference audio | OTL #13 (CustomVoice) / #5 (Base); AA lists only the API "Qwen3 TTS" #96 | maybe/yes |
| Fish Audio S2 Pro | 5B | ≈11 (MLX 8-bit 6.73) | per repo / Fish Audio Research License (NC) | MLX, audio.cpp; ~1× RT on M5 Max bf16 | yes; ~100 ms H200 | laugh, sigh, inhale, chuckle via free-form tags | free-form inline tags + reference audio | AA #48 (1105); removed from OTL 26-11-2026 | no: size |
| OpenAudio S1-mini | 0.5B | not read | CC-BY-NC-SA-4.0, gated | none listed | not read | laughing, sighing, sobbing, hesitating markers | discrete markers + reference audio | AA #77 (1044) | maybe: no Apple data |
| Fish Audio Drama 3 | 35B / 3B active | 41.5 (MLX 3-bit 19.75) | Fish Community License (NC; commercial under $500k; no hosting) | MLX, audio.cpp | yes; 88.9 ms H200 | sighs, laughs tags | tags + reference audio | **AA #8 (1280), top open**; OTL #40 | no: size |
| Breeze TTS 2 | 3B (OTL 3.47B) | 7.68 (MLX 4-bit 3.04; pruned community 2.1) | Apache / BreezeBlue Research and Non-Commercial | mlx-audio; pruned 4-bit 1.12–1.21× on **M2 16 GB**; audio.cpp | yes; <40 ms H100; 178 ms M5 Pro 8-bit | (laugh), (sigh), (cough), (clears throat) | tags + NL instruction + voice design + reference audio | **AA #15 (1231), #3 open**; OTL #30 / #14 | maybe: only the pruned 4-bit is RT on 16 GB |
| VibeVoice Realtime-0.5B | ~1B (metadata) | 2.04 (MLX 4-bit 0.73) | MIT / MIT | mlx-audio, CoreML (community) | yes; ~300 ms | none controllable | presets only | OTL #28 | maybe |
| VibeVoice 1.5B / 7B | ~3B / 7B | 5.41 / withdrawn | MIT / MIT; TTS code removed 2025-09-05; 7B disabled | audio.cpp | no | none | reference audio | AA #91 (955); OTL #47 | no |
| IndexTTS2 / IndexTTS-2.5 | ~0.8B GPT (1.67B total, OTL) | 5.90 / 5.49 + aux | bilibili licence / bilibili licence (anti-model-improvement clause) | community MLX (RTF 1.06–1.6 on M3 Max), mlx-community fp16 | no (segment only) | none documented | **continuous** 8-dim emo_vector, emo_alpha, duration_factor + emotion reference audio + text | OTL #37 / #16 | no: slower than RT on M3 Max |
| Dia 1.6B | 1.6B | 6.44 (MLX 3.22) | Apache / Apache | mlx-audio | no | laughs, sighs, gasps, inhales/exhales tags | tags + audio prompt | none | no: no streaming |
| Dia2 1B / 2B | 1B / 2B | 4.31 / 7.68 | Apache / Apache | community MLX (2B 1.8× on M5 Max) | partial | not documented | speaker prefix audio | none | maybe (1B); dormant |
| Orpheus 3B | 3B | 15.1 fp32 (MLX 4-bit 1.89) | Apache / Apache (gated) | MLX, GGUF | yes; ~200 ms (GPU) | laugh, chuckle, sigh, gasp, yawn, groan | tags; 8 presets | none | maybe; unmaintained |
| Maya1 | 3.3B | 6.60 | Apache / Apache | MLX 4-bit, GGUF | yes (GPU) | laugh, giggle, sigh, exhale, gasp, cry, whisper | NL voice description + tags | AA #74 (1050); Arena #36 | maybe |
| Maya2 Native | 2.5B | 5.06 (community MLX 8-bit 3.33) | Apache / Apache | mlx-audio | yes; 14 ms H100 | [laughs] [sighs] "best effort" | presets + cloning + tags | OTL #33 / #18; streaming #2 | maybe: Indic focus |
| Sesame CSM-1B | ~1B | 6.22 (MLX 8-bit 1.71) | Apache / Apache (gated + gated Llama) | mlx-audio, MPS | not documented | none | conversational context only | none | maybe; weak control |
| Kyutai TTS 1.6B | 1.8B | 4.07 | MIT/Apache / CC-BY-4.0 | moshi-mlx (q8/q4) | yes; 150 ms H100 | none | precomputed voice embeddings | none | maybe |
| Kyutai Pocket TTS | 0.1B | 0.07–1.30 per variant | MIT / CC-BY-4.0 (cloning repo gated) | CPU (~6× RT on M4 Air), MLX, CoreML, ONNX | yes; ~200 ms | none | presets + cloning | OTL #4 / #7 | yes; not expressive |
| Phonon 31M (Gradium) | 31M | 0.22 | Apache / Apache (40M: NC, gated) | CoreML, MLX, audio.cpp | yes | none | presets | AA #46 (1108); OTL #11 / #1 | yes; not expressive |
| Higgs TTS 2 (Audio v2) | 3.6B + 2.2B | 11.58 (MLX q6 4.77) | Apache / Boson community (Llama-3-based) | mlx-audio (q6 RTF 0.33 on M5 Max) | delay pattern | none documented | NL scene description + reference audio | none | maybe/no |
| Higgs TTS 3 (Audio v3) | ~4B (4.65B OTL) | 9.32 (community q6 3.73) | not read / Boson Research and Non-Commercial | mlx-audio (bf16), community q6/4-bit | yes; sub-second (H100) | laughter, sigh, cough, crying, humming; pause tags | discrete inline tokens (21 emotions, 3-step prosody) + reference audio | AA #81 (1034); OTL #45 / #8; top vendor EmergentTTS (68.57% paraling.) | maybe: needs q6; speed unknown |
| CosyVoice2-0.5B | 0.5B | 4.86 (~3.5–4 needed) | Apache / Apache | no official; MPS PR open | yes; "150 ms" | [laughter] [breath] [sigh] tokens | tags + instruction; **continuous** speed only | Arena #40 (1380) | maybe |
| Fun-CosyVoice3-0.5B-2512 | 0.5B | 9.75 (~5.4 needed) | Apache / Apache | community MLX 4/8-bit, Rust/Metal | yes, but OTL A100 TTFA 2.6 s | [breath] (others unverified for v3) | instruction + tags; continuous speed | OTL #14 / #9 | maybe |
| Step-Audio-EditX | 3B (HF 4B) | 8.31 | Apache / unstated | none (CUDA) | no | sigh, inhale, laugh, breath, uhm tags | discrete labels + iterative edits | AA #49 (1101) | no |
| VoxCPM2 | 2B | 4.96 (MLX 4-bit 2.30) | Apache / Apache | MPS, mlx-audio, llama.cpp (RTF 1.76 on M4 Pro) | yes | none documented | instruction voice design + reference audio | OTL #44 / #17 | maybe (unlikely): slower than RT on M4 Pro |
| VoxCPM1.5 | 0.6–0.8B | 1.95 (MLX 4-bit 0.63) | Apache / Apache | MPS, mlx-audio, CoreML beta | yes | none | reference audio | none | maybe |
| Spark-TTS-0.5B | 0.5B | 3.95 (MLX 2.21–2.92) | Apache / CC-BY-NC-SA | mlx-audio | no | none | 5-level discrete pitch and speed | Arena #44 (1255) | maybe; stale, NC |
| MOSS-TTSD v1.0 / MOSS-TTS 8B | 8B | 16.7 / 17.0 | Apache / Apache | MLX 8-bit 8.9–10.5 | yes (TTSD) | none | reference audio; pause tokens | OTL #43 / #10 (MOSS-TTS) | no |
| MOSS-TTS-Nano | 0.1B | 0.24 | Apache metadata / "not yet licensed" | mlx-audio | yes | none | reference audio | none | yes; licence unclear |
| NeuTTS Air / Nano / 2E | 552M / 229M / 236M | 3.04 / 0.96 / 0.50 | Apache / Apache (Air); NeuTTS Open License (Nano, 2E); all gated | llama.cpp Metal/CPU | yes (GGUF) | none | 2E: 7 discrete emotions | Nano removed from OTL 26-11 | yes; low expressiveness |
| Kani-TTS 370M / Kani-TTS-2 | 370M / 400M | 1.49 / 0.74 | Apache / other, lfm1.0 | v1 official MLX | v2 via server | none | v2 continuous speaker embedding | none | maybe |
| Soprano-1.1-80M | 80M | 0.28 | Apache / Apache | MPS, mlx-audio | yes | none | single voice | none | yes; not expressive |
| Supertonic 3 | ~99M | 0.41 | MIT / OpenRAIL-M | ONNX CPU (v1 RTF ~0.013 on M4 Pro) | not documented | `<laugh>` `<breath>` `<sigh>` | discrete tags; preset styles | OTL #16 | yes; repo archived |
| Echo-TTS base | 2.4–2.8B | 5.60 | MIT / CC-BY-NC-SA (outputs too) | mlx-community 5.60 GB; CUDA upstream | no | "(laughs)" in text | reference audio | OTL #15 / #13 | no |
| Ming-3.0-tts-0.5B | 0.5B (OTL 1.48B) | 3.00 (MLX 8-bit 1.62) | MIT / MIT | mlx-audio, audio.cpp | yes, but A100 RTFx 0.66 | [Laughter] [Sigh] [Breathing] [Uhm] + 10 more | tags + 7 discrete emotions + 3-level speed/pitch/volume + instruction + design + reference | **AA #27 (1179), #4 open; OTL #3** / #21 | maybe: GPU speed suggests below RT |
| Vui Nano (Fluxions) | 305M / 219M active | 0.61 | Apache / Apache | C CPU engine; MLX WIP; 1.5–2.7× RT int8 on M4 | yes | [laugh] [sigh] [breath] [hesitate] + 17 more | tags + dialogue-audio context + reference audio | Arena #41 (1386, preliminary) | maybe/yes |
| OmniVoice | 0.6B (OTL 0.81B) | 3.27 (MLX 4-bit 1.14) | Apache / CC-BY-NC | mlx-audio, audio.cpp | not documented | [laughter], [sigh] (mlx-audio) | tags + attribute design + reference audio | OTL #20 / #4 | maybe/yes |
| Voxtral-4B-TTS-2603 | ~4B | 8.02 (MLX 4-bit 2.54) | not stated / CC-BY-NC-4.0 | mlx-audio, audio.cpp | yes; 70 ms H200 | none | presets + reference audio | AA #51 (1094); OTL #38 | maybe at 4-bit; little control |
| Resemble Dramabox | 3.3B DiT + Gemma 3 12B | 8.55 + 14.45 encoder | LTX-2 Community License | mlx-audio | no | laughs, sighs, breaths as prompt prose | NL prompt + reference audio | none | no: >20 GB |
| Hume TADA 1B / 3B-ml | 1B (2B per mlx-audio) / 3B | 3.92 / 8.87 | Llama 3.2 Community | mlx-audio (HumeAI/mlx-tada-1b 4.59 GB) | not documented | none documented | **continuous** speed_up_factor + reference audio | none | maybe (1B); no affect control |
| Kokoro-82M v1.0 (current) | 82M | MLX bf16 0.39 (upstream not read) | Apache / Apache | mlx-audio | not read | none | presets | AA #69 (1061); Arena #28 (1476); **OTL #1** | yes (in use) |

## Shortlist for live measurement on the M1 Pro

Ranked for this project's goal: human, expressive, driven by the engine, live on 16 GB. Each item states what the measurement must confirm.

1. **ZONOS3-Mini** (Apache-2.0, ~100M active, MLX 1.41 GB).
   - It is the only small 2026 model with continuous, signed, per-word affect steering: emotion, arousal, pace, liveliness, projection, whisper. That maps directly onto an internal-state vector.
   - Measure: RTF and TTFA on the official ggml/Metal or PyTorch-MPS path, since mlx-audio does not expose steering; whether steering changes prosody audibly without artefacts.
   - Known gap: no laughter, sigh or breath.
2. **Chatterbox Multilingual V3 / original, plus Turbo** (MIT, MLX 0.4–1.3 GB).
   - The continuous `exaggeration` scalar on the 500M models; laugh/chuckle tags on Turbo.
   - Measure: MLX RTF on the M1 Pro; whether exaggeration and tags can be combined. They are on different checkpoints.
   - Caveat: retired research since August 2026.
3. **Qwen3-TTS 1.7B VoiceDesign or CustomVoice** (Apache-2.0, MLX 4–6 bit 2.3–2.7 GB).
   - The strongest intelligibility and cloning of the live-sized models, and natural-language emotion instruction.
   - Measure: RTF at 4-bit and 6-bit (mlx-audio reports 1.67× at 6-bit on an unnamed Mac); whether instructions such as "laughing", "sighing" or "hesitant" yield non-verbal sounds. They are undocumented.
4. **Breeze TTS 2, 4-bit** (weights non-commercial; mlx-community 3.04 GB, or the pruned Vireo build at 2.1 GB).
   - The best-ranked open model on AA that could fit, with (laugh)/(sigh) tags and voice direction.
   - Measure: whether 4-bit holds real time on the M1 Pro (a pruned build reaches 1.12–1.21× on an M2 16 GB), and tag quality at 4-bit.
5. **Vui Nano** (Apache-2.0, 0.6 GB).
   - It has the richest paralinguistic tag set at this size: breath, laugh, hesitate, sigh, overlap.
   - Measure: RTF on the M1 Pro (1.5–2.7× on an M4 int8), and whether its SQ/WPS knobs are continuous.
6. **Higgs TTS 3, q6** (weights non-commercial; whitelabel/mlx-q6-higgs-tts-3-4b 3.73 GB).
   - It has the highest published paralinguistic score among open models in its own vendor table, with 21 emotion tokens plus laughter and sigh tokens. All discrete.
   - Measure: whether mlx-audio loads the q6 build, and RTF. Expect it to be at or below real time.

Next in line:
- Ming-3.0-tts-0.5B: the best tag set (Breathing/Sigh/Laughter/Uhm), MIT, AA #4 open, but GPU streaming RTFx is 0.66.
- Zonos v0.1: continuous 8-dim emotion, but slow.
- IndexTTS-2.5: continuous 8-dim emotion, but about 1× real time even on an M3 Max.
- Kyutai Pocket TTS / Phonon 31M: speed baselines only.
