# Huang et al. 2026: "Learn2Chat: Rethinking Dyadic Talking Heads via Interaction-Modulated Monologic Priors"
Citation: Zikai Huang, Siyue Chen, Xuemiao Xu, Haoxin Yang, Cheng Xu, Yihong Lin, Shengfeng He. "Learn2Chat: Rethinking Dyadic Talking Heads via Interaction-Modulated Monologic Priors." arXiv:2607.10313v1, 11 Jul 2026. Link: https://arxiv.org/abs/2607.10313
Read: arXiv v1 HTML, §III (Method) in full, §IV results and ablation prose, supplementary §I–III (implementation, listener analysis, backbone swap). Tables were read only through the prose (the HTML tables did not parse cleanly).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
A pretrained "monologic" talking-head model already maps a person's own speech to their own head motion. Learn2Chat treats dyadic motion as that monologic motion *modulated* by a small interaction latent, rather than learning a new dyadic generator. It learns two encoders on head-motion sequences: a shared "semantics" encoder for speech-driven structure, and an "interaction" encoder that only exists for dyadic sequences. Monologic motion is given a learned "neutral-interaction" Gaussian prior instead. Swapping the two latents between monologic and dyadic versions of the same speech (and re-encoding the results) forces the interaction latent to hold exactly the part that dyadic data adds. A second network then predicts the interaction latent from the two audio streams, and a decoder applies it to the monologic motion.

## Core equations
Monologic base motion for each person, from a frozen pretrained generator:
$$\mathbf{x}^{i}_{m}=G_{\text{mono}}(\mathbf{A}_i),\qquad \hat{\mathbf{x}}^{i}_{d}=D\big(E_S(\mathbf{x}^{i}_{m}),\,\mathbf{z}^{i},\,\mathbf{A}_i\big),\quad i\in\{1,2\}$$
$\mathbf{A}_i$: audio of person $i$; $\mathbf{x}_m$: monologic (speech-only) FLAME motion; $\hat{\mathbf{x}}_d$: generated dyadic motion; $E_S$: shared semantics encoder (Transformer, LayerNorm on input to strip amplitude cues); $\mathbf{z}$: interaction latent; $D$: audio-conditioned decoder.

Interaction latent: posterior for dyadic motion, learned prior for monologic motion:
$$(\boldsymbol\mu_d,\boldsymbol\sigma_d)=E_I(\mathbf{x}_d),\quad \mathbf{z}_d=\boldsymbol\mu_d+\boldsymbol\sigma_d\odot\boldsymbol\epsilon,\qquad \mathbf{z}_m\sim\mathcal N(\mu_m,\sigma_m^2)$$
$E_I$: interaction encoder (dyadic only); $\mu_m,\sigma_m$: trainable parameters of the "neutral interaction" prior; $\mathbf{z}\in\mathbb R^{D_z}$ is one vector per window (not per frame).

Decoder block (AdaLN modulation by the interaction latent):
$$\mathbf{s}'=\mathbf{h}+\mathrm{AdaLN}\big(\mathrm{CA}(\mathbf{Q}=\mathbf{h},\mathbf{K}=\mathbf{a},\mathbf{V}=\mathbf{a}),\,\mathbf{z}\big)$$
$\mathbf{h}$: hidden state; $\mathbf{a}$: Wav2Vec2 features; CA: cross-attention. $\mathbf z$ sets the LayerNorm scale and shift.

Four recombinations and the factorisation loss:
$$\hat{\mathbf{x}}_{m2m}=D(\mathbf{s}_m,\mathbf{z}_m),\ \hat{\mathbf{x}}_{m2d}=D(\mathbf{s}_m,\mathbf{z}_d),\ \hat{\mathbf{x}}_{d2m}=D(\mathbf{s}_d,\mathbf{z}_m),\ \hat{\mathbf{x}}_{d2d}=D(\mathbf{s}_d,\mathbf{z}_d)$$
$$\mathcal L_{\text{swap}}=\|\hat{\mathbf{x}}_{m2d}-\mathbf{x}_d\|_2+\|\hat{\mathbf{x}}_{d2m}-\mathbf{x}_m\|_2,\qquad \mathcal L_{\text{int-cyc}}=\|E_I(\hat{\mathbf{x}}_{m2d})-\mathbf{z}_d\|_2+\|E_I(\hat{\mathbf{x}}_{d2d})-\mathbf{z}_d\|_2$$
$$\mathcal L_{\text{fact}}=\mathcal L_{\text{rec}}+\lambda_{\text{swap}}\mathcal L_{\text{swap}}+\lambda_{\text{sem}}\mathcal L_{\text{sem-cyc}}+\lambda_{\text{int}}\mathcal L_{\text{int-cyc}}+\lambda_{\text{KL}}\mathcal L_{\text{KL}}$$
$\mathbf s_m=E_S(\mathbf x_m)$, $\mathbf s_d=E_S(\mathbf x_d)$; $\mathcal L_{\text{rec}}$ reconstructs $m2m$ and $d2d$; $\mathcal L_{\text{sem-cyc}}$ re-encodes all four outputs with $E_S$ and matches the source semantics; $\mathcal L_{\text{KL}}$ pulls $q(\mathbf z_d)$ to $\mathcal N(0,I)$.

Audio-to-interaction predictor (shared-weight dual stream, one block):
$$\mathbf{h}'_1=\mathbf{h}_1+\mathrm{SA}(\mathbf{h}_1)+\mathrm{CA}(\mathbf{h}_1;\mathbf{h}_2),\qquad \mathbf{h}'_2=\mathbf{h}_2+\mathrm{SA}(\mathbf{h}_2)+\mathrm{CA}(\mathbf{h}_2;\mathbf{h}_1)$$
A [CLS] token per stream is projected to a Gaussian, sampled to $\mathbf z_a$; trained with $\mathcal L_{\text{pred}}=\|D(\mathbf s_m,\mathbf z_a)-\mathbf x_d\|_2+\lambda\,\mathcal L_{\text{InfoNCE}}(\mathbf z_a,\mathbf z_d)$ with cosine similarity and temperature $\tau$. $E_S,E_I,D$ are frozen in this stage.

## What it can do that earlier methods could not
- Earlier dyadic head models either need the partner's ground-truth motion at inference (L2L, DIM, DualTalk) or learn speech-driven motion and partner response jointly in one latent (UniLS). Learn2Chat keeps a pretrained monologic model (DEEPTalk, UniTalker) untouched and learns only the interaction residue, so the speech-to-lip mapping trained on large monologic data is reused.
- The monologic backbone can be swapped at inference for one it was not trained with, with stable results (supp. §III; numbers only in a table I could not parse).
- Reported trainable parameters: under 42%, 8% and 11% of DIM, DualTalk and UniLS respectively. Ablations: removing the factorisation stage, or replacing dual-stream attention by a single concatenated stream, degrades FD, P-FD and rPCC on DualTalk (exact numbers not extracted).
- Listener-role frames improve over monologic baselines (supp. §II).

## Compute at inference
- Per 200-frame window (8 s at 25 fps): one pass of the monologic generator per person, one pass of $E_S$, one pass of the dual-stream audio encoder, and one decoder pass. All Transformers; no iterative sampling (one reparameterised sample).
- It is window-based and non-causal inside a window, with one global $\mathbf z$ per window; not a streaming recurrent model. No test-time backprop. Trained on 4 RTX 4090D (3000 + 1000 epochs). Runtime was not reported.

## Relevance here
- **Reading the partner through its own body:** the operation "own-speech motion from my own model, plus a partner-induced modulation vector" is a concrete form of *my own dynamics modulated by the other*. The swap loss gives a recipe to learn a "what the partner adds" latent from paired solo/dyadic data of the *same* person: $\mathbf x_d \approx D(E_S(\mathbf x_m),\mathbf z)$.
- **Rich internal state:** the learned "neutral-interaction" prior $\mathcal N(\mu_m,\sigma_m^2)$ is a baseline state; $\mathbf z-\mu_m$ is a measurable interaction deviation that could be read as a dyadic-arousal signal.
- Caveats: the interaction latent is one vector per 8 s window and is inferred from both people's audio only (no partner face). The factorisation requires a monologic generator run on the same audio, which is cheap on a Mac only for a small backbone. It was evaluated only on DualTalk.
