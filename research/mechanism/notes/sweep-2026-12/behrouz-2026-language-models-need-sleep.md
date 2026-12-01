# Behrouz, Hashemi, Javanmard & Mirrokni 2026: "Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories"
Citation: Ali Behrouz, Farnoosh Hashemi, Adel Javanmard, Vahab Mirrokni. "Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories." arXiv:2606.03979v2 (2 Jun 2026, rev. 10 Jul 2026; an earlier version on OpenReview since Sep 2025). Link: https://arxiv.org/abs/2606.03979
Read: arXiv v2 HTML: abstract, §2 (Continuum Memory System, Def. 1, Eqs. 1–2), §3.1–3.4 (wake/sleep phases, parameter expansion, knowledge seeding, learning-to-imitate reward, dreaming), §4.1 text, §5. Figures' numbers not transcribed; appendices not read.
Topic: 1 — new sequence and memory primitives (the Titans → Nested Learning/HOPE line's 2026 successor)

## Idea in plain words
This is the Google Titans/ATLAS/MIRAS/Nested-Learning group's 2026 follow-up (Nested Learning/HOPE is already in the repo: behrouz-2025-nested-learning-hope.md). HOPE's "continuum memory system" is a chain of MLP blocks each updated at its own frequency, from fast (in-context) to near-frozen. This paper argues that a lifelong learner should alternate wake (take input, update fast memories) and sleep (no input; consolidate and self-improve). Sleep has two stages. In "memory consolidation" (NREM-like), before a fast block is overwritten, its knowledge is distilled upward into a new small low-rank expert added to the next slower block — the old model is the teacher, the model with the new expert the student — using on-policy distillation plus an RL "learn to imitate" reward on self-generated sequences; then the fast block's temporary experts are reset ("synaptic pruning"). In "dreaming" (REM-like), the model generates synthetic data (with routers deliberately mixing in random experts), keeps the dreams whose fine-tuning most improves a task score, and trains on them (SEAL-style ReST-EM).

## Core equations
Continuum memory system (Eqs. 1–2): a chain $y_t=\mathrm{MLP}^{(f_k)}(\cdots\mathrm{MLP}^{(f_1)}(x_t))$ where block $\ell$ is updated only every $C^{(\ell)}$ steps:
$$\theta^{(f_\ell)}_{i+1}=\theta^{(f_\ell)}_i-e_{i,\ell},\qquad e_{i,\ell}=\begin{cases}\sum_{t=i-C^{(\ell)}}^{i}\eta^{(\ell)}_t\,f(\theta^{(f_\ell)}_t;x_t)&i\equiv0\ (\mathrm{mod}\ C^{(\ell)})\\0&\text{otherwise}\end{cases}$$
$f_\ell$ update frequency (updates per unit time; $f_1\ge\dots\ge f_c$); $C^{(\ell)}=\max_{\ell'}C^{(\ell')}/f_\ell$ chunk length; $\eta$ learning rates; $f(\cdot)$ an optimiser's error term (e.g. a gradient).

Consolidation target (knowledge seeding; on-policy distillation, §3.3):
$$\mathcal L=(1-\lambda)\,\mathbb E_{(x,y)\sim\mathcal D}\big[\mathcal F(\mathrm{LM}_\theta\|\mathrm{LM}_{\theta_{exp}})(y|x)\big]+\lambda\,\mathbb E_{x\sim\mathcal D}\mathbb E_{y\sim\mathrm{LM}_{\theta_{exp}}(\cdot|x)}\big[\mathcal F(\mathrm{LM}_\theta\|\mathrm{LM}_{\theta_{exp}})(y|x)\big]$$
$\mathrm{LM}_\theta$ teacher (pre-update model); $\mathrm{LM}_{\theta_{exp}}$ student (fast block updated, new low-rank expert $A\in\mathbb{R}^{d\times d_{low}},B\in\mathbb{R}^{d_{low}\times d}$ added to the slower block; only $A,B$ trained); $\mathcal D$ teacher-sampled data ("dreams"); $\mathcal F$ a divergence; $\lambda$ fraction of student-generated samples. Combined with an imitation reward $r=\gamma r_{sem}+(1-\gamma)r_{abs}$, $r_{abs}=1-z(\hat d,d)/\max(|\hat d|,|d|)$ if Levenshtein distance $z\le z_0$ else 0 (Eqs. 3–4), into $\mathcal L_{KS}$ weighted by $\alpha$.

Dreaming reward (Eq. 5): $r=1$ if LoRA-fine-tuning on a dream improves task score $\tau$, else 0.

## What it can do that earlier methods could not
- Turns in-context / fast-weight adaptation into durable parametric memory without external data, at scheduled moments tied to each block's update period, while protecting old knowledge (only new experts are trained; capacity grows by low-rank experts that can be pre-allocated and masked).
- Reported (figures; numbers not transcribed): on class-incremental text classification (CLINC, Banking, DBpedia; Llama-3B/8B backbones) HOPE+sleep beats ICL, EWC, InCA and HOPE without sleep; on long-context QA / multi-key NIAH (LongHealth, QASPER, MK-NIAH) more consolidation stages help and beat DuoAttention and Cartridges; ablations show each component contributes.

## Compute at inference
Wake: the HOPE/CMS model as usual (no extra cost). Sleep: offline — sampling from the teacher, distillation and RL on a low-rank expert, plus dreaming with LoRA fine-tunes per candidate dream; this is training-scale compute, done when no input arrives. Needs backprop during sleep, not during wake.

## Relevance here
- Learning by living: an explicit wake/sleep schedule is what a months-long companion running on one Mac can actually afford — fast memories (delta-rule / TTT states) during the interaction, consolidation into slow weights at night. Gives a concrete protocol: compute the fast block's pending update, distil the pre-update behaviour into a fresh low-rank slot of the slower block, then reset the fast block.
- Ties to the repo's CLS / replay notes (mcclelland-1995, kumaran-2016, tadros-2022 sleep replay): this is the 2026 LLM-scale instance, with self-generated "dreams" instead of stored episodes (good for privacy and storage).
- Caveats: demonstrated on LLM benchmarks with large compute; the RL-imitation and dreaming stages are heavy and their individual value is shown only in ablation plots. For the affective agent, the cheaper core is "distil fast memory into new slow low-rank capacity before overwriting", which does not need RL.
