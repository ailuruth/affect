# Agarwal, Singh, Zhang et al. 2024: many-shot in-context learning

Agarwal, R., Singh, A., Zhang, L. M., Bohnet, B., Rosias, L., Chan, S. C. Y., Zhang, B., Anand, A., Abbas, Z., Nova, A., Co-Reyes, J. D., Chu, E., Behbahani, F., Faust, A. & Larochelle, H. "Many-Shot In-Context Learning." arXiv:2404.11018, v3 (17 Oct 2024); NeurIPS 2024 (spotlight). https://arxiv.org/abs/2404.11018

**What I read (2026-11-29):** the v3 PDF as extracted text: main text §1–6 in full; appendix A.1–A.8 (prompts, unsupervised MT, Reinforced ICL iteration 2, linear-classification data, parity baseline, NLL on model-generated data, the XSum hallucination example). Figures read through captions and the numbers in the extracted text. The cited many-shot jailbreaking paper (Anil et al. 2024) was not read.

## The exact method

- K-shot prompts for Gemini 1.5 Pro (1M-token context), K up to 8192, greedy decoding, several random example subsets per K; each K-shot prompt contains all examples of smaller prompts (nested).
- **Reinforced ICL:** sample rationales from the model itself with a zero- or few-shot chain-of-thought prompt, keep those reaching the correct answer, use (problem, model rationale) pairs as shots.
- **Unsupervised ICL:** shots are only inputs (problems), after a preamble "You will be provided questions similar to the ones below:", plus a zero/few-shot format instruction.
- Controls: repeated vs distinct examples (§4.6); 10 orderings of fixed 50 examples (§4.7); NLL vs accuracy (§4.8).

## Key results with numbers

- **Scale of the effect (Fig. 1, few-shot → best many-shot):** e.g. +36.4 points on 20-digit sequential parity (16 → 8192 shots), +21.0 on sentiment with semantically unrelated labels, +15.3% chrF2++ on English→Bemba (1 → 997 shots, ~85K tokens), Logistics planning 42% → 62% (newer 1.5 Pro). Best shot counts often sit at hundreds of thousands of tokens.
- **Not monotone:** XSum summarization peaks at 50 shots, then declines; MATH with ground-truth solutions peaks at ~125 shots; GPQA degrades at 250.
- **Self-generated examples work as well as or better than human ones:** BIG-Bench Hard (8 tasks), human 3-shot CoT 72.1%, Unsupervised ICL 77.1%, Reinforced ICL 83%. MATH500: Reinforced and Unsupervised ICL beat ground-truth solutions at few and many shots; Reinforced ICL plateaus ~25 shots ~5 points above ICL and does not decline. A second Reinforced-ICL iteration (rationales generated from the best 25-shot model-generated prompt) improves further (Fig. A.12).
- **Overriding pretraining bias (§4.1, Financial PhraseBank):** with flipped or abstract labels, few-shot accuracy is far below default labels; confidence first drops, then rises sharply, and accuracy approaches default labels by ~2^11 shots. The authors attribute the dip to retrieving the wrong skill with few shots ("early ascent").
- **Distinct information, not length (§4.6):** repeating 25 MT examples up to 1000 times leaves performance flat; distinct examples improve it.
- **Order matters even at 50 shots (§4.7):** ten orderings of the same 50 MATH examples vary substantially by subarea; the best ordering for one subarea is weak on another.
- **NLL is not a proxy (§4.8, A.7):** NLL on ground truth keeps falling while accuracy declines; NLL on model-generated solutions is lowest when generation and scoring prompts have similar lengths — prompts of similar length induce similar output distributions even with different content.
- **Format/style takeover (A.8):** an XSum article summarized at 1 shot as three long sentences; at 5–25 shots as one BBC-style sentence; at 50–500 shots the summaries start with an invented "12 September 2016 Last updated at 14:32 GMT" header that no in-context summary contained.
- **Other models (§4.5):** GPT-4-Turbo and Claude-3-Opus also improve with shots on Bemba but hardly on Kurdish; Gemini 1.5 Flash, worse at few-shot, matches Claude-3-Opus at 997 shots.
- Many-shot ICL ≈ full supervised fine-tuning on MT with 250 and 997 examples (Fig. 13).

## What it offers for coupling a continuous state to Claude, text in / text out

1. **Context composition is a strong, graded lever with a dose–response curve.** Effects grow with the number of *distinct* examples and saturate or reverse; the curve is roughly log-linear in K over 2^0–2^10. A continuous engine quantity can be mapped to *how many* and *which* of its own past episodes sit in context. "Up to 3 snippets" is the very bottom of this curve (few-shot), where the paper finds the model often retrieves the wrong skill and is dominated by its prior.
2. **The model's own past outputs are effective examples.** Reinforced ICL is selection-filtered self-conditioning: sample from the model, keep what passes an external filter, feed it back as context. Replace "correct answer" by "the engine's body state improved after this reply" and Reinforced ICL becomes a black-box, label-free way for the engine to shape Claude's style from Claude's own past replies, accumulated in context. This needs nothing but text in and text out. It also iterates (A.12), which is both its strength and its risk (see below).
3. **Only distinct content carries influence.** Duplication does nothing (§4.6; also Xie et al. Table 1). A state-dependent retrieval must vary *which* episodes, not repeat a few.
4. **Format and register are absorbed before content.** The XSum example shows length, sentence shape and header conventions transfer from examples to outputs within 5 shots, and spurious format features emerge at 50+. For an affective agent, register (short, hesitant, warm, clipped) is exactly what in-context episodes transfer first.
5. **Prompt length alone shifts the output distribution** (A.7). Context length is itself a state-free-looking lever that changes processing; it must be controlled when testing whether retrieved *content* matters.
6. **Ordering is a lever and a confound**, even with 50 examples.

## What it cannot do

- Nearly all results are on Gemini 1.5 Pro with tasks that have correct answers; the one Claude result is Claude-3-Opus on translation. Nothing measures conversational style or emotion, and nothing tests Claude Haiku.
- The 1M-token regime is not realistic per turn under a subscription; the context window and cost of Haiku via `claude -p` cap K far below thousands of episodes. Session caching may help (KV caching makes runtime ~linear in K, §4.4); the SDK does not document a cache lever.
- Reinforced ICL needs a reliable filter; false positives (wrong reasoning, right answer) were controlled by choosing tasks. For an emotion engine the filter is its own body response, which has no ground truth and can be gamed by flattery.
- It does not show influence on *internal* processing, only on outputs (accuracy, NLL).

## Relation to existing repo notes

- Strengthens chen-2025-persona-vectors.md (many-shot examples move the trait coordinate monotonically) with behavioural dose–response at much larger K, and adds that self-generated examples work.
- Puts numbers on the C4 capacity question in llm-coupling-synthesis.md: few-shot (3 snippets) is the weak end; the influence grows with distinct examples up to hundreds.
- Reinforced ICL is the in-context analogue of the self-training loops in shumailov-2023-curse-of-recursion-model-collapse.md and gerstgrasser-2024-accumulating-data-avoids-collapse.md; the A.12 second iteration is exactly an iterated loop. Combined with jain-2026-interaction-context-sycophancy.md and sharma-2024-sycophancy.md, a filter based on user approval would select sycophantic replies.

## Verdict

Adopt as the empirical case that example selection is a strong and graded lever on an LLM's style and behaviour, that the model's own filtered outputs are effective examples, and that the effect depends on the number of distinct examples, their order and the total context length. Its strongest new idea for the engine is Reinforced ICL with a body-state filter; its main warning is non-monotonicity and iterated self-reinforcement.
