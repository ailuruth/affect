# Perez, Kovač, Léger, Colas, Molinaro, Derex, Oudeyer & Moulin-Frier 2025: when LLMs play the telephone game — cultural attractors in iterated transmission

Perez, J., Kovač, G., Léger, C., Colas, C., Molinaro, G., Derex, M., Oudeyer, P.-Y. & Moulin-Frier, C. "When LLMs Play the Telephone Game: Cultural Attractors as Conceptual Tools to Evaluate LLMs in Multi-turn Settings." arXiv:2407.04503, v4 (29 Jan 2026); ICLR 2025. https://arxiv.org/abs/2407.04503

**What I read (2026-11-29):** main text §1–5, reproducibility and ethics statements, as extracted PDF text. Figures through captions. The appendices (prompts, 100-text replication, Bayesian model credible intervals, temperature and fine-tuning details, mixed-model chains) were not read; I quote no appendix numbers.

## The exact object

- **Transmission chain:** text_{i+1} = LLM(task, text_i), 50 generations, starting from one of 20 human texts spanning the range of each property; 5 seeds; tasks *Rephrase*, *Take inspiration*, *Continue*; models GPT-4o-mini, GPT-3.5-turbo, Llama3-8B/70B-Instruct, Mistral-7B, Mixtral-8x7B.
- **Properties:** toxicity (classifier probability), positivity (VADER, −1..1), difficulty (Gunning-Fog), length (characters).
- **Attractor as fixed point of a fitted linear map:** fit property(gen 50) = I + s · property(gen 0) across chains; iterate the map: property_k = s^k (property_0 − l) + l, with **position l = I/(1 − s)** and **strength 1 − s** ∈ [0, 1] (0 = no attraction, 1 = everything jumps to l). An attractor exists if |s| < 1; validated by predicting generation 50 from generations 0–10.
- KS tests compare each generation's property distribution with that after generation 1.

## Key results (qualitative where the paper gives only plots)

- All model × task × property combinations have |s| < 1: every condition has an attractor.
- Distributions after many generations differ significantly from after one (KS p-values fall toward 0), more for open-ended tasks: **single-turn evaluation does not predict multi-turn outcome**.
- **Open-endedness drives attraction:** Continue > Take inspiration > Rephrase in strength (credible intervals exclude zero); confirmed by manipulating only the room for variation.
- Toxicity has the strongest attractor (collapses to a narrow peak near 0); length the weakest. Llama3-70B and GPT-4o-mini have weaker attractors than GPT-3.5, Llama3-8B and Mixtral. Llama3 models converge to a bimodal positivity distribution; others unimodal. Models shift length in opposite directions.
- Higher temperature strengthens attractors only for constrained tasks. Instruction fine-tuning moves attractor positions (shorter, more difficult) and strengthens the toxicity attractor.

## What it offers for coupling a continuous state to Claude, text in / text out

1. **The right dynamical object for "Claude conditioned on its own outputs".** If the engine feeds Claude's selected replies back as context (history, retrieved own-episodes), the agent's style is a transmission chain. The map property_{t+1} = I + s · property_t is a measurable, black-box description of that loop; its fixed point l is where the agent's register will go if nothing else pushes, and 1 − s is how fast.
2. **A quantitative criterion for "the state is doing the work".** The engine's state must be able to hold the register *away* from Claude's own attractor. In linear terms: with a state-dependent push u(s) per turn, property_{t+1} = I + s·property_t + u(s), the steady state is l + u(s)/(1 − s). The state's leverage on the stationary register is u/(1 − s); a strong attractor (1 − s near 1) crushes it. This is my inference from the paper's linear map, not a result in it.
3. **Open-ended generation is where attraction is strongest** — and social conversation is open-ended. Expect Claude's conversational register (positivity, warmth, length) to converge to its RLHF attractor over a session unless the engine's selection counteracts it. RLHF-favoured properties (low toxicity; per related work, positivity and agreeableness) are the ones with strong attractors.
4. **Measurable without log-probabilities:** run forked chains from varied starting contexts and fit I and s for each property the engine cares about (warmth, length, hedging, question rate). That gives Claude-Haiku's attractor map, the baseline any state coupling has to beat.

## What it cannot do

- Chains pass a single text through an instruction; there is no dialog partner and no accumulating context (each agent sees only the previous text). The emotion engine's history-conditioning is a different (accumulating) loop; Li et al. 2024 and Xu et al. 2022 cover that case.
- The linear fit is a coarse summary; bimodal outcomes (Llama3 positivity) are not captured by one fixed point. No Claude model.

## Relation to existing repo notes

- In-context analogue of shumailov-2023-curse-of-recursion-model-collapse.md and gerstgrasser-2024-accumulating-data-avoids-collapse.md (cited by the authors as the training-loop version); here nothing is trained, yet tails still vanish for strongly attracted properties.
- Its attractor strength gives a concrete number for the "draft collapse" and "state-blind ranking" failures in llm-coupling-synthesis.md §3.2: if Claude's register attractor is strong, per-turn selection of log N nats must fight a restoring force every turn.
- Connects to the line-attractor notes (nair-2023-vmhvl-line-attractor.md etc.): the engine wants its own slow manifold, not Claude's.

## Verdict

Adopt the attractor position/strength method as the black-box tool for measuring where Claude's style goes when it is conditioned on its own outputs, and as the baseline against which the state's leverage is measured. Main warning: open-ended, RLHF-shaped properties have strong attractors, so a state coupled only through occasional selection will be pulled back to Claude's default register.
