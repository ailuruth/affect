# Luo et al. 2025: "OmniResponse: Online Multimodal Conversational Response Generation in Dyadic Interactions"
Citation: Cheng Luo, Jianghui Wang, Bing Li, Siyang Song, Bernard Ghanem. "OmniResponse: Online Multimodal Conversational Response Generation in Dyadic Interactions." arXiv:2505.21724v2, 27 May 2025 (v2 28 Oct 2025). Link: https://arxiv.org/abs/2505.21724
Read: arXiv v2 HTML, §3 (method, losses) in full, §4 dataset, §5 results and ablations, App. B.1–B.5 (architecture, Chrono-Text Markup, attention, TempoVoice, speed).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
OmniResponse generates a listener's face, words and voice online, frame by frame, from the speaker's face and words. It uses a pretrained LLM (Phi-3.5-mini, 3.8B, LoRA) as the backbone. Its main trick, **Chrono-Text Markup**, makes text live on the video clock. At every frame slot the text stream holds either a word token, a `[LASTING]` token (the previous word is still being spoken), or a `[PAUSE]` token (silence). The text and visual-frame sequences therefore have the same length and can be predicted in lockstep by one causal model. The listener's face coefficients are projected into and out of the LLM token space, and a small decoder ("TempoVoice") turns the hidden states of the generated words into speech-codec tokens in sync with the face. The data, ResponseNet, is 696 split-screen YouTube conversations (about 14 h).

## Core equations
Online generation per frame:
$$\{\hat{\mathbf F}^{l}_t,\hat{\mathbf A}^{l}_\mu,\hat{\mathbf W}^{l}_t\}=\mathcal M\big(W_{\text{instruct}},W_{\text{history},<\tau},\mathbf F^{s}_{\tau:t-1},\hat{\mathbf F}^{l}_{\tau:t-1},\mathbf W^{s}_{\tau:t-1},\hat{\mathbf W}^{l}_{\tau:t-1}\big)$$
$\mathbf F^{s},\mathbf F^{l}$: speaker and listener facial coefficients; $\mathbf W$: frame-aligned text with markup tokens; $W_{\text{history},<\tau}$: older dialogue as plain static text; $\tau$: start of the dynamic window; $\mu$: audio-token index with $t=\mu k$ ($k$ = downsampling factor).

Losses:
$$\mathcal L=\mathcal L_{\text{text}}+\lambda_{\text{vision}}\sum_t\|\hat{\mathbf F}^{l}_t-\mathbf F^{l}_t\|_2^2+\lambda_{\text{audio}}\Big(-\sum_\mu\log p_\theta(\mathbf A^{l}_\mu\mid\mathbf A^{l}_{<\mu},\mathbf H_{t-k+1:t})\Big)$$
$\mathcal L_{\text{text}}$: next-token cross-entropy over the marked-up listener text; $\mathbf H$: LLM hidden states of the listener's text tokens; $\mathbf A$: Spark-TTS BiCodec semantic tokens. TempoVoice uses positional placeholder queries that cross-attend to [voiceprint; $\mathbf H$].

Attention rule ("omni-attention"): static tokens are visible to all; a dynamic visual or text token sees only earlier visual tokens and text tokens with earlier timestamps.

## What it can do that earlier methods could not
- Facial reaction generators (ReactFace, REACT challenge models) produce no words or voice; Moshi produces voice but no face; cascades (ASR → LLM → TTS → talking head) wait for a silence threshold. OmniResponse produces all three streams on one timeline, including mid-turn interjections (a brief listener interjection inside a long speaker turn is shown).
- ResponseNet test: OmniResponse METEOR 0.141, LSE-D 9.56, UTMOSv2 1.41, FD 15.46, FVD 314.94. Its audio-visual LLM baseline (no text) gives METEOR 0.030, LSE-D 10.03, FD 580.86. Offline text LLMs (GPT-4o, o1, Claude Sonnet 4) score *higher* on METEOR (0.16–0.19) but are not online and produce no face or voice.
- Ablation: without Chrono-Text Markup (words kept only if their predicted timestamp falls near the current time), LSE-D 9.56→11.51 and METEOR 0.141→0.122. Without TempoVoice, UTMOSv2 1.41→1.23.

## Compute at inference
- One 3.8B LLM step per video frame plus small vision and audio decoders: 15.6 FPS (64 ms) on one A100 80 GB, unoptimised. KV cache over a sliding dynamic window $[\tau,t]$ plus static history. No test-time backprop.

## Relevance here
- **Coupling a language process to a 10 Hz body clock:** the `[PAUSE]`/`[LASTING]` markup is the simplest known way to put words on a fixed-rate timeline so a causal model can decide *when* each word starts. It is relevant if the agent's internal state must share one clock with a word stream (for example to time backchannels against the partner's words).
- **Reading the partner:** the partner's face coefficients enter every step as tokens; the listener face is conditioned on them.
- Caveats: audio quality is low (UTMOSv2 1.41); the speaker's words must be available as timestamped text (ASR in the loop); 14 h of data. The LLM is a white-box model fine-tuned end to end, not a black-box API.
