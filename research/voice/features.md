# Expressive features of the candidates, from their published documentation

Operator decision of 2026-12-01: laughter, sighs, breaths, hesitations and emotion or style control are judged from each model's published spec and documentation, not by automatic tagging. This file lists them per candidate. The audio was not analysed for any of these features. The listening samples (research/voice/samples/) are for the operator's own choice.

Each row was read from the primary source linked in it on 2026-12-01. A dash means the source documents no such feature.

**Control types:**
- **continuous:** a numeric value the engine could set from its state every utterance or every word;
- **tags:** discrete tokens written into the text;
- **levels:** a fixed small set of values;
- **instruction:** free natural-language text.

| candidate | laughter | sigh | breath | hesitation / filler | emotion or style control | continuous controls | source |
|---|---|---|---|---|---|---|---|
| Kokoro-82M af_bella (live) | – | – | – | – | none: a fixed voice per preset | `speed` | [model card](https://huggingface.co/hexgrad/Kokoro-82M) |
| Chatterbox 500M | – | – | – | – | `exaggeration`, `cfg_weight`; "higher exaggeration tends to speed up speech" | `exaggeration`, `cfg_weight` | [README](https://github.com/resemble-ai/chatterbox), "Tips"; retired research since August 2026 (same README) |
| Chatterbox Turbo 350M | `[laugh]`, `[chuckle]` (tags) | – | – | – | tags only, "`[cough]`, `[laugh]`, `[chuckle]`, and more" | none | [README](https://github.com/resemble-ai/chatterbox), Turbo section |
| Qwen3-TTS 1.7B VoiceDesign / CustomVoice | – | – | – | – | instruction: "timbre, emotion, and prosody" from a natural-language `instruct`; VoiceDesign also designs the voice from text | none | [README](https://github.com/QwenLM/Qwen3-TTS), "Released Models" and "Voice Design" |
| Breeze TTS 2 | `(laugh)` (tag) | `(sigh)` (tag) | – | – | instruction ("voice direction": tone, emotion, pace, delivery), with CFG 4 recommended; also `(cough)`, `(clears throat)` | none | [model card](https://huggingface.co/BreezeBlue/Breeze-TTS-2), "Vocal Events" and "Voice Direction" |
| Ming-3.0-tts-0.5B | `[Laughter]` (tag) | `[Sigh]` (tag) | `[Breathing]` (tag) | `[Uhm]` (tag) | 14 tags; levels: emotion (7 values), speed, pitch and volume (3 levels each); instruction and voice design | none | [model card](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B), feature list; tag spellings from the [mlx-audio port README](https://github.com/Blaizzy/mlx-audio/tree/main/mlx_audio/tts/models/dense) |
| ZONOS3-Mini | – | – | – | – | steering directions ("emotion axes, speaking styles, accents, voice qualities, pitch"), whole utterance or over character spans; whisper | **yes:** every steering direction is a signed dose, e.g. `mood.valence`, `mood.arousal`; also bucketed loudness, fmax, speaking rate | [guide, "Steering controls"](https://github.com/Zyphra/ZONOS3-Mini/blob/main/docs/guide.md#steering-controls) and [API](https://github.com/Zyphra/ZONOS3-Mini/blob/main/docs/api.md) |
| OmniVoice | `[laughter]` (tag) | `[sigh]` (tag) | – | `[confirmation-en]`, `[question-*]`, `[surprise-*]`, `[dissatisfaction-hnn]` (tags) | voice-design attributes (gender, age, pitch, accent, whisper) | none | [README](https://github.com/k2-fsa/OmniVoice), "Non-Verbal & Pronunciation Control" |
| Vui Nano 1.1 | `[laugh]` (tag; "works best mid-sentence") | `[sigh]` (tag) | `[breath]` (tag) | `[hesitate]` (tag; "pair with um/uh") | tags; also `[gasp]`, `[cough]`; 21 paralinguistic tokens in training; conditions on the dialogue's own audio | none documented as an affect control | [prompting guide](https://github.com/fluxions-ai/vui/blob/main/docs/prompting.md) and [model card](https://huggingface.co/fluxions/vui) |
| Dia 1.6B | `(laughs)`, `(chuckle)` (tags) | `(sighs)` (tag) | `(inhales)`, `(exhales)` (tags) | – (`(mumbles)` is listed, not a filled pause) | tags only: also `(gasps)`, `(coughs)`, `(clears throat)`, `(groans)` and others; "use sparingly", "may cause weird artifacts" | none | [README](https://github.com/nari-labs/dia), "Features" and "Generation Guidelines" |
| Orpheus 3B 0.1 ft | `<laugh>`, `<chuckle>` (tags) | `<sigh>` (tag) | – (`<gasp>` is listed, not a breath) | – | tags only: also `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`; 8 preset voices | none | [README](https://github.com/canopyai/Orpheus-TTS), "Prompting" |
| Maya1 | `<laugh>`, `<laugh_harder>`, `<giggle>`, `<chuckle>` (tags) | `<sigh>` (tag) | `<exhale>` (tag) | – | 20 tokenizer tags, some delivery labels; voice designed from a description | none | [model card](https://huggingface.co/maya-research/maya1), "Expressive range and tokenizer inventory" |
| Higgs TTS 3 | `<\|sfx:laughter\|>` + onomatopoeia | `<\|sfx:sigh\|>` + onomatopoeia | – | `<\|prosody:pause\|>`, `<\|prosody:long_pause\|>` | 21 emotion tokens (e.g. affection, amusement, helplessness); levels: speed, pitch, expressiveness; styles: whispering, shouting, singing; also cough, crying, humming, sniff, sneeze | none | [model card](https://huggingface.co/bosonai/higgs-tts-3-4b), "Inline controls" |

## Reading

- **Only ZONOS3-Mini has continuous controls the engine could set from its state.** Its steering doses (`mood.valence`, `mood.arousal` and the other directions) are signed numbers, and they can apply to a character span of the text. Its documentation lists no laughter, sigh or breath.
- **Laughter, sighs and breaths appear only as discrete tags,** in Chatterbox Turbo, Breeze TTS 2, Ming-3.0, Vui Nano, Dia, OmniVoice and Higgs TTS 3. An engine would have to choose the tag and where it goes. That choice is the "tags chosen with hand-written rules" the brief wants to avoid, unless a learned map produces it.
- **Ming-3.0 and Vui Nano document all four non-speech sounds:** laughter, sigh, breath and a hesitation (`[Uhm]` in Ming, `[hesitate]` in Vui). Ming's emotion, speed, pitch and volume are levels, not continuous values. Vui instead conditions on the audio of the conversation so far.
- **The live voice keeps a continuous path of its own.** Kokoro's only documented control is `speed`. The engine already re-renders its pitch, range, loudness and rate through WORLD (engine/output/prosody.py), and makes laughter with its own parametric synthesizer (engine/output/laugh.py).

Other models from the survey (research/voice/survey.md, final table) were not measured. That table gives their documented controls and the reason each was left out.
