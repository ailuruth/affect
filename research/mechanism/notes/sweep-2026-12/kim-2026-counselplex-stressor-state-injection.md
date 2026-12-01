# Kim, Godiva & Ro 2026: "CounselPlex: A Stressor-Aware Full-Duplex Counseling Model"
Citation: Yeonju Kim, Bella Godiva, Yong Man Ro. "CounselPlex: A Stressor-Aware Full-Duplex Counseling Model." arXiv:2610.32702v1, 23 Oct 2026. Link: https://arxiv.org/abs/2610.32702
Read: arXiv v1 HTML, §1, §3 (data, architecture, training, inference) in full, §4 setup, §5 results, ablations, stressor analysis, RPSA, discussion.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Full-duplex models tend to respond only to the latest utterance and forget what is actually troubling the person ("stressor blindness"). CounselPlex, built on PersonaPlex, keeps a short explicit **partner state**: a 1–7 word phrase naming the person's core stressor (e.g. "unemployed, facing bankruptcy"). The state is written and used at two different moments. After the person stops talking (0.5 s of silence), the model may emit a short `<think>…</think>` trace that replaces the active stressor; otherwise the old one stays. When the person starts a new turn (voice activity confirmed over 0.5 s), the system **force-writes the active stressor into the model's own text-stream `<PAD>` slots** while it listens. The partner state thus sits inside the model's input exactly while it interprets the new speech. A positional augmentation (RPSA) shifts RoPE indices during training so that long sessions do not run into unseen positions.

## Core equations
Total loss (Moshi-style text + audio):
$$\mathcal L_{\text{total}}=\mathcal L_{\text{text}}+\mathcal L_{\text{audio}},\qquad \mathcal L_{\text{text}}=\alpha_{\text{pad}}\mathcal L_{\text{pad}}+\alpha_{\text{think}}\mathcal L_{\text{think}}+\alpha_{\text{speech}}\mathcal L_{\text{speech}}$$
$\mathcal L_{\text{think}}$: cross-entropy on stressor-trace tokens between `<think>` and `</think>`; $\mathcal L_{\text{pad}}$: on silence `<PAD>` tokens; $\mathcal L_{\text{speech}}$: on spoken words and their `<EPAD>`; $\alpha_{\text{think}}<\alpha_{\text{speech}}$ so the model does not update the state too often. The injection window is excluded from the text loss.
$$\mathcal L_{\text{audio}}=\frac{1}{8T}\sum_{t=1}^{T}\sum_{c=1}^{8}\mathrm{CE}(\hat a_{t,c},a_{t,c})$$
$a_{t,c}$: Mimi codebook-$c$ token at frame $t$ of the agent stream only.

RoPE Position Shift Augmentation: for a cropped training segment starting after 750 frames (60 s), with probability 0.7 add one random offset to all its RoPE indices (relative spacing unchanged). Normalised entropy of positions seen in training rises from 0.66 to 0.85.

The state-update policy (when to rewrite) is learned through $\mathcal L_{\text{think}}$; the injection trigger is a fixed VAD rule.

## What it can do that earlier methods could not
- Moshi and PersonaPlex keep only the raw dialogue in context; nothing forces a compact partner summary to be present while listening. Here the summary is written into the listening channel at the moment it is needed.
- ESConv and ESCoT (synthesised speech), GPT-4.1 judge: highest on all five counselling dimensions; +0.34 average over a fine-tuned PersonaPlex on ESConv, +0.17 on ESCoT. The ranking is reproduced by Gemini-2.5-Flash as judge. Human A/B: preferred in 61.2% of non-tie pairs.
- Ablation: generating the stressor *without* injecting it while listening falls below the in-domain fine-tuned baseline. The state helps only when it is put into the listening stream.
- 92.5% of generated stressor states judged correct; 1.24 new states per conversation (training density 1.19). On "reused" turns (old stressor still active) the gap to the human reference is 0.46 vs 0.99–1.00 for baselines.
- Costs: slower replies (about 1 s), no backchannels at all, and an interruption-response score of 3.07 vs 4.21 for zero-shot PersonaPlex.

## Compute at inference
- PersonaPlex (7B Moshi-based) at 12.5 Hz; the state is a handful of text tokens; writing it costs a few forced steps. Plus Silero VAD. No test-time backprop. Context still grows with the dialogue; RPSA only widens trained positions.

## Relevance here
- **Reading the partner / persistent partner model:** "update a compact partner state during the partner's silence, inject it into my own channel when the partner starts speaking" is a concrete schedule for a partner model in a duplex loop. It separates *when to revise* the model of the other (after they finish) from *when to use* it (while hearing them).
- The ablation that a generated-but-not-reinjected state does nothing is a warning for the project: a partner or internal state must enter the stream the listener actually conditions on.
- Caveats: the state is text, labelled by GPT-4.1, about one topic; speech is TTS-synthesised from text corpora; it needs white-box fine-tuning of a duplex model; evaluation is by LLM judges, not clinical outcome.
