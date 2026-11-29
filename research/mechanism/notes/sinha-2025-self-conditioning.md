# Sinha, Arun, Goel, Staab & Geiping 2025/2026: the illusion of diminishing returns — the self-conditioning effect

Sinha, A., Arun, A., Goel, S., Staab, S. & Geiping, J. "The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs." arXiv:2509.09677, v3 (13 Mar 2026); ICLR 2026. https://arxiv.org/abs/2509.09677

**What I read (2026-11-29):** the abstract, §1, §3.1–3.3, §4–5 of the v3 PDF as extracted text, and the appendix headings plus the self-verification and history-removal passages (C.1–C.2) only as summarized in the main text. §2 (formulation of the retrieve-then-compose task) I read only in outline; figures through captions. I quote no appendix numbers.

## The exact object and method

- A synthetic long-horizon task: each turn, retrieve values for K given keys from a dictionary in the prompt and add them to a running sum. Knowledge and plan are given, so only execution is tested. Turn accuracy = correct at that turn; horizon length = turns before task accuracy falls below a threshold.
- **Counterfactual history manipulation:** replace the model's own past turns with injected histories having a chosen error rate (0%, 25%, 50%, 75%, 100%), same format, then measure accuracy at a fixed later turn (turn 100). 0% isolates long-context degradation; the slope over error rate isolates self-conditioning.

## Key results

- Near-perfect first-step accuracy for all but the smallest models, yet task accuracy of the best (Qwen3-32B) drops below 50% within 15 turns; per-turn accuracy itself *declines* across turns.
- **Self-conditioning:** at turn 100, accuracy falls monotonically as the injected error rate in the model's own history rises — beyond the long-context degradation seen with a clean history.
- **Scale fixes long-context degradation but not self-conditioning:** 200B+ non-thinking models (Kimi-K2, DeepSeek-V3, Qwen3-235B-Instruct) are near-perfect at turn 100 with a clean history but still degrade as injected error rises; the authors relate this to in-context learning — the model is trying to output the most likely continuation of its own history — and note that larger models are better at that.
- **Thinking removes it:** Qwen3 thinking models do not self-condition (turn-100 accuracy flat over error rate); their traces do not refer back to prior answers. Removing prior history (context engineering) also mitigates it; prompting to self-verify does not fully.
- Single-turn execution length: GPT-5 thinking 2176 steps; Claude-4 Sonnet 432; Grok 4 384; Gemini 2.5 Pro 120; non-thinking frontier models fail beyond ~6 steps per turn without chain of thought.

## What it offers for coupling a continuous state to Claude, text in / text out

1. **Direct evidence that an LLM's own past outputs in context change its subsequent behaviour in their own direction, in frontier models,** separately from context length. For an affective agent, a history of state-selected replies is an in-context "personality" Claude will continue. That is a lever (the state can shape Claude through which of its own replies stay in history) and a lock-in risk (whatever was selected, wrongly or rightly, compounds).
2. **The effect is stronger, not weaker, with model capability** (for non-thinking models), which argues that Claude, being highly capable, will be strongly self-conditioned by its history.
3. **Thinking and history removal break the loop.** Two subscription-available controls follow: effort level (thinking depth, C5) as a damping knob on self-conditioning, and per-turn reconstruction of context from the episode store instead of a growing transcript. Note for Haiku 5.5: thinking is always adaptive and cannot be turned off (claude-code-agent-sdk-controls.md); effort `low` vs `max` is the available contrast. Whether effort level modulates self-conditioning in social dialog is untested — this is a concrete experiment.
4. **The manipulation itself is a black-box test design:** fork a session, replace the agent's past replies with versions of chosen register (all from Claude's own drafts), and measure the next reply — directly measuring how strongly history composition steers Claude.

## What it cannot do

- Arithmetic retrieval task with correct/incorrect answers; "self-conditioning" is about errors, not style. Transfer to emotional register is by analogy (the authors themselves link it to multi-turn personality shift, citing work I did not read).
- Claude appears only in the single-turn benchmark, not in the self-conditioning experiments.

## Relation to existing repo notes

- With xu-2022-self-reinforcement-repetition.md (surface patterns) and li-2024-instruction-drift.md (own text stays in the initial cone), forms the evidence that self-conditioning is a stabilizing and potentially runaway loop.
- Adds a reason to test effort (llm-coupling-synthesis.md open problem 1): effort may set how much Claude's own past dominates its present.

## Verdict

Adopt as evidence that a capable LLM continues the tendencies present in its own past outputs, that scale does not remove this, and that thinking or rebuilding the context does. Use it as design guidance: keep the agent's own past replies in context only deliberately, and test effort level as a damper.
