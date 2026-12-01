# Jiang, Ohashi & Higashinaka 2026: "Integrating Facial Generation into Full-Duplex Spoken Dialogue Systems" (Moshi-Face)
Citation: Jingjing Jiang, Atsumoto Ohashi, Ryuichiro Higashinaka. "Integrating Facial Generation into Full-Duplex Spoken Dialogue Systems." arXiv:2606.21970v1, 20 Jun 2026; accepted to Interspeech 2026. Link: https://arxiv.org/abs/2606.21970
Read: arXiv v1 HTML, full paper (4 pages: §2 face codec, streams and architecture; §3 data, training, evaluation, ablation).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Moshi is a full-duplex speech model that, every 80 ms (12.5 Hz), reads the user's and its own audio tokens and writes its own text and audio tokens. Moshi-Face adds faces as just more token streams on the same clock. A VQ-VAE "face codec" turns 25 fps 3D FLAME meshes into 8 discrete tokens per 12.5 Hz step. Moshi then reads 8 user face streams and 8 own face streams, and writes 8 own face streams. A small non-causal "Face Transformer" predicts the 8 face tokens of a step in parallel from the backbone's hidden state plus the embeddings of the text and audio tokens it just produced. The user's face is thus an input to the same autoregressive state that decides speech and turn-taking. Training uses about 180 h of Seamless Interaction with meshes extracted by VHAP.

## Core equations
Backbone step (7B temporal Transformer + depth Transformer):
$$\mathbf h_{i+1},\ \mathbf t_{i+1},\ \mathbf a^{1:M}_i=\mathcal T_{\text{RQ}}\big(\mathbf t_{(\le i)},\ \mathbf a^{1:M}_{(<i)},\ \mathbf f^{1:N}_{(<i)}\big)$$
$\mathbf t$: text (inner-monologue) tokens; $\mathbf a^{1:M}$: Mimi audio tokens ($M=8$ per speaker; $2M$ streams read, $M$ written); $\mathbf f^{1:N}$: face tokens ($N=8$ per speaker; $2N$ read, $N$ written); audio and face streams are delayed one step relative to text.

Face Transformer conditioning and parallel prediction:
$$\mathbf e^{\text{All}}_{i+1}=\mathbf h_{i+1}+\mathbf e^{0}_{i+1}+\sum_{m=1}^{M}\mathbf e^{m}_i,\qquad \mathbf q^{n}=\mathrm{Proj}(\mathbf e^{\text{All}}_{i+1})+\mathbf{pe}^{n},\qquad \mathbf f^{1:N}_i=\mathcal T_{\text{Face}}(\{\mathbf q^{n}\}_{n=1}^{N})$$
$\mathbf e^0$: text-token embedding; $\mathbf e^m$: embedding of audio token $m$; $\mathbf{pe}^n$: learned position for face slot $n$. Non-causal self-attention runs over the $N$ slots, then $N$ linear heads. During training the previous step's ground-truth face tokens are embedded and added to the queries.

Loss: $\mathcal L=\mathcal L_{\text{text}}+\mathcal L_{\text{audio}}+\lambda\mathcal L_{\text{face}}$ (cross-entropy on face tokens, $\lambda=1$). Codec: 1-D conv + Transformer encoder, $K=256$ codes of dimension $C=128$, temporal downsampling $r=2$; trained with L1 reconstruction + quantisation + velocity losses.

## What it can do that earlier methods could not
- Earlier face-aware spoken dialogue systems (e.g. "Let's Go Real Talk") are turn-based; full-duplex models (Moshi, PersonaPlex) are audio-only. Moshi-Face is the first to both read the user's face and write its own face inside one full-duplex autoregressive state.
- Lip sync with teacher-forced audio: LSE-D 8.76, approaching the codec reconstruction upper bound and well above random face tokens. Free-running self-play (two Moshi-Face instances talking) keeps comparable sync. LLM-judged coherence is the highest of all compared models; overall dialogue quality is comparable to Moshi, although UTMOS drops after fine-tuning on 180 h.
- Ablations: skipping the face-only warm-up step worsens LSE-D 8.76→9.53; skipping joint fine-tuning is worst. Dropping the $t-1$ face-token input improves free-run LSE-D but hurts LSE-C and UTMOS (error accumulation vs quality).
- Not shown: any test of whether the *user's* face tokens change the model's behaviour (e.g. turn-taking or backchannels conditioned on the user smiling). The input path exists but is unevaluated.

## Compute at inference
- Moshi's 7B step at 12.5 Hz plus a small Face Transformer per step; Moshi already runs in real time on one GPU. The face codec is non-causal, which the authors list as future work for true streaming. Constant per-step cost with a growing (windowed) KV cache. No test-time backprop.

## Relevance here
- **Reading the partner through its own body:** the user's face is tokenised with the *same codec* as the agent's own face, and both live in the same state. This is the "partner represented in my own body's code" setup in its simplest token form: what I see of you is in the vocabulary I use to move my own face.
- A cheap 12.5 Hz face-token stream (8 tokens of a 256-code book) is close to the project's ~10 Hz state rate.
- Caveats: needs a 7B duplex model (too large for the 10 Hz Mac budget unless quantised hard). The user-face pathway is untested. Seamless meshes via VHAP are the only data.
