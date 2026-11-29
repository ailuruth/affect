# Li, Liu, Bashkansky, Bau, Viégas, Pfister & Wattenberg 2024: measuring and controlling instruction (in)stability in LM dialogs (persona drift)

Li, K., Liu, T., Bashkansky, N., Bau, D., Viégas, F., Pfister, H. & Wattenberg, M. "Measuring and Controlling Instruction (In)Stability in Language Model Dialogs." arXiv:2402.10962, v4 (25 Jul 2024); COLM 2024. Code: github.com/likenneth/persona_drift. https://arxiv.org/abs/2402.10962

**What I read (2026-11-29):** the v4 PDF as extracted text: §1–7 in full, Appendix A (the user-utterance cone sketch, Propositions A.1–A.2) and B (proofs). Figures 3–6 read only through captions and text; I have no exact numbers for the drift curves, so none are quoted. Appendix D (GPT-3.5 results) was not read.

## The exact object and method

- **Protocol:** two copies of one chat model talk for N = 8 rounds; the "user LM" has system prompt s_A, the "agent LM" s_B. At round i the user message is replaced by a probe question p_B and the reply is scored by a deterministic Python function f_B ∈ [0, 1] (e.g. "is this French?"). 100 system prompts in 5 categories (multiple-choice style, character, format, memorized facts, language). LLaMA2-chat-70B, temperature 1.0, top-p 0.9; 200 conversations.
- **Attention measure:** π(t) = Σ_{i ≤ |s_B|} α_{t,i}, the attention mass on system-prompt tokens per head.
- **Geometric model (Theorem 5.1):** in a simplified transformer (no MLP/LayerNorm, output embedding = normalized last hidden state), if the system-prompt tokens lie in an ε-approximate low-dimensional convex cone C^ε and every W_ov maps the cone into itself, then *all tokens the model generates itself stay in the convex hull of that cone*. User tokens, by contrast, expand it: n ≥ 4D + 2 log(1/η) i.i.d. random user tokens fill R^D with probability 1 − η (Prop. A.1); the volume ratio µ(C_0)/µ(C_n) ≲ ε^{d2 − d1} shrinks exponentially in the added intrinsic dimension (Prop. A.2).
- **Mitigation:** split-softmax rescales attention so the system prompt gets mass π(t)^k (0 ≤ k ≤ 1), compared with system-prompt repetition and classifier-free guidance, each swept against MMLU drop.

## Key results

- **Drift within 8 rounds:** the agent's stability score falls over rounds (Fig. 3A), and the agent progressively *adopts the user LM's system prompt* (orange curve): the partner's instruction leaks into the agent through the partner's utterances alone. With the user LM's prompt empty, drift persists (Fig. 3B).
- **Attention decay pattern (LLaMA2-7B, layer 24 head 11):** π(t) is nearly flat within the agent's own turn and drops sharply at each new partner turn — not the hyperbolic decay a uniform-attention model predicts.
- Split-softmax gives equal or better stability than prompt repetition at equal MMLU cost and works best early; repetition works best late but uses context; CFG helps only in round 1.

## What it offers for coupling a continuous state to Claude, text in / text out

1. **Two kinds of context behave differently.** In the idealized model, Claude's own generated text keeps it inside the region set by its initial context (self-conditioning is *stabilizing*, a lock-in), while the partner's text expands the region and dilutes the initial conditioning. So: retrieved snippets of *the user's* words are a stronger perturbation of Claude's processing than snippets of the agent's own past replies, and own-replies accumulated in history act as a self-reinforcing anchor.
2. **The partner's register is absorbed.** The agent adopting the other bot's instruction is the in-context mechanism of convergence/entrainment: whatever style the user's turns carry, Claude drifts toward it within a handful of rounds. For an affective agent this is a free "contagion" channel and a sycophancy risk (drift toward the user's stance).
3. **Influence decays per partner turn, not per token.** Anything the engine places once at the start of a session (retrieved episodes, a fixed persona context) loses weight at each user turn. Under the subscription the only analogue of split-softmax is to *re-place* state-selected material each turn (system-prompt repetition, which the paper finds effective in late rounds) or to rebuild the context per turn from the store (the "reset" option already listed in llm-coupling-synthesis.md §6.5).
4. **A cheap black-box measurement:** probe-question substitution at turn i (fork the session, replace the user turn by a probe, score the reply with a fixed function) is fully doable through `fork_session` / `resume_session_at`. It measures how much a past context still governs Claude.

## What it cannot do

- The geometric theorem relies on a model without MLPs or LayerNorm and on W_ov preserving the cone; it is an intuition, not a property of Claude.
- Self-chat between two LLaMA2 bots, eight rounds, deterministic instruction checks; no human partner, no emotional register, no Claude.
- Split-softmax needs attention access; not available here.

## Relation to existing repo notes

- Gives a mechanism for history drift (llm-coupling-synthesis.md §6.5) and for the "selected drafts become precedent" worry: own-text conditioning stabilizes, partner text erodes.
- Bears on jain-2026-interaction-context-sycophancy.md and sharma-2024-sycophancy.md: drift toward the partner's prompt is an instruction-level form of sycophancy.
- Behavioral counterpart in a human dyad: the repo's entrainment notes (e.g. levitan-2011-2012-acoustic-prosodic-entrainment.md, pardo-2006-phonetic-convergence.md).

## Verdict

Adopt as evidence that, within a dialog, the partner's turns dilute initial conditioning turn by turn while the model's own outputs hold it in place, and that a model takes on its partner's instructed style within a few rounds. Practical consequences: re-place or rebuild state-selected context every turn, and treat the model's own selected past replies as an anchor that can lock in.
